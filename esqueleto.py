"""Laboratório 06 — o agente de linha de base do AMS.

O agente mais simples que resolve uma fatia do problema, SEM modelo de
linguagem: percepção (o registro), decisão (regras explícitas), ação (o nível
de risco) e medida (a métrica primária do `agent-spec.md`, sobre 30 casos).

Estrutura do slide 22 do D2-E4: uma função `decidir(registro, estado)` com
duas condições — a primeira REATIVA (só a percepção do instante) e a
segunda consultando ESTADO INTERNO (o que o agente já observou do mundo).

Como usar (da pasta principal do projeto):
    python medir.py

As mesmas funções estão em `src/ams/baseline.py`, o caminho que a entrega
final cobra. Se as regras mudarem aqui, elas precisam mudar lá também.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

# --------------------------------------------------------------------------
# Configuração — a troca do conjunto é UMA LINHA, se as colunas forem iguais.
# --------------------------------------------------------------------------
CAMINHO_DOS_CASOS = "data/casos/casos-baseline.csv"

# --------------------------------------------------------------------------
# Os limites físicos, tirados da documentação do conjunto de dados AI4I 2020.
# --------------------------------------------------------------------------
DIFERENCA_MINIMA_K = 8.6       # diferença entre as temperaturas, em kelvin
ROTACAO_MINIMA_RPM = 1380      # rotações por minuto
POTENCIA_MINIMA_W = 3500       # watts
POTENCIA_MAXIMA_W = 9000       # watts
ESFORCO_MAXIMO = {"L": 11000, "M": 12000, "H": 13000}  # desgaste × torque, por tipo de produto
FALHAS_PARA_ATENCAO = 2        # falhas observadas na janela → risco médio
JANELA_DE_REGISTROS = 10       # "recentes" = dentro destes registros

# --------------------------------------------------------------------------
# Estado interno — a memória do que o agente JÁ OBSERVOU do ambiente.
# O agente não sabe o futuro: ele acumula os desfechos que o ambiente revelou
# até agora, dentro de uma janela de registros.
# --------------------------------------------------------------------------


class EstadoDaFrota:
    """O que o agente já observou: as falhas, dentro da janela.

    Os dados não dizem qual é a máquina, então a memória vale para todos os
    registros observados.
    """

    def __init__(self, janela: int = JANELA_DE_REGISTROS) -> None:
        self._janela = janela
        self._falhas: list[int] = []

    def falhas_recentes(self, udi: int) -> int:
        """Quantas falhas o agente viu na janela anterior ao registro `udi`."""
        return sum(1 for falha in self._falhas if 0 < udi - falha <= self._janela)

    def registrar_desfecho(self, registro: dict) -> None:
        """O ambiente revela o desfecho do caso, sempre depois da decisão."""
        if int(registro.get("falhou_depois", 0)) == 1:
            self._falhas.append(registro["udi"])


# --------------------------------------------------------------------------
# A decisão — o coração do agente (slide 22)
# --------------------------------------------------------------------------

def passou_de_um_limite(registro: dict) -> bool:
    """A leitura de agora passa de algum limite físico?"""
    diferenca = registro["temperatura_processo"] - registro["temperatura_ar"]
    potencia = registro["torque"] * registro["rotacao"] * 2 * math.pi / 60
    return (
        (diferenca < DIFERENCA_MINIMA_K and registro["rotacao"] < ROTACAO_MINIMA_RPM)
        or potencia < POTENCIA_MINIMA_W
        or potencia > POTENCIA_MAXIMA_W
        or registro["desgaste"] * registro["torque"] > ESFORCO_MAXIMO[registro["tipo"]]
    )


def decidir(registro: dict, estado: EstadoDaFrota) -> str:
    """Uma rodada: percepção entra, ação sai.

    A ordem importa: a primeira condição que valer decide.
    """
    if passou_de_um_limite(registro):
        return "alto"
    if estado.falhas_recentes(registro["udi"]) >= FALHAS_PARA_ATENCAO:
        return "medio"
    return "baixo"


def carregar_casos(caminho: str | Path) -> list[dict]:
    """Lê os casos rotulados, na ordem do conjunto de dados — a ordem importa,
    porque o estado interno se acumula caso a caso. encoding utf-8-sig:
    tolera o BOM que o Excel costuma gravar."""
    with Path(caminho).open(encoding="utf-8-sig", newline="") as arquivo:
        casos = list(csv.DictReader(arquivo))
    for registro in casos:
        for coluna in ("udi", "rotacao", "desgaste", "falhou_depois"):
            registro[coluna] = int(registro[coluna])
        for coluna in ("temperatura_ar", "temperatura_processo", "torque"):
            registro[coluna] = float(registro[coluna])
    casos.sort(key=lambda registro: registro["udi"])
    return casos


if __name__ == "__main__":
    from medir import medir_e_imprimir

    medir_e_imprimir(CAMINHO_DOS_CASOS, decidir, EstadoDaFrota)

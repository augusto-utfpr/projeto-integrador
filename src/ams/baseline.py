"""A linha de base do AMS: um agente de regras, sem modelo de linguagem.

O AMS é o Assistente de Manutenção Segura. Uma linha de base é o resultado de um sistema simples,
usado como referência.

Estas funções vêm do `esqueleto.py` e do `medir.py` do Laboratório 6.

Como rodar:
    python -m ams.baseline
"""

from __future__ import annotations

import csv
import math
from collections import Counter
from pathlib import Path

RAIZ_DO_PROJETO = Path(__file__).resolve().parent.parent.parent

# A troca do conjunto de casos é só esta linha, se o novo arquivo tiver as mesmas colunas.
CAMINHO_DOS_CASOS = RAIZ_DO_PROJETO / "data" / "casos" / "casos-baseline.csv"

# Os limites físicos, tirados da documentação do conjunto de dados AI4I 2020.
DIFERENCA_MINIMA_K = 8.6       # diferença entre as temperaturas, em kelvin
ROTACAO_MINIMA_RPM = 1380      # rotações por minuto
POTENCIA_MINIMA_W = 3500       # watts
POTENCIA_MAXIMA_W = 9000       # watts
ESFORCO_MAXIMO = {"L": 11000, "M": 12000, "H": 13000}  # desgaste × torque, por tipo de produto
FALHAS_PARA_ATENCAO = 2        # falhas observadas na janela → risco médio
JANELA_DE_REGISTROS = 10       # "recentes" = dentro destes registros


class EstadoDaFrota:
    """O que o agente já observou: as falhas, dentro da janela.

    Os dados não dizem qual é a máquina, então a memória vale para todos os registros observados.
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
    """Recebe uma leitura e devolve o nível de risco. A primeira condição que valer decide."""
    if passou_de_um_limite(registro):
        return "alto"
    if estado.falhas_recentes(registro["udi"]) >= FALHAS_PARA_ATENCAO:
        return "medio"
    return "baixo"


def carregar_casos(caminho: str | Path) -> list[dict]:
    """Lê os casos rotulados, na ordem do conjunto de dados. O estado depende dessa ordem."""
    with Path(caminho).open(encoding="utf-8-sig", newline="") as arquivo:
        casos = list(csv.DictReader(arquivo))
    for registro in casos:
        for coluna in ("udi", "rotacao", "desgaste", "falhou_depois"):
            registro[coluna] = int(registro[coluna])
        for coluna in ("temperatura_ar", "temperatura_processo", "torque"):
            registro[coluna] = float(registro[coluna])
    casos.sort(key=lambda registro: registro["udi"])
    return casos


def nota_f1(acertos_alto: int, total_alto: int, total_falhas: int) -> float:
    """A fórmula da seção 1 do `agent-spec.md`: F1 = 2 × P × C ÷ (P + C)."""
    precisao = acertos_alto / total_alto if total_alto else 0.0
    cobertura = acertos_alto / total_falhas if total_falhas else 0.0
    soma = precisao + cobertura
    return 2 * precisao * cobertura / soma if soma else 0.0


def medir(caminho: str | Path = CAMINHO_DOS_CASOS) -> dict:
    """Roda o agente caso a caso. O desfecho só é revelado depois de cada decisão."""
    casos = carregar_casos(caminho)
    estado = EstadoDaFrota()
    acertos = acertos_alto = total_alto = total_falhas = 0
    erros: list[dict] = []
    for registro in casos:
        decisao = decidir(registro, estado)
        correta = registro["acao_correta"]
        total_alto += decisao == "alto"
        total_falhas += registro["falhou_depois"]
        acertos_alto += decisao == "alto" and registro["falhou_depois"] == 1
        if decisao == correta:
            acertos += 1
        else:
            erros.append({"id_caso": registro["id_caso"], "decidiu": decisao, "correta": correta})
        estado.registrar_desfecho(registro)
    return {
        "caminho": str(caminho),
        "total": len(casos),
        "acertos": acertos,
        "falhas": total_falhas,
        "f1": nota_f1(acertos_alto, total_alto, total_falhas),
        "distribuicao": dict(Counter(registro["acao_correta"] for registro in casos)),
        "erros": erros,
    }


def imprimir(resultado: dict) -> None:
    """Mostra a métrica, o valor, o conjunto e a lista de onde o agente erra."""
    print("Métrica primária: nota F1 para falhas (risco alto contra a coluna Machine failure)")
    print(f"Valor: F1 = {round(resultado['f1'], 4)}")
    print(f"Conjunto: {resultado['caminho']} — {resultado['total']} casos, "
          f"{resultado['falhas']} falhas, rotulados {resultado['distribuicao']}")
    print(f"Acerto do nível de risco: {resultado['acertos']}/{resultado['total']}")
    print("Onde erra (o rótulo que o agente não deu):")
    for erro in resultado["erros"]:
        print(f"  caso {erro['id_caso']}: decidiu {erro['decidiu']}, correto era {erro['correta']}")


if __name__ == "__main__":
    imprimir(medir())

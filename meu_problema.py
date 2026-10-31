"""Instância ampliada de triagem de manutenção, baseada no exemplo do Lab 03.

Os resultados das verificações e os esforços são dados sintéticos para a
formulação didática; não representam medições de uma fábrica real.
"""

from __future__ import annotations

VERIFICACOES: tuple[tuple[str, float, bool, bool], ...] = (
    # (verificação da ordem de serviço, esforço em minutos, condição identificada?, essencial?)
    ("estimar risco elevado de falha pela leitura dos sensores", 2.0, True, True),
    ("verificar aplicabilidade da NR-10 à intervenção elétrica", 1.0, True, True),
    ("verificar aplicabilidade da NR-12 à intervenção na máquina", 1.0, True, True),
    ("verificar aplicabilidade da NR-35 à intervenção em altura", 1.0, False, True),
    ("avaliar necessidade de bloqueio e etiquetagem", 2.0, True, True),
    ("consultar histórico de ordens de serviço semelhantes", 3.0, False, False),
    ("inspecionar proteções e intertravamentos da máquina", 2.0, False, True),
    ("testar a resposta do botão de parada de emergência", 1.0, True, True),
    ("comparar torque, rotação e desgaste com as regras de falha documentadas", 2.5, True, True),
    ("confirmar os pontos de isolamento de energia da intervenção", 1.5, True, True),
    ("inspecionar o estado da ferramenta e sua lubrificação", 1.5, False, True),
    ("confirmar a disponibilidade de peças de reposição", 2.0, False, False),
)

ESSENCIAIS: tuple[str, ...] = tuple(
    nome for nome, _, _, essencial in VERIFICACOES if essencial
)


class MeuProblema:
    """Formula a ordem de verificações para triagem de uma ordem de serviço."""

    def __init__(self) -> None:
        self._por_nome = {
            nome: (custo, positivo)
            for nome, custo, positivo, _ in VERIFICACOES
        }
        self.estado_inicial: tuple[tuple[str, ...], tuple[str, ...]] = ((), ())

    def acoes(self, estado: tuple[tuple[str, ...], tuple[str, ...]]) -> list[str]:
        feitas, _ = estado
        return [nome for nome in self._por_nome if nome not in feitas]

    def transicao(
        self,
        estado: tuple[tuple[str, ...], tuple[str, ...]],
        acao: str,
    ) -> tuple[tuple[str, ...], tuple[str, ...]]:
        feitas, positivas = estado
        _, positivo = self._por_nome[acao]
        novas_feitas = tuple(sorted((*feitas, acao)))
        if positivo:
            return novas_feitas, tuple(sorted((*positivas, acao)))
        return novas_feitas, positivas

    def objetivo(self, estado: tuple[tuple[str, ...], tuple[str, ...]]) -> bool:
        feitas, _ = estado
        return set(ESSENCIAIS).issubset(feitas)

    def custo(
        self,
        estado: tuple[tuple[str, ...], tuple[str, ...]],
        acao: str,
        estado_seguinte: tuple[tuple[str, ...], tuple[str, ...]],
    ) -> float:
        custo_acao, _ = self._por_nome[acao]
        return custo_acao


MEU_PROBLEMA = MeuProblema()

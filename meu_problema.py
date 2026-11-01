"""Instância ampliada de triagem de manutenção, baseada no exemplo do Lab 03.

Usa a classe `Diagnostico` do catálogo, sem alterações, com os dados deste domínio. As duas
heurísticas do Lab 05 vêm com essa classe.

Os resultados das verificações e os esforços são dados sintéticos para a
formulação didática; não representam medições de uma fábrica real.
"""

from __future__ import annotations

from comum.problemas.diagnostico import Diagnostico, Verificacao

VERIFICACOES: tuple[Verificacao, ...] = (
    # (verificação da ordem de serviço, esforço em minutos, condição identificada?, essencial?)
    Verificacao("estimar risco elevado de falha pela leitura dos sensores", 2.0, True, True),
    Verificacao("verificar aplicabilidade da NR-10 à intervenção elétrica", 1.0, True, True),
    Verificacao("verificar aplicabilidade da NR-12 à intervenção na máquina", 1.0, True, True),
    Verificacao("verificar aplicabilidade da NR-35 à intervenção em altura", 1.0, False, True),
    Verificacao("avaliar necessidade de bloqueio e etiquetagem", 2.0, True, True),
    Verificacao("consultar histórico de ordens de serviço semelhantes", 3.0, False, False),
    Verificacao("inspecionar proteções e intertravamentos da máquina", 2.0, False, True),
    Verificacao("testar a resposta do botão de parada de emergência", 1.0, True, True),
    Verificacao(
        "comparar torque, rotação e desgaste com as regras de falha documentadas",
        2.5, True, True,
    ),
    Verificacao("confirmar os pontos de isolamento de energia da intervenção", 1.5, True, True),
    Verificacao("inspecionar o estado da ferramenta e sua lubrificação", 1.5, False, True),
    Verificacao("confirmar a disponibilidade de peças de reposição", 2.0, False, False),
)

MEU_PROBLEMA = Diagnostico(VERIFICACOES)

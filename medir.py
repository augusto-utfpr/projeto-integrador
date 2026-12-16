"""medir.py — a medição da linha de base sobre os casos rotulados.

Roda o agente (a função `decidir` e o estado do `esqueleto.py`) sobre o
conjunto de casos, caso a caso, em ordem, e imprime as três informações que o
slide 28 cobra que o aluno traga:

  1. A MÉTRICA — qual é (a primária do `agent-spec.md`, a nota F1);
  2. O VALOR — quanto deu;
  3. O CONJUNTO — sobre quais casos, quantos são e como se distribuem.

E acrescenta a leitura mais valiosa (slide 30): ONDE o agente erra — a lista
dos casos com decisão diferente do rótulo, que é a matéria-prima da análise
escrita da entrega final.

Uso:  python medir.py            (usa o CAMINHO_DOS_CASOS do esqueleto)
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import esqueleto


def nota_f1(acertos_alto: int, total_alto: int, total_falhas: int) -> float:
    """A fórmula da seção 1 do `agent-spec.md`: F1 = 2 × P × C ÷ (P + C)."""
    precisao = acertos_alto / total_alto if total_alto else 0.0
    cobertura = acertos_alto / total_falhas if total_falhas else 0.0
    soma = precisao + cobertura
    return 2 * precisao * cobertura / soma if soma else 0.0


def medir(caminho: str | Path, decidir=None, classe_estado=None) -> dict:
    """Roda o agente sobre os casos e devolve o resultado da medição.

    O agente decide caso a caso; depois de cada decisão, o ambiente revela o
    desfecho e o estado interno se atualiza — é o ciclo percepção → decisão →
    ação → observação do agente baseado em modelo. O caminho vem por parâmetro
    (com as mesmas colunas, a troca do conjunto é uma linha, slide 29); sem
    parâmetro, o configurado no esqueleto.
    """
    decidir = decidir or esqueleto.decidir
    classe_estado = classe_estado or esqueleto.EstadoDaFrota
    casos = esqueleto.carregar_casos(caminho)
    estado = classe_estado()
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
            erros.append({"id_caso": registro["id_caso"],
                          "decidiu": decisao, "correta": correta})
        estado.registrar_desfecho(registro)
    total = len(casos)
    rotulos = Counter(registro["acao_correta"] for registro in casos)
    return {
        "caminho": str(caminho),
        "total": total,
        "acertos": acertos,
        "falhas": total_falhas,
        "f1": nota_f1(acertos_alto, total_alto, total_falhas),
        "distribuicao": dict(rotulos),
        "erros": erros,
    }


def imprimir(resultado: dict, nome_da_metrica: str) -> None:
    """As três informações do slide 28, e a lista de onde erra (slide 30)."""
    print(f"Métrica primária: {nome_da_metrica}")
    print(f"Valor: F1 = {round(resultado['f1'], 4)}")
    print(f"Conjunto: {resultado['caminho']} — {resultado['total']} casos, "
          f"{resultado['falhas']} falhas, rotulados {resultado['distribuicao']}")
    print(f"Acerto do nível de risco: {resultado['acertos']}/{resultado['total']}")
    if resultado["erros"]:
        print("Onde erra (o rótulo que o agente não deu):")
        for erro in resultado["erros"]:
            print(f"  caso {erro['id_caso']}: decidiu "
                  f"{erro['decidiu']}, correto era {erro['correta']}")
    else:
        print("Onde erra: em nenhum dos casos — cuidado com um conjunto só "
              "de casos fáceis (slide 24: número bonito e inútil).")


def medir_e_imprimir(caminho: str | Path, decidir, classe_estado) -> None:
    resultado = medir(caminho, decidir, classe_estado)
    imprimir(resultado, "nota F1 para falhas "
                        "(risco alto contra a coluna Machine failure)")


if __name__ == "__main__":
    medir_e_imprimir(esqueleto.CAMINHO_DOS_CASOS,
                     esqueleto.decidir, esqueleto.EstadoDaFrota)

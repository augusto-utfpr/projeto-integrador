"""Arquivo de apoio parcial para a AO1 da D3: compara a linha de base (A) com a variante B.

Fica na raiz do repositório, junto com o `acertos.csv`. 
"""
import csv
import sys
import time
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent
if str(RAIZ / "src") not in sys.path:
    sys.path.insert(0, str(RAIZ / "src"))

# Do próprio projeto, src/ams/baseline.py:
# decidir() é a variante A; EstadoDaFrota guarda as falhas recentes; carregar_casos() lê o CSV.
from ams.baseline import (  # noqa: E402
    EstadoDaFrota,
    carregar_casos,
    decidir,
    passou_de_um_limite,
)

# Seus 60 casos rotulados (30 da D2 + 30 novos do AI4I 2020).
ARQUIVO_DE_CASOS = RAIZ / "data" / "casos" / "casos-avaliacao.csv"
ARQUIVO_ACERTOS = RAIZ / "acertos.csv"


# --- Variante B ---------------------------------------------------------------
# Um agente parecido com a variante A (decidir() de src/ams/baseline.py), com uma
# regra nova ou bem diferente. Tem que mudar o comportamento: ajustar um limite
# em poucos décimos não conta.
#
# A minha mudança:
# R: Acrescenta a regra `desgaste >= 210` minutos para risco `alto` (para encontrar
#    as falhas de desgaste que a linha de base perdia) e troca a memória de falhas
#    da frota (que misturava máquinas diferentes) por uma faixa de atenção física
#    `desgaste >= 180` minutos para risco `medio`.

def decidir_b(caso, estado):
    if passou_de_um_limite(caso) or caso["desgaste"] >= 210:
        return "alto"
    if caso["desgaste"] >= 180:
        return "medio"
    return "baixo"


# --- Acertos de A e B nos mesmos casos (item 1 do enunciado) -------------------
# 1 = acertou a ação, 0 = errou. Grava o acertos.csv que os labs 05 e 06 leem.

def contar_acertos(casos, funcao_de_decisao):
    estado = EstadoDaFrota()
    acertos = []
    for caso in casos:
        decisao = funcao_de_decisao(caso, estado)
        if decisao == caso["acao_correta"]:
            acertos.append(1)
        else:
            acertos.append(0)
        estado.registrar_desfecho(caso)   # o agente fica sabendo se a máquina falhou
    return acertos


casos = carregar_casos(ARQUIVO_DE_CASOS)
acertos_a = contar_acertos(casos, decidir)
acertos_b = contar_acertos(casos, decidir_b)

with open(ARQUIVO_ACERTOS, "w", newline="") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["linha_de_base", "alerta_desgaste"])
    for i in range(len(casos)):
        escritor.writerow([acertos_a[i], acertos_b[i]])

print(len(casos), "casos")
print("A acertou", sum(acertos_a), "· B acertou", sum(acertos_b))
for i in range(len(casos)):
    if acertos_a[i] != acertos_b[i]:
        print("discordam no", casos[i]["id_caso"], "· A:", acertos_a[i], "· B:", acertos_b[i])

if acertos_a == acertos_b:
    print("A e B acertaram os mesmos casos. A regra nova da B já foi escrita?")


# --- Latência da linha de base, p50 e p95 (item 2 do enunciado) ----------------
# Cronometra cada decisão, passando 50 vezes pelos casos.

tempos = []
for rodada in range(50):
    estado = EstadoDaFrota()
    for caso in casos:
        inicio = time.perf_counter()
        decidir(caso, estado)
        tempos.append((time.perf_counter() - inicio) * 1_000_000)   # em microssegundos
        estado.registrar_desfecho(caso)

print("latência (µs) em", len(tempos), "decisões:",
      "p50", round(np.percentile(tempos, 50), 1),
      "· p95", round(np.percentile(tempos, 95), 1),
      "· média", round(np.mean(tempos), 1),
      "· máximo", round(np.max(tempos), 1))


# O intervalo de confiança e o tamanho de amostra ficam no notebook (depois do E3, entregues com a N2).

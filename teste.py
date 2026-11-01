"""Testes do Laboratório 06 — a prova de que o baseline e a medição estão de pé.

Como usar (da pasta principal do projeto):
    python -m pytest teste.py -q

Quatro famílias:

  1. AS REGRAS — cada condição de `decidir` dispara no caso que a define,
     e a ORDEM das condições importa (a primeira que casa decide);
  2. O ESTADO INTERNO — falhas contam dentro da janela e envelhecem fora
     dela; sem desfecho, o estado não muda;
  3. O GABARITO DOS 30 CASOS — os erros do agente sobre
     `data/casos/casos-baseline.csv`, caso a caso, e a métrica final: F1 de
     0,8235 e 12/30. Os erros são a matéria-prima da análise escrita;
  4. A TROCA — o mesmo medidor rodando sobre OUTRO arquivo de casos, com as
     mesmas colunas, sem tocar em código: a troca é uma linha (slide 29).
"""

from __future__ import annotations

import csv

import esqueleto
from ams import baseline
from medir import medir

# Os 18 erros sobre os 30 casos: id do caso → o que o agente decidiu.
ERROS_ESPERADOS = {
    "U4383": "baixo", "U4385": "baixo", "U4386": "baixo", "U5488": "baixo",
    "U5490": "baixo", "U5492": "medio", "U5493": "medio", "U5494": "medio",
    "U5495": "medio", "U5496": "medio", "U5497": "medio", "U9010": "baixo",
    "U9011": "baixo", "U9012": "baixo", "U9013": "baixo", "U9014": "baixo",
    "U9016": "baixo", "U9019": "medio",
}


def _registro(**mudancas) -> dict:
    base = {"id_caso": "T1", "udi": 100, "tipo": "M", "temperatura_ar": 298.0,
            "temperatura_processo": 309.0, "rotacao": 1500, "torque": 40.0,
            "desgaste": 100, "acao_correta": "baixo", "falhou_depois": 0}
    base.update(mudancas)
    return base


# --- 1. as regras -----------------------------------------------------------

def test_leitura_normal_tem_risco_baixo():
    estado = esqueleto.EstadoDaFrota()
    assert esqueleto.decidir(_registro(), estado) == "baixo"


def test_condicao_reativa_com_potencia_baixa_demais():
    estado = esqueleto.EstadoDaFrota()
    decisao = esqueleto.decidir(_registro(rotacao=2861, torque=4.6), estado)
    assert decisao == "alto"


def test_condicao_reativa_com_potencia_alta_demais():
    estado = esqueleto.EstadoDaFrota()
    decisao = esqueleto.decidir(_registro(rotacao=2000, torque=60.0), estado)
    assert decisao == "alto"


def test_estado_interno_da_risco_medio_apos_duas_falhas():
    estado = esqueleto.EstadoDaFrota()
    estado.registrar_desfecho(_registro(udi=95, falhou_depois=1))  # primeira falha
    assert esqueleto.decidir(_registro(udi=100), estado) == "baixo"
    estado.registrar_desfecho(_registro(udi=97, falhou_depois=1))
    assert esqueleto.decidir(_registro(udi=100), estado) == "medio"


def test_a_ordem_das_condicoes_importa():
    estado = esqueleto.EstadoDaFrota()
    for udi in (95, 97):
        estado.registrar_desfecho(_registro(udi=udi, falhou_depois=1))
    leitura_critica = _registro(udi=100, rotacao=2861, torque=4.6)
    assert esqueleto.decidir(leitura_critica, estado) == "alto", (
        "com leitura crítica, risco alto — a condição reativa vem primeiro")


def test_o_limite_de_esforco_depende_do_tipo_de_produto():
    estado = esqueleto.EstadoDaFrota()
    leitura = {"desgaste": 220, "torque": 55.0}  # desgaste × torque = 12.100
    assert esqueleto.decidir(_registro(tipo="L", **leitura), estado) == "alto"
    assert esqueleto.decidir(_registro(tipo="H", **leitura), estado) == "baixo"


# --- 2. o estado interno e a janela -----------------------------------------

def test_falha_envelhece_fora_da_janela():
    estado = esqueleto.EstadoDaFrota()
    estado.registrar_desfecho(_registro(udi=80, falhou_depois=1))
    estado.registrar_desfecho(_registro(udi=95, falhou_depois=1))
    assert estado.falhas_recentes(100) == 1


def test_sem_desfecho_o_estado_nao_muda():
    estado = esqueleto.EstadoDaFrota()
    estado.registrar_desfecho(_registro(udi=95, falhou_depois=0))
    assert estado.falhas_recentes(100) == 0


# --- 3. o gabarito dos 30 casos ----------------------------------------------

def test_a_metrica_final_e_os_erros_dos_trinta_casos():
    resultado = medir(esqueleto.CAMINHO_DOS_CASOS)
    assert resultado["total"] == 30
    assert (resultado["acertos"], round(resultado["f1"], 4)) == (12, 0.8235)
    erros = {erro["id_caso"]: erro["decidiu"] for erro in resultado["erros"]}
    assert erros == ERROS_ESPERADOS, (
        "os erros são a matéria-prima da análise escrita — mudaram, muda a "
        "análise")


def test_esqueleto_e_baseline_dao_o_mesmo_resultado():
    # As regras estão nos dois arquivos: uma mudança em um precisa ir para o outro.
    resultado = medir(esqueleto.CAMINHO_DOS_CASOS)
    copia = baseline.medir()
    assert (resultado["f1"], resultado["erros"]) == (copia["f1"], copia["erros"])


# --- 4. a troca do conjunto é uma linha ---------------------------------------

def test_o_medidor_roda_sobre_outro_arquivo_sem_tocar_em_codigo(tmp_path):
    casos_novos = tmp_path / "meus_casos.csv"
    with casos_novos.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(_registro()))
        escritor.writeheader()
        escritor.writerow(_registro(udi=1, id_caso="M01"))
        escritor.writerow(_registro(udi=2, id_caso="M02", rotacao=2861, torque=4.6,
                                    acao_correta="alto", falhou_depois=1))
    resultado = medir(casos_novos)
    assert resultado["total"] == 2
    assert resultado["acertos"] == 2

"""Testes da linha de base. São adaptados das quatro famílias do `teste.py` do Laboratório 6."""

from __future__ import annotations

import csv
from pathlib import Path

import pytest

from ams import baseline


def _registro(**mudancas) -> dict:
    base = {"id_caso": "T1", "udi": 100, "tipo": "M", "temperatura_ar": 298.0,
            "temperatura_processo": 309.0, "rotacao": 1500, "torque": 40.0, "desgaste": 100,
            "acao_correta": "baixo", "falhou_depois": 0, "grupo": "teste"}
    base.update(mudancas)
    return base


def _gravar_casos(caminho: Path, *casos: dict) -> Path:
    with caminho.open("w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(_registro()))
        escritor.writeheader()
        escritor.writerows(casos)
    return caminho


# --- 1. as regras ---------------------------------------------------------------------------


def test_leitura_normal_tem_risco_baixo():
    assert baseline.decidir(_registro(), baseline.EstadoDaFrota()) == "baixo"


@pytest.mark.parametrize("mudancas", [
    {"temperatura_processo": 306.0, "rotacao": 1300},  # a máquina não consegue perder calor
    {"rotacao": 2861, "torque": 4.6},                  # potência baixa demais
    {"rotacao": 2000, "torque": 60.0},                 # potência alta demais
    {"tipo": "L", "desgaste": 220, "torque": 55.0},    # esforço grande demais
])
def test_cada_limite_fisico_da_risco_alto(mudancas):
    assert baseline.decidir(_registro(**mudancas), baseline.EstadoDaFrota()) == "alto"


def test_o_limite_de_esforco_depende_do_tipo_de_produto():
    leitura = {"desgaste": 220, "torque": 55.0}  # desgaste × torque = 12.100
    estado = baseline.EstadoDaFrota()
    assert baseline.decidir(_registro(tipo="L", **leitura), estado) == "alto"
    assert baseline.decidir(_registro(tipo="H", **leitura), estado) == "baixo"


def test_duas_falhas_recentes_dao_risco_medio():
    estado = baseline.EstadoDaFrota()
    estado.registrar_desfecho(_registro(udi=95, falhou_depois=1))
    assert baseline.decidir(_registro(udi=100), estado) == "baixo"
    estado.registrar_desfecho(_registro(udi=97, falhou_depois=1))
    assert baseline.decidir(_registro(udi=100), estado) == "medio"


def test_a_ordem_das_condicoes_importa():
    estado = baseline.EstadoDaFrota()
    estado.registrar_desfecho(_registro(udi=95, falhou_depois=1))
    estado.registrar_desfecho(_registro(udi=97, falhou_depois=1))
    assert baseline.decidir(_registro(udi=100, rotacao=2861, torque=4.6), estado) == "alto"


# --- 2. o estado interno e a janela ---------------------------------------------------------


def test_falha_antiga_sai_da_janela():
    estado = baseline.EstadoDaFrota()
    estado.registrar_desfecho(_registro(udi=80, falhou_depois=1))
    estado.registrar_desfecho(_registro(udi=95, falhou_depois=1))
    assert estado.falhas_recentes(100) == 1


def test_sem_falha_o_estado_nao_muda():
    estado = baseline.EstadoDaFrota()
    estado.registrar_desfecho(_registro(udi=95, falhou_depois=0))
    assert estado.falhas_recentes(100) == 0


def test_o_agente_nao_ve_o_desfecho_antes_de_decidir(tmp_path: Path):
    caso = _registro(falhou_depois=1, acao_correta="alto")
    assert baseline.medir(_gravar_casos(tmp_path / "casos.csv", caso))["acertos"] == 0


# --- 3. o conjunto guardado -----------------------------------------------------------------


def test_o_conjunto_tem_trinta_casos_e_casos_dificeis():
    casos = baseline.carregar_casos(baseline.CAMINHO_DOS_CASOS)
    grupos = {caso["grupo"] for caso in casos}
    assert len(casos) == 30
    assert sum(grupo.startswith("atípico") for grupo in grupos) == 2
    assert "difícil: falha por sorteio" in grupos


def test_o_numero_da_linha_de_base_nao_mudou():
    # Se as regras ou os casos mudarem, este número e o relatório precisam mudar juntos.
    resultado = baseline.medir()
    assert round(resultado["f1"], 4) == 0.8235
    assert resultado["acertos"] == 12


# --- 4. a troca do conjunto -----------------------------------------------------------------


def test_a_medicao_roda_sobre_outro_arquivo(tmp_path: Path):
    outro = _gravar_casos(
        tmp_path / "meus_casos.csv",
        _registro(udi=1, id_caso="A"),
        _registro(udi=2, id_caso="B", rotacao=2861, torque=4.6, acao_correta="alto",
                  falhou_depois=1),
    )
    resultado = baseline.medir(outro)
    assert (resultado["total"], resultado["acertos"], resultado["f1"]) == (2, 2, 1.0)

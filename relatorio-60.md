# O meu dado, com rigor — relatório do Laboratório 03

Conjunto: `..\data\casos\casos-avaliacao.csv` · 60 linhas · 11 variáveis

Medidas geradas pelo `medidas.py`: desvio padrão amostral (ddof=1),
quartis por interpolação linear, extremos pela regra da amplitude
interquartil — fora de 1,5 × a caixa (slide 24). As medidas são do
programa; as decisões são SUAS. Preencha todos os blocos `R:` e
confira com `python teste.py`.

## Medidas por variável

| variável | tipo | n | faltantes | média | mediana | desvio | Q1 | Q3 | AIQ | mín | máx |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| id_caso | categórica (60 valores; moda: U1126) | 60 | 0 | — | — | — | — | — | — | — | — |
| udi | numérica | 60 | 0 | 5413.1667 | 4940.0000 | 2652.3614 | 4259.7500 | 8199.2500 | 3939.5000 | 1121.0000 | 9019.0000 |
| tipo | categórica (3 valores; moda: L) | 60 | 0 | — | — | — | — | — | — | — | — |
| temperatura_ar | numérica | 60 | 0 | 300.0967 | 300.5500 | 2.5187 | 297.2000 | 302.6000 | 5.4000 | 296.5000 | 302.9000 |
| temperatura_processo | numérica | 60 | 0 | 309.9517 | 310.4000 | 1.6449 | 308.0750 | 311.0000 | 2.9250 | 307.6000 | 312.5000 |
| rotacao | numérica | 60 | 0 | 1511.1500 | 1454.5000 | 168.6811 | 1375.7500 | 1620.5000 | 244.7500 | 1258.0000 | 2001.0000 |
| torque | numérica | 60 | 0 | 42.9517 | 41.3000 | 12.2387 | 33.8250 | 51.7000 | 17.8750 | 20.7000 | 69.0000 |
| desgaste | numérica | 60 | 0 | 122.3167 | 120.5000 | 85.3758 | 12.0000 | 210.5000 | 198.5000 | 0.0000 | 233.0000 |
| acao_correta | categórica (3 valores; moda: medio) | 60 | 0 | — | — | — | — | — | — | — | — |
| falhou_depois | numérica | 60 | 0 | 0.2667 | 0.0000 | 0.4459 | 0.0000 | 1.0000 | 1.0000 | 0.0000 | 1.0000 |
| grupo | categórica (5 valores; moda: sem falha) | 60 | 0 | — | — | — | — | — | — | — | — |

## Extremos marcados (fora de 1,5 × a caixa — slide 24)

### Extremos de `rotacao` — 1 valor(es), limites [1008.6250; 1987.6250]

| linha | valor |
|---:|---:|
| 19 | 2001.0000 |

Decisão sobre ESTES extremos — manter ou remover, caso a caso,
com o motivo (slide 25: quem remove sem dizer, mente por omissão):

R: Manter o caso da linha 19 (`U4263`, com `2.001` rotações por minuto). Não é erro de sensor: o torque é baixo (`20,7` newton-metro), a potência está normal (`4.337,6` watts) e a máquina não falhou. Tirar esse caso muda pouco a média (`-8,30` rotações por minuto) e a mediana (`-4,50`), mas apagaria um teste real contra alarme falso.


## Faltantes (os três mecanismos do slide 26)

Nenhuma variável tem valores faltantes.

## As quatro perguntas do slide 29

**1. Média e mediana se separam em alguma variável? Em qual?**

R: Sim, principalmente em `rotacao`: a média é `1.511,15` e a mediana é `1.454,50` rotações por minuto (diferença de `56,65`), puxada para cima por leituras rápidas com torque baixo. Em `torque` a diferença é menor (`42,95` contra `41,30`). Nas temperaturas e no desgaste, média e mediana ficam quase iguais.

**2. Quantos extremos foram marcados, e quantos você decidiu manter?**

R: Foi marcado apenas `1` extremo (`rotacao = 2.001` na linha 19, caso `U4263`), e a decisão foi manter `1` de `1`.

**3. Algum faltante parece do terceiro mecanismo?**

R: Não há células vazias nas 660 células do arquivo (`0` faltantes). Os 3 casos com marcação de causa atípica na base original (`U9016`, `U5490` e `U5496`) apontam para perda condicional (`MAR`), ligada à regra de marcação da base, e não para o terceiro mecanismo (`MNAR`).

**4. O que a análise da D1 não tinha visto?**

R: A análise da disciplina 1 olhou os 10.000 registros inteiros (3,4% de falhas) e não examinou este recorte de 60 casos (26,7% de falhas), nem verificou a assimetria de rotação e o efeito de manter ou remover o único extremo (`U4263`) nesse conjunto menor.

## Comparação com a análise exploratória da D1

O que mudou de lá para cá — o que a análise de lá não tinha visto,
e o que estas decisões escritas mudam no conjunto que a D5 vai usar:

R: Nos 10.000 registros da disciplina 1 havia centenas de extremos de rotação e torque ligados a falhas. Nos 60 casos ampliados da avaliação, apareceu só 1 extremo (`U4263`), sem falha, e decidimos mantê-lo para testar se o agente evita alarmes falsos em rotação alta. Também ficou registrado que não há células vazias e que a proporção de falhas aqui (`26,7%`) é muito maior que na base inteira (`3,4%`), o que precisa ser lembrado ao comparar modelos na disciplina 5.

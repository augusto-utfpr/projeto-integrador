# Conclusão — meu agente melhorou? (Laboratório 06)

Conjunto: acertos.csv · 60 casos pareados · semente 20260901

Os números que a frase precisa (slide 10 do D3-E4), já medidos:

- tabela (slide 8): ambos acertam 12; só linha_de_base 5; só alerta_desgaste 29; ambos erram 14
- pares discordantes: 34 (29 favoráveis a alerta_desgaste, 5 favoráveis a linha_de_base)
- teste pareado: qui_quadrado_aproximado (p = 0.0000) — escolhido porque 34 ≥ 25 discordantes
- diferença observada: alerta_desgaste +40.00 pontos percentuais sobre linha_de_base
- intervalo da diferença, 95%: [+23.33; +55.04] pontos
- desfecho (slide 9): INTERVALO TODO POSITIVO — a diferença é consistente com melhoria: trocar de versão, se o custo compensar.

## A frase de conclusão defensável (slide 10)

As quatro peças: (1) a diferença observada, com a unidade; (2) o
intervalo, com o nível; (3) sobre quantos casos, e como obtidos;
(4) o que isso permite ou não permite decidir. O formato está no
slide 11. Escreva a SUA frase, com os números acima:

R: Na métrica primária (acerto do nível de risco em `acertos.csv`), a versão `alerta_desgaste` acertou 24 casos a mais que a `linha_de_base` (+40,00 pontos percentuais, passando de 17/60 = 28,33% para 41/60 = 68,33%), com intervalo de confiança de 95% exploratório de [+23,33; +55,04] pontos percentuais (semente 20260901), sobre 60 registros pareados do conjunto AI4I 2020 (usados como substitutos de ordens de serviço, em 6 blocos seguidos de 10 linhas; 34 pares discordantes, teste qui-quadrado aproximado, p < 0,0001). Embora o intervalo pareado seja todo positivo, a decisão é não trocar de versão agora porque a `alerta_desgaste` violou a trava de alarmes falsos (9 alarmes falsos, ou 2,25 por falha extra, acima do teto de 2,0), reduziu a nota F1 de 0,8571 para 0,7805 e a leitura de `acertos.csv` é exploratória pela dependência entre blocos e pelo vazamento parcial dos 30 casos da disciplina 2 — deixando a confirmação para o conjunto de espera independente da disciplina 7.

## As quatro perguntas do slide 7

1. **Quantos pares discordantes você teve?**
   34 pares discordantes em 60 casos (29 favoráveis a `alerta_desgaste` e 5 favoráveis a `linha_de_base`).
2. **O teste usou a versão exata ou a aproximada?**
   Usou a versão aproximada (`qui_quadrado_aproximado`, `p < 0,0001`), porque 34 pares discordantes é maior ou igual ao limite de 25.
3. **Qual é o intervalo da diferença, e ele inclui zero?**
   O intervalo de 95% da diferença é `[+23,33; +55,04]` pontos percentuais (semente `20260901`), e ele **não inclui o zero** (é todo positivo).
4. **Qual seria a sua recomendação a quem paga a conta?**
   Recomendo não trocar de versão agora. Embora o ganho na métrica primária (acerto do nível de risco em `acertos.csv`) seja de `+40,00` pontos percentuais com intervalo de 95% todo positivo (`[+23,33; +55,04]` pontos), essa leitura é exploratória porque os 60 registros do AI4I 2020 vêm em 6 blocos seguidos e há vazamento parcial dos 30 casos da disciplina 2. Além disso, a `alerta_desgaste` violou a trava de alarmes falsos (9 alarmes falsos, ou 2,25 por falha extra, acima do teto de 2,0) e reduziu a nota F1 de 0,8571 para 0,7805. Antes de trocar, vale confirmar o desempenho no conjunto de espera independente da disciplina 7.

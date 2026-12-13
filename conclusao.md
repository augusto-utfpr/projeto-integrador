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

R: A versão `alerta_desgaste` acertou 24 casos a mais que a `linha_de_base`, +40,00 pontos percentuais no acerto do nível de risco, com intervalo de 95% de [+23,33; +55,04] pontos (semente 20260901), sobre 60 casos pareados reais do AI4I 2020 (30 da reserva da D2 e 30 novos; 34 pares discordantes, teste qui-quadrado aproximado, p < 0,0001); como o intervalo é todo positivo, a melhoria não parece acaso e vale trocar se o custo dos 9 alarmes falsos compensar e o ganho se confirmar em casos novos fora dos 30 da D2.

## As quatro perguntas do slide 7

1. **Quantos pares discordantes você teve?**
   34 pares discordantes em 60 casos (29 favoráveis a `alerta_desgaste` e 5 favoráveis a `linha_de_base`).
2. **O teste usou a versão exata ou a aproximada?**
   Usou a versão aproximada (`qui_quadrado_aproximado`, `p < 0,0001`), porque 34 pares discordantes é maior ou igual ao limite de 25.
3. **Qual é o intervalo da diferença, e ele inclui zero?**
   O intervalo de 95% da diferença é `[+23,33; +55,04]` pontos percentuais (semente `20260901`), e ele **não inclui o zero** (é todo positivo).
4. **Qual seria a sua recomendação a quem paga a conta?**
   Recomendo trocar para a `alerta_desgaste` se o custo de lidar com mais alarmes falsos compensar: ela melhorou em `+40,00` pontos percentuais o acerto do nível de risco (faixa de `+23,33` a `+55,04` pontos) e pegou todas as 16 falhas, mas gerou 9 alarmes falsos em ferramentas gastas; também vale validar em casos novos fora dos 30 primeiros que inspiraram a regra.

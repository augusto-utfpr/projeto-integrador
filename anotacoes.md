# Anotações — Laboratório 02, a descida à mão

> O critério do slide 11: as quatro perguntas respondidas por escrito, com o
> número que sustenta cada resposta. Preencha a tabela rodando o esqueleto
> com as três taxas do slide 12 e copiando a última linha de cada execução.

## A última linha de cada taxa

| Taxa | Última linha da saída (perda, w, b) |
|---|---|
| 0,001 | `passo  200 perda 22462.1 w 215.016 b -17.7381` |
| 0,1 | `passo  200 perda 0.752176 w 300.008 b 4.91185` |
| 1,5 | `passo  200 perda inf w -3.12216e+190 b 4.826e+189` |

## As quatro perguntas do slide 11

**1. A perda está caindo a cada passo, ou oscilando?**

R: Depende da taxa de aprendizado (o tamanho de cada passo da atualização). Com taxa `0,001`, a perda cai em todos os 200 passos, indo de `284802` no passo 1 para `22462.1` no passo 200, sem oscilar. Com taxa `0,1`, ela cai rapidamente de `284802` no passo 1 para `36734.6` no passo 2, chega a `58.5538` no passo 10 e alcança `0.752176` no passo 53, mantendo esse valor até o fim, sem oscilação relevante. Com taxa `1,5`, a perda não cai: ela dispara desde o início, pulando de `284802` no passo 1 para `2.14358e+07` no passo 2 e crescendo sem controle.

**2. Ela estabiliza, ou continua descendo até o fim?**

R: Com taxa `0,001`, a perda continua descendo até o fim e não estabiliza nos 200 passos (no passo 199 está em `22744.8` e no passo 200 ainda cai para `22462.1`). Com taxa `0,1`, ela estabiliza: a partir do passo 53 já fica em `0.752176` e permanece nesse patamar até o passo 200 (o valor não chega a zero porque os dados têm ruído aleatório com desvio padrão `1,0`). Com taxa `1,5`, ela não estabiliza: cresce até estourar o limite numérico e virar `inf` (infinito) no passo 161.

**3. Os pesos encontrados batem com os que geraram os dados?**

R: Os pesos verdadeiros usados para gerar os dados são `w = 300` e `b = 5`. Com taxa `0,1`, os pesos encontrados chegam muito perto: `w = 300.008` e `b = 4.91185` (diferenças de cerca de `0,008` em `w` e `0,088` em `b`, esperadas por causa do ruído nos 100 pontos). Com taxa `0,001`, ainda ficam longe no passo 200: `w = 215.016` e `b = -17.7381`. Com taxa `1,5`, divergem completamente e chegam a valores gigantescos sem utilidade: `w = -3.12216e+190` e `b = 4.826e+189`.

**4. Se algo divergiu, qual foi o primeiro passo estranho?**

R: A divergência ocorreu apenas na taxa `1,5`. O primeiro passo estranho foi logo o **passo 2**, quando a perda subiu em vez de cair, saltando de `284802` para `2.14358e+07` (cerca de 75 vezes maior em um único passo). Depois disso, ela continuou crescendo até virar `inf` (infinito) no **passo 161** (no passo 160 estava em `2.61423e+304`). Rodando com 350 passos (`--taxa 1.5 --passos 350`), o valor deixa de ser número e vira `nan` (sigla em inglês para "não é um número") no **passo 326**. Nas taxas `0,001` e `0,1`, não houve divergência.

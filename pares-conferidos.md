# O mapa do meu domínio — conferência (Laboratório 04)

Conjunto: manutencao · 384 dimensões antes da redução
Escolha registrada (slide 55): normalizado · semente da vizinhança: 20260901
Mapas: mapa-do-espaco.png (componentes principais à esquerda, vizinhança à direita) · pontos: mapa-pontos.csv

## Passo 4 — os três pares que você escolheu no mapa (slide 52)

| par | cosseno original | a vizinhança visual |
|---|---|---|
| (50, 51) | +0.7266 | confirma |
| (121, 151) | +0.7571 | confirma |
| (44, 81) | +0.2581 | NÃO confirma |

## As quatro perguntas do slide 53

1. Os dois métodos produzem os mesmos agrupamentos?
R: Não. O mapa da esquerda espalha os pontos numa nuvem só, misturando vários assuntos. O mapa da direita junta pares e pequenos grupos bem parecidos, deixando bloquinhos separados. Quando rodei sem normalizar, o desenho também mudou bastante nos dois lados.

2. Há grupo que só aparece em um deles?
R: Sim. No mapa da direita aparecem pares e grupinhos bem isolados sobre o mesmo assunto, como (50, 51) sobre a NR-12, (40, 41) sobre bloqueio da chave geral, (89, 90) sobre o registro da caldeira e (108, 109) sobre o compressor. No mapa da esquerda esses pontos ficam longe um do outro e perdidos no meio da nuvem.

3. Os vizinhos visuais confirmam no cosseno original?
R: Nem sempre. Dos três pares que conferi, dois confirmaram de verdade: (50, 51) deu +0.7266 e (121, 151) deu +0.7571. Mas o par (44, 81) estava pertinho no desenho e no cosseno original deu só +0.2581.

4. O que aconteceria com um vetor novo, fora do conjunto?
R: No mapa da esquerda dá para colocar o item novo direto no desenho usando a mesma conta pronta — testei com o 105 e ele caiu certinho em (-0.195, 0.242). No mapa da direita não existe conta pronta para encaixar um ponto novo; teria que refazer o mapa inteiro do zero.

## O caso em que o mapa enganou (critério do slide 52)

Par e o que a figura sugeria, e o que o cosseno original disse:

R: Par (44, 81). Os dois pontos apareceram perto um do outro no mapa da direita (e nem ficaram longe no da esquerda), dando a ideia de que as frases falavam do mesmo assunto. Mas a frase 44 é um aviso de segurança ("Não opere a prensa sem a barra antirrepetição instalada") e a 81 fala de um defeito hidráulico ("O cilindro hidráulico do basculante apresenta riscos na haste cromada"). O cosseno original deu +0.2581, bem baixo, mostrando que a proximidade no desenho enganou.

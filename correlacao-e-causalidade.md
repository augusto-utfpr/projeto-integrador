**Qual correlação real aparece nos seus dados?**

Nos 60 casos de avaliação (`data/casos/casos-avaliacao.csv`), a rotação do eixo e a falha da máquina andam em sentidos opostos: a correlação é de -0,42. Olhando só esse número, parece que girar mais devagar faz a máquina falhar.

**Existe alguma explicação de causa real para isso?**

Em parte, sim. Uma das regras de falha por calor acontece quando a rotação fica abaixo de 1.380 rotações por minuto e a diferença de temperatura fica pequena. Mas isso sozinho não explica uma correlação tão forte nos 60 casos.

**Qual é a primeira explicação sem relação de causa direta?**

Confundimento pelo torque (a força de giro do eixo). Uma terceira variável puxa as duas ao mesmo tempo: quando o torque sobe, a rotação cai (correlação de -0,91 nos 60 casos), e o torque alto causa falhas de esforço e de potência (correlação de +0,56 com falha). Quando separamos os 60 casos por faixa de torque, a ligação entre rotação e falha enfraquece (-0,16 abaixo de 50 newton-metro e -0,25 a partir de 50). Nos 10.000 registros completos do conjunto de dados, quando o torque é baixo (abaixo de 30 newton-metro), o sinal até inverte e vira +0,47: aí, girar rápido demais é que anda junto com falha.

**Qual é a segunda explicação sem relação de causa direta?**

Viés de seleção no jeito como os 60 casos foram escolhidos. Esse conjunto não é um sorteio da fábrica inteira: são seis trechos escolhidos para ter muitas falhas (16 em 60, ou 26,7%, contra 3,4% na base completa). Esses trechos têm falhas de calor, esforço e potência em rotação baixa, mas nenhuma falha de potência em rotação muito alta. Nos 10.000 registros completos, a correlação entre rotação e falha cai de -0,42 para -0,04, quase zero.

**O que isso muda para o agente?**

Não dá para criar uma regra simples dizendo "rotação baixa significa risco alto". Essa leitura apressada misturaria o efeito do torque com o recorte pequeno da amostra e geraria alarmes falsos. O agente precisa continuar olhando as variáveis juntas (calor, potência e esforço), não uma correlação isolada.

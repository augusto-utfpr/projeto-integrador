# Linha de base: Laboratório 6

A linha de base é um agente de regras, sem modelo de linguagem, medido em 30 casos. Este é o primeiro número medido, sem nenhum ajuste depois.

**Métrica primária:** nota F1 para falhas, a medida da seção 1 do `agent-spec.md`. Ela compara o risco alto dado pelo agente com a coluna `Machine failure`.

**Valor:** F1 = 0,8235.

**Conjunto:** `data/casos/casos-baseline.csv`, com 30 casos e 10 falhas. São três trechos seguidos do AI4I 2020: os registros 4383 a 4392, 5488 a 5497 e 9010 a 9019. A reserva do curso não foi usada.

**Onde o agente erra:** ele perde as três falhas que os sensores não explicam (U4386, U9016 e U9019), e os outros 15 dos 18 erros estão no nível médio, que tenta avisar que uma falha vem logo depois.

**Por quê:** essas três falhas não aparecem na leitura de agora, e o nível médio tenta prever o futuro só com as falhas recentes, sem saber o histórico de cada máquina.


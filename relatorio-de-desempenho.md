# Relatório de desempenho da linha de base

<!--
Item 3 da N2. Este relatório tem as quatro informações que o slide 28 do
E4 cobra, mais a leitura de onde erra (slide 30) — a saída do medir.py já
traz quase tudo pronto: rode `python medir.py` na pasta do D2-06 (ou do
seu projeto) e cole no lugar marcado. Responda NOS COLCHETES, apagando
nada das seções.
-->

**Projeto:** AMS, Assistente de Manutenção Segura · **Data:** 01/11/2026

## 1. A métrica primária

Nota F1 para falhas, de 0 a 1: `F1 = 2 × P × C ÷ (P + C)`, em que:

- `P` (precisão) = casos com risco alto em que houve falha ÷ todos os casos com risco alto.
- `C` (cobertura) = casos com risco alto em que houve falha ÷ todos os casos com falha.

## 2. O valor

Saída de `python medir.py`, que roda o agente de regras do projeto:

```text
Métrica primária: nota F1 para falhas (risco alto contra a coluna Machine failure)
Valor: F1 = 0.8235
Conjunto: data/casos/casos-baseline.csv — 30 casos, 10 falhas, rotulados {'medio': 14, 'alto': 10, 'baixo': 6}
Acerto do nível de risco: 12/30
```

O que a métrica mostra: o agente deu 7 alertas de risco alto, e todos estavam certos. Das 10 falhas, encontrou 7. Ou seja, ele não deu alarme falso, mas deixou passar 3 falhas. A nota passa da meta de 0,75 da seção 1 do `agent-spec.md`. Mas o nível de risco não passa da meta dele: o agente acertou 12 de 30, a meta é 15, e responder sempre "médio" já acertaria 14.

O limite desta nota: 33% destes casos são falhas, contra 3,4% nos 10.000 registros do conjunto de dados. Isso faz as notas parecerem mais altas aqui. A regra "sempre alertar", por exemplo, tira 0,50 nestes casos e 0,066 nos 10.000.

## 3. O conjunto

O arquivo é `data/casos/casos-baseline.csv`, com 30 casos e 10 falhas. São três trechos seguidos do conjunto de dados AI4I 2020: os registros 4383 a 4392, 5488 a 5497 e 9010 a 9019. Os registros não têm data, então não há período. A resposta certa vem só das colunas de resultado do conjunto de dados. O risco é alto quando houve falha no registro. É médio quando não houve falha nele, mas há uma nos cinco registros seguintes. É baixo nos outros casos. A resposta certa se distribui assim: 10 casos de risco alto, 14 de risco médio e 6 de risco baixo.

Os trechos foram escolhidos de propósito para incluir casos difíceis e casos fora do comum. Por isso, a nota vale só para estes 30 casos. A reserva do curso não foi usada.

## 4. Onde o agente erra

```text
Onde erra (o rótulo que o agente não deu):
  caso U4383: decidiu baixo, correto era medio
  caso U4385: decidiu baixo, correto era medio
  caso U4386: decidiu baixo, correto era alto
  caso U5488: decidiu baixo, correto era medio
  caso U5490: decidiu baixo, correto era medio
  caso U5492: decidiu medio, correto era baixo
  caso U5493: decidiu medio, correto era baixo
  caso U5494: decidiu medio, correto era baixo
  caso U5495: decidiu medio, correto era baixo
  caso U5496: decidiu medio, correto era baixo
  caso U5497: decidiu medio, correto era baixo
  caso U9010: decidiu baixo, correto era medio
  caso U9011: decidiu baixo, correto era medio
  caso U9012: decidiu baixo, correto era medio
  caso U9013: decidiu baixo, correto era medio
  caso U9014: decidiu baixo, correto era medio
  caso U9016: decidiu baixo, correto era alto
  caso U9019: decidiu medio, correto era alto
```

**O padrão.** Dos 18 erros, 15 estão no risco médio, que tenta avisar que uma falha vem nos registros seguintes, e esses registros podem ser de outra máquina. Em 9 casos, o agente disse "baixo", e uma falha veio em seguida. Em outros 6, ele disse "médio", e nenhuma falha veio. Os outros 3 erros são as falhas que o agente não encontrou: U4386, U9016 e U9019.

**A hipótese.** As 3 falhas perdidas têm desgaste alto (233, 210 e 217 minutos), e as regras do agente não têm um limite só para o desgaste. U4386 e U9019 são falhas por desgaste da ferramenta, cujo momento é sorteado entre 200 e 240 minutos, e U9016 não tem tipo marcado. Mas o desgaste alto separa mal: U4385, com 231 minutos, não falhou. Medi isso nos 30 casos: somar a regra "desgaste de 210 minutos ou mais" encontra as 10 falhas, mas com 5 alarmes falsos, e a F1 fica em 0,80. Testei essa regra depois de ver os casos, então ela não muda a linha de base. Os erros do risco médio têm outra causa provável: os dados não dizem de qual máquina veio cada leitura, então a memória mistura as falhas de todas as máquinas. Sem essa memória, o agente acertaria 13 casos, e não 12, com a mesma F1. A nota alta também tem um motivo: os limites do agente são as mesmas regras que geraram estes dados.

## 5. A tabela comparativa de busca (item 4 da N2)

| Busca | Custo | Ações | Nós expandidos | Nós gerados | Prof. máx. | Segundos |
|---|---:|---:|---:|---:|---:|---:|
| largura | 15.5 | 10 | 23835 | 24462 | 11 | 0.0427 |
| custo_uniforme | 15.5 | 10 | 22534 | 24152 | 11 | 0.0558 |
| profundidade_limitada(limite=32) | 18.5 | 11 | 12 | 11 | 11 | 0.0001 |
| aprofundamento_iterativo(limite=32) | 15.5 | 10 | 16466 | 86343 | 10 | 0.1471 |
| gulosa[admissivel] | 15.5 | 10 | 11 | 75 | 10 | 0.0003 |
| a_estrela[admissivel] | 15.5 | 10 | 5112 | 7166 | 10 | 0.0291 |
| gulosa[inadmissivel] | 18.5 | 11 | 12 | 77 | 11 | 0.0003 |
| a_estrela[inadmissivel] | 15.5 | 10 | 11 | 75 | 10 | 0.0003 |

O custo está em minutos. Os segundos mudam um pouco a cada execução. As quatro primeiras linhas vêm do `esqueleto.py` do Laboratório 4, e as quatro últimas, do Laboratório 5. O `esqueleto.py` de hoje é o da linha de base, então a tabela não sai mais dele. Para gerar a tabela de novo, use a função `comparar` de `comum/busca.py` com o problema de `meu_problema.py` e as duas heurísticas dele, a admissível e a inadmissível. Sem as heurísticas, ela só gera as quatro primeiras linhas.

**O A estrela com a heurística admissível manteve o custo ótimo e expandiu menos que o custo uniforme?** Sim. Uma heurística é uma estimativa do custo que ainda falta, e ela é admissível quando nunca estima mais do que o custo real. O A estrela com essa heurística chegou aos mesmos 15,5 minutos e expandiu 5.112 nós, contra 22.534 do custo uniforme. A economia foi de 17.422 nós, ou 77%. Essa conta inclui os repetidos. Contando só as situações diferentes, foram 1.023 contra 3.927, ou 74% a menos.

**Por quê?** A estimativa é exata neste problema, porque ela soma os minutos das verificações essenciais que faltam. Assim, o A estrela não perde tempo com as verificações opcionais. **O que isso diz do espaço de estados:** mesmo com uma estimativa exata, ele ainda examina 1.023 das 4.096 situações possíveis, porque toda ordem das dez essenciais custa o mesmo, e ele não tem como preferir uma delas. A tabela mostra 5.112 nós porque a conta inclui os repetidos.

**Ressalva de contagem.** A profundidade limitada é recursiva, ou seja, usa uma função que chama a si mesma, e não tem fronteira, a lista do que a busca ainda vai examinar. Nela, os nós expandidos contam as entradas nessa função, sem repetidos. Nas buscas com fronteira, a conta inclui os repetidos. Por isso, parte da vantagem aparente dela (12 nós, contra 23.835 da largura) é diferença de contagem, e não eficiência.

**Alguma busca achou um caminho mais barato que a largura?** Não. A largura, o custo uniforme e o aprofundamento iterativo chegaram ao mesmo custo: 15,5 minutos. Esse é o menor custo possível neste problema. Todo caminho precisa ter as dez verificações essenciais, que somam 15,5 minutos. A profundidade limitada achou um caminho mais caro: 18,5 minutos. Ela parou no primeiro caminho que encontrou, que tem uma verificação opcional a mais, a consulta ao histórico, de 3 minutos.

**Qual heurística domina a outra, e por quê?** Nenhuma das duas. Entre duas heurísticas admissíveis, domina a que estima mais alto em todos os estados. A inadmissível não atende a essa condição, porque estima acima do custo real em 1.342 dos 4.096 estados (33%). Além disso, ela fica acima da admissível em 1.342 estados e abaixo em 2.754. O A estrela expandiu 11 nós com a inadmissível e 5.112 com a admissível, mas essa vantagem não é dominância: ela chegou a 15,5 minutos neste caso, sem garantia. A comparação de dominância que se aplica aqui é com a heurística zero, que é o mesmo que o custo uniforme. A admissível nunca é menor que zero, então ela domina a heurística zero. Todos estes números vêm de um único caso, então não dá para generalizar a partir deles.

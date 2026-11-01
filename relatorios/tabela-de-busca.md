# Tabela de busca: Laboratórios 4 e 5

Esta tabela compara as buscas no problema de `meu_problema.py`: quais verificações fazer na avaliação inicial de uma ordem de serviço. As quatro primeiras linhas são a saída de `esqueleto.py` no Laboratório 4, e as quatro últimas, no Laboratório 5, sem alterações.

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

O custo está em minutos. Os segundos mudam um pouco a cada execução.

## Conclusão

**Alguma busca achou um caminho mais barato que a largura?**
Não. A largura, o custo uniforme e o aprofundamento iterativo chegaram ao mesmo custo: 15,5 minutos. Esse é o menor custo possível neste problema. Todo caminho precisa ter as dez verificações essenciais, que somam 15,5 minutos. 

A profundidade limitada achou um caminho mais caro: 18,5 minutos. Ela parou no primeiro caminho que encontrou. Esse caminho tem uma verificação opcional a mais, a consulta ao histórico, que custa 3 minutos.

O custo uniforme quase não economizou esforço aqui. Ele expandiu 22.534 nós, e a largura expandiu 23.835: cerca de 5% a menos.

O aprofundamento iterativo gerou 86.343 nós, cerca de 3,5 vezes o que a largura gerou, porque recomeça do início a cada novo limite. Ele também foi o mais lento.

## Ressalva de contagem

`nos_expandidos` conta cada nó retirado da fronteira, a lista do que a busca ainda vai examinar, inclusive os repetidos. `nos_gerados` conta cada nó criado. A largura e o custo uniforme têm fronteira. A profundidade limitada é recursiva, ou seja, usa uma função que chama a si mesma, e não tem fronteira. Nela, `nos_expandidos` conta as entradas nessa função, sem repetidos. Por isso, parte da vantagem aparente dela na tabela (12 nós, contra 23.835 da largura) é diferença de contagem, e não eficiência.

## Dominância das heurísticas

Uma heurística estima o custo que ainda falta. Ela é admissível quando nunca estima mais do que o custo real.

**Qual heurística domina a outra, e por quê?**
Nenhuma das duas. Entre duas heurísticas admissíveis, domina a que estima mais alto em todos os estados. A inadmissível não atende a essa condição, porque estima acima do custo real em 1.342 dos 4.096 estados (33%). Além disso, nenhuma estima mais alto em todos os estados: a inadmissível fica acima da admissível em 1.342 estados e abaixo em 2.754. Ela também não vale zero quando o objetivo já foi atingido, como toda heurística deveria: nesses estados, ela dá um número negativo.

As colunas de nós expandidos mostram por que isso importa. O A estrela expandiu 11 nós com a inadmissível e 5.112 com a admissível, mas essa vantagem não é dominância: ela chegou a 15,5 minutos neste caso, sem garantia. Na busca gulosa, a inadmissível expandiu 12 nós e chegou a 18,5 minutos, porque incluiu a consulta opcional ao histórico. Com a admissível, a gulosa expandiu 11 nós e chegou a 15,5 minutos, mas a busca gulosa não garante o menor custo, nem com uma heurística admissível.

A comparação de dominância que se aplica aqui é com a heurística zero. A heurística admissível soma os minutos das verificações essenciais que faltam, e nunca é menor que zero. Por isso, ela domina a heurística zero, que é o mesmo que o custo uniforme. A evidência está na tabela: o A estrela com ela expandiu 5.112 nós, contra 22.534 do custo uniforme (77% a menos), e manteve o custo ótimo de 15,5 minutos.

Neste problema, a estimativa é exata. Conferi os 4.096 estados possíveis: ela sempre dá o custo real que falta, porque cada essencial precisa ser feita e custa exatamente os seus minutos. O A estrela ainda expande muitos nós porque toda ordem das essenciais custa o mesmo, e ele não tem como preferir uma delas.

Todos estes números vêm de um único caso, então não dá para generalizar a partir deles. Com outras verificações ou outros minutos, os resultados podem ser diferentes.


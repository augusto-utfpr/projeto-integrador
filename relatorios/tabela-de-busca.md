# Tabela de busca: Laboratório 4

Esta tabela compara quatro buscas no problema de `meu_problema.py`: quais verificações fazer na avaliação inicial de uma ordem de
serviço. Ela é a saída de `esqueleto.py`, sem alterações.

| Busca | Custo | Ações | Nós expandidos | Nós gerados | Prof. máx. | Segundos |
|---|---:|---:|---:|---:|---:|---:|
| largura | 15.5 | 10 | 23835 | 24462 | 11 | 0.0427 |
| custo_uniforme | 15.5 | 10 | 22534 | 24152 | 11 | 0.0558 |
| profundidade_limitada(limite=32) | 18.5 | 11 | 12 | 11 | 11 | 0.0001 |
| aprofundamento_iterativo(limite=32) | 15.5 | 10 | 16466 | 86343 | 10 | 0.1471 |

O custo está em minutos. Os segundos mudam um pouco a cada execução.

## Conclusão

**Alguma busca achou um caminho mais barato que a largura?**
Não. A largura, o custo uniforme e o aprofundamento iterativo chegaram ao mesmo custo: 15,5 minutos. Esse é o menor custo possível neste problema. Todo caminho precisa ter as dez verificações essenciais, que somam 15,5 minutos. 

A profundidade limitada achou um caminho mais caro: 18,5 minutos. Ela parou no primeiro caminho que encontrou. Esse caminho tem uma verificação opcional a mais, a consulta ao histórico, que custa 3 minutos.

O custo uniforme quase não economizou esforço aqui. Ele expandiu 22.534 nós, e a largura expandiu 23.835: cerca de 5% a menos.

O aprofundamento iterativo gerou 86.343 nós, cerca de 3,5 vezes o que a largura gerou, porque recomeça do início a cada novo limite. Ele também foi o mais lento.

## Ressalva de contagem

`nos_expandidos` conta cada nó retirado da fronteira, a lista do que a busca ainda vai examinar, inclusive os repetidos. `nos_gerados` conta cada nó criado. A largura e o custo uniforme têm fronteira. A profundidade limitada é recursiva, ou seja, usa uma função que chama a si mesma, e não tem fronteira. Nela, `nos_expandidos` conta as entradas nessa função, sem repetidos. Por isso, parte da vantagem aparente dela na tabela (12 nós, contra 23.835 da largura) é diferença de contagem, e não eficiência.


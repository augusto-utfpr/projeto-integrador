# Análise

<!--
Item 5 da N2 — a única escrita genuinamente nova, e o tema é fixo:
quais propriedades do ambiente tornam o problema difícil, e que tipo de
agente o problema realmente exige. Um parágrafo por pergunta abaixo; a
meta é UMA página. O que separa o adequado do excelente é a EVIDÊNCIA:
citar o número que apareceu, o caso que errou, a linha da tabela — algo
que só quem rodou saberia.
-->

## O que torna o problema difícil

**O agente não vê tudo (o ambiente é parcialmente observável).** O agente de regras perdeu 3 das 10 falhas: U4386, U9016 e U9019. As três têm desgaste alto. Mas U4385 também tem, com 231 minutos, e não falhou. Testei a regra "desgaste de 210 ou mais": ela encontra as 10 falhas, mas dá 5 alarmes falsos. A leitura não separa esses casos. Parte disso vem do que os sensores não medem, como o desgaste de outras peças, e parte é sorte.

**Parte do que acontece é sorte (o ambiente é estocástico).** Por isso, é difícil avisar antes da falha. O risco médio tenta fazer isso e causa 15 dos 18 erros. De U5492 a U5497, o agente disse "médio", e nenhuma falha veio.

**A busca não é a parte difícil.** Toda ordem das dez verificações essenciais custa os mesmos 15,5 minutos. O A estrela, um método de busca, examinou 1.023 situações diferentes. A tabela mostra 5.112 nós porque conta também as repetidas. A estimativa de tempo dele estava certa. Ele examinou tantas situações porque toda ordem custa o mesmo, e nenhuma é melhor que as outras. Uma lista fixa chega ao mesmo resultado.

## Que tipo de agente o problema realmente exige

O agente precisa de **memória**, porque a leitura de agora não basta. A memória atual ainda não ajuda: sem ela, ele acertaria 13 casos, e não 12. A causa provável é que os dados não dizem de qual máquina veio cada leitura. A hipótese é que falta uma memória por máquina. Sem saber qual é a máquina, não dá para testar essa hipótese nem medir quanto histórico é preciso.

O agente também precisa pesar os erros, e por isso é **baseado em utilidade**. Achar mais falhas traz mais alarmes falsos, e uma falha perdida pesa mais que uma parada à toa. Objetivos e busca não são necessários para decidir o risco. Na triagem, a lista fixa basta.

Essa escolha **obriga** o projeto a identificar a máquina, para testar a hipótese da memória, a declarar os pesos dos erros, a ter um prazo de resposta e a deixar a decisão final com o técnico. Ela **dispensa** uma fase de exploração, porque as regras estão documentadas, e dispensa avaliar uma sequência de decisões, porque cada ordem é resolvida sozinha.

## O que isto muda no projeto

Para superar o agente de regras, o agente com modelo de linguagem provavelmente precisa do histórico de cada máquina, se a hipótese da memória se confirmar. Ele também precisa ler a descrição do serviço e o texto das normas. Já para reconhecer uma falha visível na leitura, o modelo não é necessário: o agente de regras acertou os 7 alertas que deu. Mas a nota dele, F1 de 0,8235 (de 0 a 1, combina alertas certos e falhas encontradas), vem de 30 casos e de dados criados com as mesmas regras, e não se repetiria em uma fábrica.

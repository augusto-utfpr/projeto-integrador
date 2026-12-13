# Protocolo de avaliação do projeto

<!--
Documento normativo do projeto, preenchido a partir de
`protocolo-avaliacao-modelo.md` (pacote D3-07). As perguntas guias e os
títulos das oito seções permanecem no documento para facilitar a auditoria.
-->

**Projeto:** AMS (Assistente de Manutenção Segura) · **Autor:** Augusto

Este documento declara, ANTES de qualquer resultado, como este projeto
será julgado. Ele é normativo: a entrega final da D3, o Contrato de
Entrada da D4 e as decisões de melhoria das disciplinas seguintes
passam por aqui.

## 1. Métrica primária

<!-- Definição operacional exata. As três perguntas: COMO se calcula
(a fórmula ou o procedimento, sem ambiguidade), SOBRE QUAL conjunto,
e O QUE conta como sucesso. "Dar boas respostas" não é métrica. -->

**Nota F1 para falhas** (número de `0` a `1` que junta alertas certos e falhas encontradas, da seção 4 do `agent-spec.md`): `F1 = 2 × P × C ÷ (P + C)`, onde `P` (precisão) = riscos `alto` com falha (`falhou_depois = 1`) ÷ total de riscos `alto`, e `C` (cobertura) = riscos `alto` com falha ÷ total de falhas. Medida nos `60` casos de `data/casos/casos-avaliacao.csv` (o agente só vê `falhou_depois` depois de decidir). Sucesso: `F1` de **`0,75` ou mais**, dentro da troca aceita de alarmes falsos (seção 2). Hoje: **`0,8571`** na `linha_de_base` (`12` de `16` falhas, `0` alarmes falsos) e **`0,7805`** na `alerta_desgaste` (`16` de `16` falhas, `9` alarmes falsos). Para o teste pareado caso a caso (`acertos.csv`), acompanhamos junto o acerto exato do nível de risco (seção 2).

## 2. Métricas secundárias

<!-- CUSTO por caso (o que entra na conta: tokens? chamadas de
ferramenta? horas de máquina? — declare a unidade e como se mede),
LATÊNCIA por percentis (p50 e p95 — como medida, sobre quantas
invocações), e UMA métrica de qualidade específica do seu domínio.
A D4 usa exatamente estas definições dela: definição vaga aqui produz
comparação inútil lá. -->

- **Custo por caso:** unidade **US$ (dólares) por ordem avaliada**, mais a contagem de tokens (pedaços de texto enviados e recebidos). O custo atual informado (`US$ 0,00` nas regras locais e na camada gratuita) cobre apenas gastos diretos medidos com chamadas de modelo e ferramentas; **horas de máquina ficam excluídas agora**. Quando o modelo de linguagem pago entrar (`src/ams/llm.py`), a conta direta por ordem é `(tokens_entrada ÷ 1.000.000) × US$ 0,10 + (tokens_saida ÷ 1.000.000) × US$ 0,40` (tabela de referência do código), somada às chamadas de ferramenta (hoje `0`). Na disciplina 4, se houver servidor local pago, o custo de máquina entra como `(custo_por_hora_da_instancia_em_US$ × horas_ativas_por_dia) ÷ 1.000 ordens/dia`. Nas `24` respostas gravadas em `data/fixtures/`, a média foi `176,2` tokens de entrada e `106,6` de saída (`US$ 0,000060` por ordem; limite aceito: `US$ 0,001`). Premissa do orçamento: `1.000` ordens por dia (`30.000` por mês).
- **Latência (tempo de resposta):** `p50` (metade das respostas fica abaixo) e `p95` (`95%` fica abaixo), medidos da entrada da ordem à resposta pronta, uma chamada por vez (sem concorrência; em lote com `avaliar_lote`, o limite de `5` chamadas ao mesmo tempo é declarado à parte). Na execução salva em `notebooks/03-estatistica.ipynb` (`3.000` invocações em `ao1.py`): **`p50 = 1,5` microssegundos** e **`p95 = 2,1` microssegundos** (máximo `37,8`). Limite aceito: até **`30` segundos** no `p95` quando o modelo rodar. A média não é usada porque poucos picos lentos escondem a demora real.
- **Qualidade do domínio:** **acerto do nível de risco** (`acertos ÷ casos` em `acertos.csv`, meta acima de `40,0%` de "sempre médio"; hoje `17/60 = 28,33%` na `linha_de_base` e `41/60 = 68,33%` na `alerta_desgaste`), acompanhado de **falhas perdidas** (`4` de `16` na `linha_de_base`: `U4386`, `U8200`, `U9016`, `U9019`; `0` de `16` na `alerta_desgaste`) e **alarmes falsos** (`0` na `linha_de_base`; `9` na `alerta_desgaste`). Troca aceita (`agent-spec.md`, seção 5): até `2` alarmes falsos por falha a mais (hoje está em `9 ÷ 4 = 2,25`). A exigência de bloqueio e etiquetagem entra na disciplina 7, quando houver descrições de serviço rotuladas.

## 3. Unidade experimental e não determinismo — SEÇÃO OBRIGATÓRIA

<!-- Este protocolo adota a escolha declarada da disciplina. As três
declarações abaixo FICAM no documento — o que você preenche é a
resposta de cada pergunta, depois de cada declaração. -->

- **A unidade experimental é o caso de teste.** Repetições da mesma
  entrada são combinadas numa métrica por caso antes de qualquer teste.
- **Como as repetições são combinadas** — média ou maioria — e quantas
  execuções por caso, com temperatura e semente declaradas.
- **Pseudorreplicação é falha fatal**: declarar 60 casos × 5 execuções
  como 300 observações infla os graus de liberdade e valida melhorias
  que são ruído.

Perguntas a responder: o que é um caso no SEU projeto, e por que os
casos são independentes entre si (ou onde deixam de ser — casos sobre o
mesmo documento não são independentes)? Quantas execuções por caso, com
qual temperatura e qual semente? Por média ou por maioria, e por quê?

Um caso é um registro de sensores do conjunto AI4I 2020 usado como substituto (*proxy*) de uma ordem de serviço do AMS, com risco correto (`acao_correta`) e desfecho (`falhou_depois`). Os casos **não são totalmente independentes**, e isso fica declarado: são seis trechos seguidos de `10` linhas, o rótulo `medio` olha `5` linhas à frente e a memória `EstadoDaFrota` da `linha_de_base` olha `10` linhas atrás pelo `udi` (número sequencial do registro). Por isso, a avaliação roda sempre na ordem do `udi`, nunca embaralhada. Hoje as duas variantes são determinísticas, então **`1` execução por caso** basta (as `50` rodadas de `ao1.py` servem só para medir tempo). Quando o modelo de linguagem entrar (`src/ams/llm.py`), faremos **`3` execuções por caso**, com **temperatura `0`** e **semente fixa declarada** (`20260901` nas reamostragens), combinadas por **maioria**, porque o risco tem três categorias (`baixo`, `medio`, `alto`), onde média não se aplica (empate de três categorias diferentes conta como erro). Em todo teste, o `n` é sempre o número de casos (`60`), nunca `casos × execuções`.

## 4. Conjunto de avaliação

<!-- Quantos casos hoje, como foram construídos (de onde vieram as
entradas, quem rotulou, o que conta como rótulo correto), como será
ampliado na D7. QUAL arquivo é o conjunto de espera — o que só se olha
no fim — e como você evita vazamento (nenhum ajuste de variante
olhando o conjunto de teste). -->

`60` registros do conjunto AI4I 2020 em `data/casos/casos-avaliacao.csv`, cada registro usado como substituto (*proxy*) de uma ordem de serviço (os `30` antigos de `data/casos/casos-baseline.csv` ficaram intactos para os testes da disciplina 2; a reserva inventada do curso não foi usada). Vêm de seis trechos seguidos de `10` linhas do `data/raw/ai4i2020.csv` (descrito em `data/FONTE.md`): os `30` da disciplina 2 (`4383–4392`, `5488–5497`, `9010–9019`) e `30` novos (`1121–1130`, `4255–4264`, `8195–8204`). Rótulo pela regra fixa da disciplina 2: `alto` quando falhou (`16`), `medio` quando há falha nas `5` linhas seguintes (`24`) e `baixo` no resto (`20`). Não há faltantes e o único extremo (`U4263`, sem falha) foi mantido (`relatorio-60.md`). Os acertos das variantes estão em `acertos.csv`. Na disciplina 7 o conjunto cresce para `100+` casos com descrições de serviço e rótulos de normas e bloqueio.

**Conjunto de espera:** ainda não existe, e isso fica declarado. Ele nasce na disciplina 7 (`data/casos/casos-espera.csv`, pelo menos `60` casos novos fora dos trechos atuais, abertos uma única vez no fim). Até lá, nenhuma variante nova é ajustada olhando `casos-avaliacao.csv`; a regra `desgaste >= 210` da `alerta_desgaste` nasceu dos `30` casos da disciplina 2 e fica registrada como contaminação parcial (seção 8).

## 5. Procedimento de comparação

<!-- Qual teste estatístico você usa para comparar duas versões. Pareado
(as duas versões sobre os MESMOS casos — o padrão da disciplina) ou não.
Nível de significância. Como reporta o tamanho de efeito (a diferença em
pontos percentuais) e o intervalo de confiança (por reamostragem, com a
semente). Lembre: com menos de 25 pares discordantes, o teste pareado é
o binomial exato. -->

Comparação pareada: as duas versões nos mesmos `60` casos, na mesma ordem do `udi`, olhando a diferença caso a caso (`B − A`). Para `acertos.csv` (`0` e `1`), usamos o teste pareado de McNemar em `comum/comparar.py`: **binomial exato** com menos de `25` pares discordantes e **qui-quadrado aproximado** a partir de `25` (o kit escolhe e informa qual usou). Significância bilateral de `5%`. Reportamos o tamanho de efeito em pontos percentuais e o **intervalo de `95%` da diferença** por reamostragem (`comum/reamostragem.py`, `10.000` sorteios, semente `20260901`), e nunca comparando dois intervalos separados. Para a nota F1, usamos reamostragem pareada dos `60` casos com a mesma semente (`20260901`). Como essas funções assumem casos independentes e o conjunto atual tem seis blocos seguidos de `10` linhas, o intervalo e o `p`-valor de hoje são tratados como **evidência exploratória** (podem estar otimistas). Custo, latência, falhas perdidas e alarmes falsos vão ao lado como travas de decisão.

## 6. Tamanho de amostra necessário

<!-- Qual é a melhoria MÍNIMA de interesse do projeto (em pontos
percentuais), e quantos casos ela exige com poder de 80% e significância
de 5% — com o kit da disciplina (`comum/amostra.py`, função
`casos_para_diferenca`), nos dois desenhos. A implicação: o que esta
conta diz sobre as afirmações que o tamanho atual do seu conjunto
sustenta. -->

Melhoria mínima de interesse: **`+5` pontos percentuais**, com poder de `80%`, significância de `5%` e correlação pareada de `0,70` (`comum/amostra.py`, `casos_para_diferenca` e `poder_para`). Como o kit dimensiona proporções binárias por caso (`0` ou `1`), aplicamos a conta ao acerto do nível de risco (`acertos.csv`, `taxa_base = 17/60 = 0,2833`): **`407` casos pareados** (ou `2.676` avaliações não pareadas; poder atual com `60` casos = `18,5%`). Para `+10` pontos seriam `110` pareados (`53,7%` de poder com `60`), e para o salto observado de `+40` pontos bastam `18`. Para a **nota F1**, que não é uma proporção binária simples por caso, o kit não dá poder válido; dimensionar a F1 exigiria simulação própria da métrica. Implicação: com `60` casos, só melhorias grandes aparecem com clareza; ganhos de `5` pontos ficam em "não sei ainda" até ampliar o conjunto na disciplina 7.

## 7. Critério de decisão

<!-- A FRASE que define quando uma versão nova substitui a anterior. No
formato da frase de conclusão: (1) a diferença observada, com a unidade;
(2) o intervalo, com o nível de confiança; (3) sobre quantos casos, e
como foram obtidos; (4) o que isso permite ou não permite decidir. O
desfecho "o intervalo inclui o zero" tem ação própria no seu critério:
não trocar — e decidir se vale ampliar o conjunto. -->

A versão nova substitui a atual quando o **intervalo de `95%` da diferença pareada da métrica primária (nota F1 para falhas)** é todo positivo (não inclui o zero), mantendo a F1 em `0,75` ou mais sem aumentar falhas perdidas, respeitando até `2` alarmes falsos por falha extra, custo de até `US$ 0,001` por ordem (ou no máximo `10%` acima da versão atual) e `p95` abaixo de `30` segundos. Se o intervalo da nota F1 incluir o zero, não troco de versão (não prova igualdade; apenas não distingue do acaso) e avalio ampliar o conjunto; se for todo negativo, descarto a variante.

**Frase de conclusão:** *"Na métrica primária (nota F1 para falhas), a versão `alerta_desgaste` teve diferença de `-7,67` pontos percentuais (`0,7805` contra `0,8571`), com intervalo de `95%` de `[-29,04; +13,03]` pontos (semente `20260901`), que inclui o zero. No acerto do nível de risco (`acertos.csv`), ela acertou `24` registros a mais que a `linha_de_base` (`+40,00` pontos percentuais), com intervalo exploratório de `95%` de `[+23,33; +55,04]` pontos, sobre `60` registros pareados do conjunto AI4I 2020 (usados como substitutos de ordens de serviço, em seis blocos seguidos; `34` pares discordantes, qui-quadrado aproximado, `p < 0,0001`). Como o intervalo da nota F1 inclui o zero, a leitura de `acertos.csv` é exploratória pela dependência entre blocos e houve `9` alarmes falsos (`2,25` por falha extra, acima do limite de `2,0`), não troco de versão agora e deixo a confirmação para registros independentes no conjunto de espera da disciplina 7."*

## 8. Riscos de medição conhecidos

<!-- O que pode fazer o SEU número mentir. Os que a disciplina ensinou:
variantes tímidas (diferença real menor que o ruído), vazamento de
conjunto de teste (ajustar olhando o teste invalida a medição),
comparações múltiplas (testar 20 variantes e escolher a melhor fabrica
um vencedor por acaso), pseudorreplicação, latência reportada por média.
Quais valem para o seu projeto, e o que você faz a respeito de cada um. -->

- **Vazamento parcial da variante B:** a regra `desgaste >= 210` veio dos `30` casos da disciplina 2. Conferi os `30` casos novos em separado (`20/30` contra `5/30`, binomial exato `p = 0,0001`; F1 `0,7500` contra `0,9091`) e a escolha final será confirmada uma única vez no conjunto de espera da disciplina 7.
- **Viés de seleção e muitas falhas na amostra:** os `60` casos têm `26,7%` de falhas (contra `3,4%` nos `10.000` registros), o que infla a F1 e gera correlações enganosas (`rotacao` × falha de `-0,42` aqui contra `-0,04` na base inteira, em `correlacao-e-causalidade.md`). Comparo sempre as versões nos mesmos casos e não transformo correlação isolada em regra.
- **Dependência entre linhas vizinhas:** os `60` casos são seis blocos de `10` linhas, sem identificador fixo de máquina (`Product ID` muda em cada linha), e a memória olha linhas anteriores. Como o kit reamostra linhas soltas e trata pares como independentes, o intervalo e o `p`-valor podem ficar otimistas; por isso tratamos os números atuais como exploratórios, rodamos sempre na ordem do `udi` e sortearemos casos sem blocos vizinhos (ou faremos inferência por blocos) na disciplina 7.
- **Dados gerados pelas mesmas regras da linha de base:** o AI4I 2020 usa limites físicos publicados que estão na `linha_de_base`, então os números valem como método, não como garantia em fábrica real.
- **Variantes tímidas e amostra pequena para F1:** com `60` casos (`16` falhas), o poder para `+5` pontos em `acertos.csv` é de apenas `18,5%` e o intervalo da F1 é bem largo (e o dimensionamento real da F1 exige simulação). Só comparo mudanças reais de comportamento e trato "não sei ainda" como desfecho válido.
- **Comparações múltiplas:** hoje são só `2` variantes; se crescer na disciplina 9, aplico correção (como Bonferroni) antes de testar e confirmo no conjunto de espera.
- **Pseudorreplicação:** o `n` de qualquer teste é sempre o número de casos (`60`), nunca `casos × execuções`.
- **Latência pela média:** não usada; a média esconderia o máximo de `37,8` microssegundos (`25×` o `p50`).
- **Pesos iguais de erro em `acertos.csv`:** perder falha e dar alarme falso valem o mesmo `0` lá; por isso a decisão sempre junta `acertos.csv` com nota F1, falhas perdidas e limite de alarmes falsos.

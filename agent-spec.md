# agent-spec.md — modelo do meu agente

<!--
Este arquivo é para preencher, não para ler e devolver. As perguntas de cada
seção estão em comentário como este: elas não aparecem na pré-visualização,
aparecem no editor. Responda ABAIXO de cada seção, apagando nada delas.

As seções que ainda não foram vistas em aula ficam de pé, com a linha
"quando se preenche" dizendo o encontro em que isso acontece. O documento
cresce a cada laboratório — o de hoje é o primeiro.

Preencha com exemplos concretos do SEU domínio. Uma linha que funcionaria
para qualquer empresa é uma linha genérica — o exemplo do seu segmento
(agente-spec-exemplo.pdf, no mesmo pacote) mostra o contraste.
-->

**Domínio:** AMS · Assistente de Manutenção Segura
**Autor(a):** Augusto (augusto-utfpr) · **Última revisão:** 01/11/2026

---

## 1. PEAS

<!-- Perguntas que guiam o preenchimento:
  - Performance: o que conta como sucesso, em uma fórmula? Sobre o quê se
    conta, sobre qual conjunto, quanto é sucesso? Qual termo impede a
    trapaça mais óbvia (fechar rápido sem resolver)?
  - Environment: onde o agente opera? O que existe lá — sistemas, pessoas,
    documentos, ruído? Cite elementos concretos.
  - Actuators: o que o agente pode FAZER? Inclua comunicar e escalar:
    informar a decisão é uma ação, e passar adiante também é.
  - Sensors: o que o agente consegue PERCEBER? Só o que ele enxerga existe
    para ele.
  Um PEAS que menciona tecnologia de solução (banco vetorial, nome de modelo)
  está descrevendo a solução — o PEAS descreve o problema.
-->
**Quando se preenche:** no Laboratório 01, hoje. Refinado na Atividade Orientada.

**Performance:**

Nota F1 para falhas, de 0 a 1: `F1 = 2 × P × C ÷ (P + C)`, em que:

- `P` (precisão) = registros com risco alto em que houve falha ÷ todos os registros com risco alto.
- `C` (cobertura) = registros com risco alto em que houve falha ÷ todos os registros com falha.

As três perguntas e os limites da medida:

- **O que se conta:** os registros, comparando o risco alto dado pelo agente com a coluna
  `Machine failure`, que diz se houve falha.
- **Em quais casos:** os 10.000 registros do conjunto de dados AI4I 2020, com 339 falhas. Os
  registros não têm data, então não há recorte de período.
- **Sucesso:** F1 de 0,75 ou mais. **Hoje:** 0,066, a nota da regra "sempre alertar", usada como
  referência. O sistema atual ainda não foi medido.
- **Contra a trapaça:** a nota F1 pune os dois atalhos. "Nunca alertar" acerta 96,61% dos registros,
  mas tira zero. "Sempre alertar" encontra todas as falhas, mas só 3,4% dos alertas estão certos, e a
  fábrica pararia à toa.
- **Exigência de segurança, ainda sem medida:** nenhum serviço que exige bloqueio e etiquetagem
  (desligar, travar e sinalizar a máquina) pode sair sem essa recomendação. Os dados atuais não têm
  essa informação. Por isso, não há valor de hoje, e não se pode dizer que a exigência foi cumprida.

**Environment:**

Uma fábrica com máquinas que cortam peças de três tipos: L, M e H. O sistema de ordens de serviço,
que descreve cada trabalho. As leituras de temperatura, rotação, torque (força de giro) e desgaste da
ferramenta, que podem vir erradas ou trocadas. As Normas Regulamentadoras (NR) de segurança do
trabalho: NR-10 (eletricidade), NR-12 (máquinas) e NR-35 (trabalho em altura). O técnico de
manutenção, que tem pouco tempo entre uma ordem e outra e toma a decisão final. O supervisor de
segurança, que confere as recomendações depois.

**Actuators:**

- Informar ao técnico o nível de risco (baixo, médio ou alto), com uma explicação curta.
- Indicar as normas que valem para o serviço.
- Recomendar ou não o bloqueio e etiquetagem antes de começar.
- Pedir uma inspeção quando a leitura não fizer sentido.
- Passar a ordem ao supervisor de segurança quando não conseguir decidir com confiança.
- Registrar cada resposta para ser conferida depois.

**Sensors:**

- A ordem de serviço: número, máquina e descrição do trabalho em texto livre.
- A leitura atual: temperatura do ar e do processo, rotação, torque e desgaste.
- O tipo de produto que está sendo cortado.
- O texto das normas NR-10, NR-12 e NR-35.

O agente não vê o desgaste de outras peças, o histórico de cada máquina, os limites do fabricante, as
condições da equipe nem o ambiente ao redor. O que não chega por esses canais não existe para ele.

---

## 2. O ambiente em sete dimensões

<!--
Perguntas que guiam o preenchimento (uma por dimensão):
  - Observabilidade: existe algo que muda a decisão e o agente não mede?
  - Número de agentes: existe alguém cujas ações mudam o seu resultado?
    Um humano que reage ao agente conta.
  - Determinismo: a mesma ação no mesmo estado dá sempre o mesmo efeito?
  - Episódico ou sequencial: a decisão de agora afeta as decisões seguintes?
  - Estático ou dinâmico: o ambiente muda enquanto o agente delibera?
  - Discreto ou contínuo: estados e ações são contáveis?
  - Conhecido ou desconhecido: o agente sabe de antemão as regras? (Trata do
    que ele SABE, não do que ele VÊ.)
  Cada classificação vem com uma frase de justificativa — a etiqueta sozinha
  não vale nada.
-->
**Quando se preenche:** no Laboratório 02, no sábado (encontro 2).

**Observabilidade:**
Parcialmente observável, pois o agente não mede fatores invisíveis aos sensores, como o desgaste interno de outras peças ou o nível de fadiga do técnico.

Consequência: O projeto precisa de *Estado interno; memória e contexto*

**Número de agentes:**
Multiagente, pois a decisão final e a ação são executadas pelo técnico de manutenção, cuja reação aos alertas altera diretamente o resultado (custo e segurança).

Consequência: O projeto precisa de *Protocolo de comunicação e previsão do outro*

**Determinismo:**
Estocástico, pois a chamada ao modelo de linguagem pode dar respostas diferentes ou falhar, e a mesma recomendação pode levar a reações e resultados diferentes.

Consequência: O projeto precisa de *Valor esperado, nova tentativa, tempo máximo*

**Episódico ou sequencial:**
Episódico, pois errar a avaliação de uma ordem não muda a resposta certa da ordem seguinte.

Consequência: O projeto não precisa de *Planejamento e avaliação de trajetória inteira*; casos independentes bastam.

**Estático ou dinâmico:**
Dinâmico, pois a máquina continua operando no chão de fábrica e os valores de rotação e torque mudam enquanto a decisão é tomada.

Consequência: O projeto precisa de *Prazo de resposta e resposta parcial aceitável*

**Discreto ou contínuo:** 
Contínuo, pois o estado do ambiente é definido por variáveis físicas com valores reais infinitos (como temperatura e rotações por minuto), embora a saída do agente (risco alto/médio/baixo) seja discreta.

Consequência: O projeto precisa de *Discretização declarada, com granularidade justificada*. Usamos três níveis de risco porque o técnico precisa de uma resposta curta; o custo é que riscos diferentes ficam no mesmo nível.

**Conhecido ou desconhecido:** 
Conhecido, pois as Normas Regulamentadoras são públicas e as regras de falha estão documentadas.

Consequência: O projeto não precisa de *Fase de exploração e registro do que se aprendeu*.

---

## 3. Tipo de agente pretendido

<!--
Perguntas que guiam o preenchimento:
  - O tipo mais simples que resolve: reativo simples, baseado em modelo,
    baseado em objetivos, baseado em utilidade, ou um deles com aprendizagem?
  - A caracterização do ambiente (seção 2) é que decide — parcialmente
    observável elimina o reativo simples.
  - Justifique com a dimensão do ambiente que obriga a escolha.
-->
**Quando se preenche:** no sábado (encontro 2, manhã).

[o tipo mais simples que resolve, justificado pela dimensão
do ambiente que o obriga]

---

## 4. Medida de desempenho

<!--
Perguntas que guiam o preenchimento:
  - A fórmula do campo Performance, agora em definição operacional: como se
    calcula, passo a passo, sem ambiguidade?
  - Métrica primária e duas secundárias. As secundárias pegam o que a
    primária deixa passar (custo, latência, reabertura).
  - O conjunto de casos: de onde vêm, quantos são, de que período.
  - O limiar de sucesso e o valor de hoje.
-->
**Quando se preenche:** a fórmula começa no Laboratório 01; a definição
operacional completa — primária, secundárias, conjunto e limiar — é item da
Atividade Orientada.

[métrica primária e duas secundárias, cada uma com: como se
calcula, sobre qual conjunto, qual o limiar de sucesso e o
valor de hoje]

---

## 5. Restrições

<!--
Perguntas que guiam o preenchimento:
  - Latência aceitável: a partir de quantos segundos a resposta perde valor?
  - Custo aceitável: quanto pode custar cada resolução?
  - O que o agente jamais pode fazer: a ação irreversível que ele não executa
    sozinho. Esta linha vira política em D12.
  - A troca que você aceita: quanto de qualidade por quanto de custo?
    Um exemplo numérico vale mais que a fórmula.
-->
**Quando se preenche:** na Atividade Orientada.

[latência aceitável, custo aceitável, o que o agente jamais
pode fazer sozinho, e a troca qualidade × custo que você
aceita — com um exemplo numérico]

---

## 6. Catálogo de ações

<!--
Perguntas que guiam o preenchimento:
  - Para cada ação: nome, entrada, saída, é reversível?, qual o risco se
    errar? As quatro colunas são obrigatórias — "baixo" não é descrição de
    risco.
  - Ações de leitura E de escrita: as que alteram o mundo são as que exigem
    cuidado, e são justamente as que mais ficam de fora.
  - Este catálogo é, literalmente, a lista de ferramentas que você vai
    implementar em D10.
-->
**Quando se preenche:** na Atividade Orientada — o pacote `D2-07` traz o
modelo da tabela e dois exemplos preenchidos.

| Ação | Entrada | Saída | É reversível? | Risco se errar |
|---|---|---|---|---|
| Ler a ordem de serviço e a leitura dos sensores | Número da ordem | Máquina, descrição do trabalho, tipo de produto, temperaturas, rotação, torque e desgaste | Sim — só lê | Leitura errada ou trocada faz o agente avaliar a máquina com dados falsos; como a máquina continua operando, a leitura também pode já estar velha |
| Consultar o texto das normas | Descrição do trabalho | Trechos da NR-10, NR-12 e NR-35 sobre esse trabalho | Sim — só lê | Trecho errado ou faltando leva o agente a indicar a norma errada; o custo é o tempo de refazer a consulta |
| Informar o nível de risco ao técnico | Leitura + descrição do trabalho | Risco baixo, médio ou alto, com uma explicação curta | Parcialmente — o parecer pode ser corrigido, mas o técnico pode já ter agido | **Comunicação:** dizer "baixo" para uma máquina prestes a falhar deixa o serviço seguir sem cuidado; alertar demais faz a fábrica parar à toa e o técnico ignorar os avisos |
| Indicar as normas que valem para o serviço | Descrição do trabalho + trechos consultados | Lista das normas, com o motivo de cada uma | Parcialmente — a lista pode ser corrigida, mas o técnico pode já ter preparado o serviço | **Comunicação:** deixar de indicar a NR-10 em um serviço elétrico faz o técnico trabalhar sem uma exigência de segurança; indicar norma que não vale gasta tempo de preparo |
| **Recomendar ou não o bloqueio e etiquetagem** | Risco já informado + normas já indicadas + descrição do trabalho | Recomendação de bloquear ou não, com o motivo, para o técnico decidir | **Não** — o texto pode ser refeito, mas o acidente de quem começou sem bloquear não se desfaz | **Comunicação, risco alto:** dizer que o bloqueio não é preciso pode expor o técnico a um choque ou a uma partida inesperada da máquina |
| Pedir uma inspeção | Leitura que não faz sentido + motivo | Pedido de inspeção aberto | Parcialmente — o pedido pode ser cancelado, mas o tempo de quem já foi inspecionar não volta | Pedir demais tira o técnico de outras ordens; pedir de menos deixa um sensor com defeito gerar pareceres errados |
| Passar a ordem ao supervisor de segurança | Ordem + o que já foi avaliado + motivo da dúvida | Ordem com o supervisor | Sim — o supervisor pode devolver a ordem | **Comunicação:** passar sem contexto duplica o trabalho; passar demais cansa o supervisor; não passar deixa um caso incerto sem revisão |
| Registrar cada resposta | Ordem + resposta dada ao técnico | Linha de registro | Parcialmente — dá para acrescentar uma correção, mas o supervisor pode já ter conferido o registro errado | **Escrita:** registro errado ou faltando impede o supervisor de saber o que foi recomendado e por quê |

**Quem executa cada ação:**

- **O agente sozinho:** ler a ordem, consultar as normas, pedir uma inspeção, passar ao supervisor e registrar.
- **Com confirmação humana:** informar o risco, indicar as normas e recomendar o bloqueio. O agente entrega a resposta, e nada acontece na máquina até o técnico ler e decidir.
- **Só humano:** aplicar ou retirar o bloqueio, fazer o serviço e colocar a máquina de volta em operação.

**O que o agente JAMAIS executa sozinho:** dispensar o bloqueio e etiquetagem de um serviço, aplicar ou retirar um bloqueio e colocar a máquina de volta em operação. Se uma dessas ações estiver errada, uma pessoa pode se ferir, e esse efeito não se desfaz.

---

## 7. Formulação por busca

<!--
Perguntas que guiam o preenchimento:
  - Qual fatia do problema é um espaço de estados? (Nem toda fatia é — e
    reconhecer a que não é vale tanto quanto formular a que é.)
  - Os cinco componentes: estado inicial, ações, modelo de transição, teste
    de objetivo, custo de caminho. Comece pelo teste de objetivo.
  - O estado descreve a SITUAÇÃO, não a história de como se chegou nela.
-->
**Quando se preenche:** no Laboratório 03, sábado à tarde (encontro 2).

**A fatia do problema que é busca:** decidir quais verificações executar para completar a
triagem (a avaliação inicial) de uma ordem de serviço de manutenção. É o subproblema 1 do catálogo
da disciplina, com os dados deste domínio. Os cinco componentes:

| Componente | Neste domínio |
|---|---|
| Estado inicial | Nenhuma verificação feita |
| Ações | Executar uma verificação ainda não feita: há dez essenciais e duas opcionais |
| Transição | Soma a verificação às feitas; se positiva, soma também às positivas |
| Teste de objetivo | As dez verificações essenciais estão feitas; as opcionais não são necessárias |
| Custo | Os minutos de cada verificação; os valores abaixo são inventados para este exemplo |

| Verificação | Essencial? | Custo |
|---|---:|---:|
| Estimar risco elevado de falha pela leitura dos sensores | Sim | 2,0 min |
| Verificar aplicabilidade da NR-10 | Sim | 1,0 min |
| Verificar aplicabilidade da NR-12 | Sim | 1,0 min |
| Verificar aplicabilidade da NR-35 | Sim | 1,0 min |
| Avaliar necessidade de bloqueio e etiquetagem | Sim | 2,0 min |
| Consultar histórico de ordens de serviço semelhantes | Não | 3,0 min |
| Inspecionar proteções e intertravamentos (travas que impedem a máquina de ligar em condição insegura) | Sim | 2,0 min |
| Testar o botão de parada de emergência | Sim | 1,0 min |
| Comparar torque, rotação e desgaste com as regras de falha documentadas | Sim | 2,5 min |
| Confirmar pontos de isolamento de energia | Sim | 1,5 min |
| Inspecionar ferramenta e lubrificação | Sim | 1,5 min |
| Confirmar disponibilidade de peças | Não | 2,0 min |

**O estado** é o par `(feitas, positivas)`: as verificações concluídas e as que deram resultado positivo. Ele descreve a situação, nunca a ordem das ações: sequências diferentes com as mesmas verificações resultam no mesmo estado.

**O que não é busca:** como calcular o nível de risco (uma previsão a partir dos sensores) e quais normas valem (uma regra). A ordem também não muda o custo neste exemplo: toda ordem das dez essenciais custa 15,5 minutos, então a busca só decide não gastar tempo com as opcionais.

# Anotações — Laboratório 05, o intervalo do meu número

Origem: acertos.csv · semente 20260901 · nível 0.95 — o passo 5
do slide 20, registrado sem ninguém copiar nada à mão.

| variante | casos | taxa | intervalo 95% | largura |
|---|---:|---:|---|---:|
| linha_de_base | 60 | 0.2833 | [0.1667; 0.4000] | 0.2333 |
| linha_de_base (metade) | 30 | 0.2333 | [0.1000; 0.4000] | 0.3000 |
| alerta_desgaste | 60 | 0.6833 | [0.5667; 0.8000] | 0.2333 |
| alerta_desgaste (metade) | 30 | 0.5333 | [0.3667; 0.7000] | 0.3333 |

A largura com metade dos casos cresceu, para cada variante; a razão média foi ×1.36, perto de raiz de dois (1.4142) — e não perto do dobro: é o erro padrão encolhendo com a raiz de n (slide 15). A razão de CADA variante oscila em volta do valor previsto, porque percentil de reamostragem em dados de 0 e 1 anda em degraus.

## As quatro perguntas do slide 21

**1. Qual a largura do intervalo da sua métrica principal?**

R: Nos 60 casos de `acertos.csv` (taxa de acerto do nível de risco, com semente `20260901`), as duas variantes ficaram com largura de `0,2333` (cerca de `23,3` pontos percentuais): a `linha_de_base` acertou `28,33%` com faixa de `16,67%` a `40,00%`, e a `alerta_desgaste` acertou `68,33%` com faixa de `56,67%` a `80,00%`.

**2. Os intervalos das duas variantes se sobrepõem?**

R: Não se sobrepõem. A faixa da `linha_de_base` vai de `16,67%` até `40,00%` e a da `alerta_desgaste` começa só em `56,67%` e vai até `80,00%` — fica um espaço livre de `16,67` pontos percentuais entre elas. Mesmo assim, olhar as duas faixas separadas não fecha a comparação sozinho: quem decide de verdade é a conta feita direto sobre a diferença caso a caso, no próximo laboratório.

**3. Com metade dos casos, quanto a largura cresceu?**

R: Caindo de `60` para `30` casos, a largura aumentou nas duas variantes: na `linha_de_base` foi de `0,2333` para `0,3000` (`1,29` vez maior) e na `alerta_desgaste` foi de `0,2333` para `0,3333` (`1,43` vez maior). Na média das duas, cresceu `1,36` vez — perto da raiz de dois (`1,4142`), e bem longe do dobro (`2,00`).

**4. O que essa largura permite afirmar ao seu cliente?**

R: Com os 60 casos avaliados hoje, a versão `alerta_desgaste` acerta o nível de risco em `68%` das ordens de serviço, mas a faixa compatível com esses dados ainda é larga — vai de `57%` a `80%` (`23` pontos percentuais de incerteza). Isso já serve para mostrar que ela fica bem acima da versão antiga (`17%` a `40%`), mas ainda não permite prometer um número fechado como "acerta 7 em cada 10"; para apertar essa faixa, vamos precisar testar em mais casos reais.

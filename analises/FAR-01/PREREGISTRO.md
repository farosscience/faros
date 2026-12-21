# FAR-01: pré-registro do esquema de classificação

Versão 0.2, 29/11/2026. Escrito antes de qualquer extração ou classificação.

A versão 0.1 passou por uma revisão de desenho cega (agente sem contexto,
operado pelo autor; relatório em `AUDITORIA-desenho-v0.1.md`). Todas as
correções apontadas foram aceitas. Mudanças depois deste commit entram como
desvios registrados, com data e motivo.

## Pergunta

Os achados das auditorias do Faros diferem em tipo conforme a forma de auditoria?

Isto é descritivo. As formas de auditoria não são sorteadas: variam junto com a
pergunta auditada, o momento, as instruções e quem convidou o auditor. A análise
não permite dizer que uma forma *causa* um tipo de achado.

## Unidades

**Auditoria:** um registro no campo `auditorias` de uma entrada, com relatório ou
conversa disponível. Revisões de desenho com relatório no repositório também
contam, incluindo as revisões deste próprio pré-registro.

**Achado:** um problema que o relatório aponta no trabalho auditado e que pede uma
mudança no código, nos números, no método, no texto ou no procedimento. Elogios,
confirmações e sugestões sem problema apontado não são achados.

**Regra de granularidade:** um achado é uma mudança independente, isto é, uma
correção que pode ser feita sem fazer as outras. Se duas queixas se resolvem com a
mesma correção, são um achado. Um problema repetido no mesmo relatório conta uma
vez. O mesmo problema apontado por duas auditorias conta uma vez em cada.

Um achado conta mesmo que o autor o tenha contestado ou rejeitado. A reação do
autor fica registrada à parte (aceito, rejeitado, pendente) e não entra na
classificação.

## Formas de auditoria (variável explicativa)

| código | forma |
| --- | --- |
| F1 | agente de IA sem contexto, operado pelo autor do trabalho |
| F2 | pessoa externa que usou um assistente de IA em qualquer parte da auditoria, incluindo agente sem contexto operado por ela |
| F3 | pessoa externa sem nenhum uso de IA |
| F4 | outra (descrita) |

A forma é codificada a partir do registro da auditoria no catálogo, antes da
extração, e publicada junto com o congelamento. F4 é descrita, mas não entra no
teste principal.

Variável secundária, sem teste: momento da auditoria (M1 revisão de desenho, antes
de computar; M2 depois de computar).

## Tipos de achado (variável resposta)

| código | tipo |
| --- | --- |
| T1 | bug de código ou execução: o programa não faz o que o método diz |
| T2 | ambiguidade ou lacuna do método: o texto do método permite mais de uma execução |
| T3 | falha de desenho estatístico ou inferencial: o método, mesmo bem executado, não responde à pergunta |
| T4 | exagero ou imprecisão de redação: a conclusão escrita vai além da evidência |
| T5 | erro factual ou numérico: um número, data, citação ou fato está errado |
| T6 | problema de procedimento ou protocolo: cegueira, pré-registro, proveniência, registro |
| T7 | outro: o achado não cabe em T1 a T6 (o classificador descreve) |
| T0 | indeterminado: só para a decisão final, quando os três classificadores discordam |

**Precedência.** Cada achado recebe um tipo. Se mais de um couber, vale o
primeiro desta ordem: T1, T5, T3, T2, T6, T4. Em forma de perguntas:

1. O problema está no código ou na execução? Então é T1, mesmo que apareça como
   número errado.
2. Algum valor, data, citação ou fato está errado? T5.
3. O método, executado como escrito, deixa de responder à pergunta? T3.
4. O texto do método admite execuções diferentes? T2.
5. É sobre cegueira, pré-registro, proveniência ou registro? T6.
6. A conclusão escrita diz mais do que a evidência mostra? T4.
7. Nada disso: T7.

Exemplos de fronteira (fictícios, não tirados do catálogo):

- "A média foi calculada com n−1 no código, mas o texto diz n" → T1.
- "O texto diz 'amostra de 50', a tabela tem 48" → T5.
- "O teste compara dois grupos que, por construção, não podem diferir" → T3.
- "O pré-registro não diz se outliers são removidos" → T2, não T6: a lacuna
  muda a execução.
- "O pré-registro foi commitado depois dos dados" → T6.
- "'Prova que' onde a análise só não refutou" → T4.

**Gravidade** (secundária). O extrator anota, para cada achado, o efeito que o
registro do catálogo mostra depois da auditoria: G1 mudou a resposta da
pergunta, G2 mudou o nível ou o estado de uma afirmação sem mudar a resposta, G3
nenhuma das duas, GX efeito ainda não registrado. A gravidade vem do registro e
não é classificada às cegas; por isso só entra na descrição.

## Quem faz o quê

- **Nenhum extrator ou classificador pode ser o autor do trabalho auditado, nem o
  autor do Faros.** Classificadores também não podem ser pessoas que leram os
  relatórios de auditoria.
- Agentes de IA podem extrair ou classificar se começarem sem contexto e sem
  acesso ao repositório: recebem só os arquivos indicados, fora do repositório.
  Modelo e provedor são declarados.
- Pelo menos um dos dois classificadores principais é de uma família de modelos,
  ou pessoa, diferente do outro.

## Procedimento

1. **Congelamento.** O congelamento é o primeiro commit do catálogo com pelo
   menos 30 auditorias com relatório disponível. Só entram auditorias registradas
   até esse commit. O hash do commit é publicado em `CONGELAMENTO.md`.
2. **Sorteio.** A semente de todos os sorteios abaixo é o valor da primeira rodada
   drand (cadeia quicknet) publicada pelo menos 1 hora depois do horário do commit
   de congelamento. Número da rodada e valor vão para `CONGELAMENTO.md`.
3. **Extração.** O extrator principal lê cada relatório e escreve a lista de
   achados em frases curtas e neutras, sem nome de auditor, modelo, ferramenta,
   forma de auditoria ou detalhe que só uma forma produziria. Junto de cada frase
   vai, também neutro, o texto da afirmação afetada. O extrator sabe a forma,
   porque ela aparece nos relatórios; isto é um limite declarado.
4. **Segundo extrator.** Um segundo extrator, independente, refaz a extração de
   20% dos relatórios (sorteados, arredondando para cima). Relatam-se a
   concordância na contagem de achados por relatório e a lista de achados que só
   um dos dois viu. A extração usada é a do principal.
5. **Correspondência fora do alcance.** A tabela achado → auditoria → forma fica
   fora do repositório, num arquivo cifrado. Seu SHA-256 é publicado antes da
   classificação, e o arquivo só é aberto depois que toda a classificação, o teste
   de cegueira e a decisão por maioria terminarem.
6. **Embaralhamento.** A lista de achados é embaralhada com a semente do passo 2.
7. **Classificação cega.** Dois classificadores independentes recebem só a lista
   embaralhada e este documento. Cada um atribui um tipo a cada achado sem ver a
   forma de auditoria nem a classificação do outro.
8. **Concordância.** Relata-se o kappa de Cohen para o tipo, com IC de 95% por
   bootstrap de 2.000 reamostragens **por auditoria**. Se κ < 0,4, o esquema é
   declarado pouco confiável e o teste principal é relatado só como exploratório.
9. **Desempate.** Achados com tipos diferentes vão para um terceiro classificador
   cego. A classificação final é a da maioria. Se os três discordarem, o achado
   fica como T0.
10. **Teste de cegueira.** Depois de terminar toda a classificação, cada
    classificador tenta adivinhar a forma de auditoria de cada achado. O acaso é
    a proporção da forma mais frequente. A taxa de acerto é testada por
    permutação dos rótulos de forma entre auditorias (10.000 permutações). Se
    p < 0,05 para qualquer classificador, a cegueira é declarada comprometida e o
    teste principal é relatado só como exploratório.

## Análise

**Unidade:** a auditoria. Cada auditoria com pelo menos um achado (excluindo T0)
contribui com peso 1, repartido igualmente entre seus achados. Assim, um
relatório longo não pesa mais que um curto.

**Tabela principal:** soma desses pesos por tipo (T1 a T7) e forma (só F1, F2 e
F3, e só as formas com pelo menos 5 auditorias com achado). É preciso haver pelo
menos duas formas elegíveis. Se não houver, o teste não é executado.

**Teste principal:** estatística qui-quadrado da tabela principal, com p obtido por
10.000 permutações dos rótulos de forma entre auditorias, **dentro de cada
pergunta auditada** (estratos). Estratos em que todas as auditorias têm a mesma
forma não contribuem para a variação e isso é relatado.

**Decisão:** "há diferença detectável entre formas" se p < 0,05. Caso contrário,
"não detectada com este tamanho de amostra". Nunca "as formas encontram os mesmos
erros". Comparações tipo a tipo ou entre pares de formas aparecem só como
descrição, sem conclusão.

**Incerteza das proporções:** a proporção de cada tipo dentro de cada forma vem
com IC de 95% por bootstrap de auditorias (2.000 reamostragens).

**Sensibilidade:** o teste é refeito (a) contando T0 como categoria própria e
(b) excluindo as revisões de desenho (M1). Os resultados são relatados, mas não
mudam a decisão.

**Descrição:** proporção de auditorias sem nenhum achado em cada forma; tabelas
por gravidade e por momento.

**Teste único:** o teste principal é feito uma vez, no congelamento. Se ele não for
executável ou não detectar diferença, isso é o resultado de FAR-01. Qualquer nova
tentativa com mais dados vira uma nova pergunta (FAR-02), com pré-registro e
congelamento próprios.

Todo o código de análise vai para `analises/FAR-01/` e é recomputado por
auditoria no protocolo Faros antes de a afirmação subir de nível.

## Poder e limites conhecidos de antemão

- **Poder:** com cerca de 30 auditorias e uma forma dominante (hoje, F2), só
  diferenças grandes são detectáveis. Por exemplo, um tipo presente em metade das
  auditorias de uma forma e em quase nenhuma da outra. Diferenças pequenas ou
  médias provavelmente passarão como "não detectada".
- **F3** está vazia hoje. F1 tem poucos registros.
- Quase todas as auditorias até agora são de duas perguntas (RAM-06, RAM-11) e
  foram convidadas pelo mesmo autor. O autor continua convidando auditores até o
  congelamento e já conhece os achados descritos em A1. Ele não pode prever a
  classificação cega, mas pode, sem querer, convidar formas que reforcem um
  padrão. Isso é declarado, não corrigido.
- As instruções dadas a cada forma foram diferentes. O tipo de achado pode
  refletir as instruções, não a forma.
- O extrator conhece a forma. O segundo extrator e a publicação da extração
  reduzem, mas não eliminam, esse viés.

## Adendo de 15/12/2026, 19h50 em Brasília (22h50 UTC): métricas do piloto de leituras abertas (PAP-01 D8, LTS-01 D5)

Registrado antes da janela do piloto e sem nenhuma leitura de que o projeto tivesse conhecimento na hora do registro (conferências no cabeçalho do desvio PAP-01 D8: entradas do repositório sem leitura e sem pasta de entregas; a planilha do formulário, que não pode ser vista daqui, confirmada pelo autor em 15/12 e, em trecho acrescentado em 21/12/2026 (nota abaixo), de novo em 21/12/2026, sem resposta da PAP-01 nem da LTS-01; o que elas não alcançam está dito lá; conversas geradas e não entregues não são observáveis), no branch `proposta/leituras-abertas`; vale quando os desvios PAP-01 D8 e LTS-01 D5 entrarem na main. **Só acréscimo:** não muda o esquema de classificação, as unidades nem a análise acima. As métricas abaixo descrevem o próprio método do Faros (o primeiro objeto de estudo dele, como propôs o GPT no debate de 15/12/2026, `analises/DEBATE-2026-12-15-gpt.md`, resposta 2). São descritivas: com até 3 itens e uma amostra de conveniência, não há teste de hipótese nem generalização, e nenhuma delas decide nada sobre os itens.

| Métrica | Definição | Fonte do dado |
|---|---|---|
| Taxa de conclusão | Entregas cuja resposta da etapa 1 está completa (o link abriu no recebimento, o texto colado está visível e a resposta traz o bloco de divergências ou a linha de nenhuma divergência), dividido pelo total de entregas registradas na janela. Relatada também, à parte, para os convites diretos registrados: quantos viraram entrega, contando só as entregas cujo leitor se identificou (nome autorizado) ou declarou o vínculo no formulário; as outras não podem ser ligadas a um convite, e o número é um mínimo. | Registro de recebimentos e evidências salvas (D8/D5, (2)); lista de canais ((8)) |
| Tempo por leitura | Minutos declarados pelo leitor no formulário, e só isso: os horários do link não são usados, porque medem a geração da IA e não o tempo do leitor. Relatados a mediana, o mínimo e o máximo, por item. | Formulário |
| Propostas localizáveis | Número de propostas e quantas cumprem o critério de "localizável" ((3)), por leitura, por item e no total. | Registro de divergências; conferência por script |
| Custo de investigação | Horas de trabalho registradas e dias corridos por investigação, até a conclusão ou o fim do orçamento (4 h, 21 dias); número de conversas de revisão adversarial. | Registro de cada investigação ((4), (6)) |
| Propostas que a revisão adversarial deu como reais e o editor rejeitou (discordância entre avaliações, não prova de erro) | Entre os grupos investigados, os que terminaram **rejeitados** pelo Faros embora a etapa 1 da revisão adversarial (o outro modelo, sem ver a conclusão do Faros) tenha dado a divergência como real. Mede discordância entre duas avaliações, não que a proposta estava errada: a rejeição é decisão editorial, contestável. Relatadas também as rejeitadas com força "formalmente demonstrada". | Registro de divergências; revisões publicadas ((6)) |

Também relatados, sem métrica própria: o número de leituras por grupo de competência declarada e por plataforma; as marcas de (2), por tipo; o número de "Proposta — não investigada" no fim. Os achados do piloto podem entrar depois na classificação desta pergunta pelo procedimento acima, sem mudar o que aqui foi fixado.

**Correção de 15/12/2026, 20h38 em Brasília (23h38 UTC), antes de qualquer leitura registrada ou conhecida pelo projeto** (auditoria única das leituras abertas, rodada 1; ver PAP-01 D8 / LTS-01 D5, item (10)): a última métrica, antes chamada "críticas convincentes que se revelam erradas", foi renomeada, porque uma rejeição editorial não prova que a proposta estava errada; o tempo por leitura passou a usar só o que o leitor declara; os convites diretos que viraram entrega passaram a contar só os leitores identificados ou com vínculo declarado; "3 itens" virou "até 3 itens".

**Correção de 15/12/2026, 21h30 em Brasília (00h30 UTC de 16/12)** (auditoria única das leituras abertas, rodada 2; ver PAP-01 D8 / LTS-01 D5, item (10)): "antes de qualquer leitura" virou "antes de qualquer leitura registrada ou conhecida pelo projeto", com a conferência que foi feita. As métricas não mudaram; "propostas" são as registradas no formato pedido no kit (D8/D5, (3)).

**Correção de 21/12/2026, em Brasília** (auditoria única das leituras abertas, rodada 3; ver PAP-01 D8 / LTS-01 D5, item (10)): "antes de qualquer leitura do piloto registrada ou conhecida pelo projeto" passou a "antes da janela do piloto e sem nenhuma leitura de que o projeto tivesse conhecimento na hora do registro", porque a conferência de 15/12 não cobria a planilha entre ~9h30 e ~19h50; os formulários foram conferidos de novo pelo autor em 21/12/2026 (nenhuma resposta da PAP-01 nem da LTS-01; detalhes no cabeçalho do desvio PAP-01 D8). As notas de 20h38 e 21h30 ficam como foram escritas. As métricas não mudaram.

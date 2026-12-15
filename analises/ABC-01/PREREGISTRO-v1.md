# ABC-01: pré-registro v1.0

**Estado:** escrito em 14/12/2026, perto das 23h30 (horário de Brasília), antes de montar qualquer kit e antes de qualquer voto. A v0.5 (`PREREGISTRO.md`, mantida intacta como histórico) foi **reprovada** na auditoria final, pela regra fixada antes de rodá-la (`AUDITORIA-desenho.md`, "Auditoria final da v0.5"). Esta v1.0 é o pré-registro novo que aquela regra manda escrever. Ela parte da v0.5 e corrige os 5 bloqueantes do Gemini e as ressalvas listadas na seção 13. **Ainda não foi auditada.** A auditoria final da v1.0 é a última: se algum modelo reprovar, a ABC-01 é encerrada (seção 12).

**Caixa de escopo** (vai, com este texto exato, em todo material público da ABC-01: kit, site, relatório, posts; seção 11):

> A ABC-01 pergunta só se um enunciado em Lean diz a conjectura abc **clássica** (Oesterlé–Masser, como em Granville e Tucker 2002). Ela **não** mede se o enunciado diz o que o autor do anúncio quis dizer, **não** julga a prova e **não** comenta o anúncio nem o autor. Um enunciado pode diferir da abc clássica e ainda dizer exatamente o que o autor pretendia.

## 0. Quem viu o quê, e quando

**O autor do Faros (pessoa, L. Z. C.), que escreveu o pedido de abertura às 22h10 de 14/12/2026 em Brasília:**
- O pedido cita o prefixo do hash e uma frase do relatório público de 14/12/2026 sobre as provas. Então o autor do Faros teve contato com esse relatório, ou com uma descrição dele, antes de fixar a regra da fonte e o critério de viabilidade.
- Ele baixou o pacote pelo link do post do anúncio às 22h15 (o site faz o download automático) e colou o texto do post na conversa às 22h27.
- **Declaração escrita dele, de 14/12/2026, 22h41 em Brasília:** "Eu só baixei o pacote (o site fez o download automático) e não abri nem li nenhum arquivo dele".
- **Declarações escritas dele, de 14/12/2026:**
  - às 22h46: "eu sou so usuario do plano Pro ok? nao tenho nenhuma relacao com a anthropic";
  - às 22h48, sobre relação com o autor do anúncio: "voce realmente acha que eu tenho acesso a essas pessoas? não tenho";
  - às 22h48, sobre o post e as discussões: "eu li quando saiu, nao lembrava de muita coisa, agora so peguei o link, copiei e colei. nao li nasa" ("nasa" = "nada").
- Depois disso, ele leu os dois relatórios da auditoria final da v0.5 (Sabiá e Gemini), que descrevem, entre outras coisas, o conteúdo do post arquivado e das reportagens.
- Vale para o relatório de 14/12 a **suposição conservadora** de que ele teve contato com ele antes das 22h10. Isso não alcança o conteúdo dos arquivos do pacote, que ele declara não ter lido. Por isso ele não escreve a nota de notação (seção 7), não vota, não valida votos e não escolhe registradores, pilotos nem auditores do kit (seções 7 e 8).

**Quem escreveu a v0.1 a v0.5 (o assistente Claude, operado pelo autor do Faros), nesta ordem (horários aproximados, em Brasília):**
1. Às 22h10–22h12, a página inicial do alpo.ge, por uma cópia em cache da ferramenta de leitura da web, com data de 14/12/2026, 21h48 UTC. O ambiente não alcança o alpo.ge diretamente.
2. Às 22h12–22h15, trechos de resultados de busca sobre o anúncio (seção 2).
3. Às 22h18, o arquivo do item, lido por inteiro para medir a viabilidade. Quem leu pode ter formado uma impressão sobre a fidelidade. Ela não foi registrada, não vai ao kit e não vota. Os fatos sobre os outros 40 arquivos (seção 2) vieram de varredura automática, cuja saída mostrou só:
   - nomes e tamanhos dos arquivos (listagem do tar);
   - nenhuma ocorrência de padrões de licença;
   - a contagem das linhas `import` (todas `import Mathlib`);
   - o total de linhas (`wc -l`);
   - os nomes das definições do item (só no próprio arquivo dele);
   - as 5 primeiras linhas de `AbcInequalityFields.lean` (`import Mathlib`, uma linha vazia e três `set_option`), vistas por acidente ao conferir os cabeçalhos.

   A presença de `sorry` nos outros 40 não foi varrida: vem do pedido de abertura e das reportagens.
4. Às 22h22, o PDF de Granville e Tucker, por uma ferramenta que devolveu um resumo do enunciado, sem a fórmula. Foi depois da leitura do Lean.
5. Lang (1990), Oesterlé (1988) e as notas de Waldschmidt não foram abertos.
6. O relatório público de 14/12 e o post não foram abertos. O texto do post só foi visto quando o autor do Faros o colou, às 22h27; a captura arquivada (seção 2) não foi aberta.

**Quem escreveu esta v1.0 (o assistente Claude, numa conversa nova, operado pelo autor do Faros), em 14/12/2026, entre 23h04 e 23h40:**
- leu a v0.5, o `AUDITORIA-desenho.md`, os dois relatórios da auditoria final (Sabiá e Gemini, colados pelo autor do Faros), os pré-registros da PAP-01 e da LTS-01, o PROTOCOLO e o AUDITAR, e o histórico do repositório (`git log` e a execução do GitHub Actions citada na seção 6);
- calculou a data embutida no identificador do post (seção 6), sem abrir o post;
- **não** abriu o pacote, o arquivo do item, o post, a captura, o relatório de 14/12 nem as reportagens;
- o relatório do Sabiá descreve o conteúdo do post arquivado e das reportagens. Isso não muda nenhuma regra desta v1.0: a referência (seção 5) é a mesma da v0.5, fixada pelo exemplo da regra original de 22h10.

## 1. Pergunta e escopo

**O enunciado `AbcInequalityRationals.Statement`, do pacote `statements_only.tar.gz` de Levent Alpöge, diz a abc clássica (Oesterlé–Masser, como em Granville–Tucker 2002)?** A resposta é uma das categorias da seção 6.

A pergunta é sempre sobre a abc clássica. Ela **não** mede se o enunciado diz o que o autor do anúncio quis dizer (seções 5 e 11 e caixa de escopo).

O Lean garante que uma prova vale para o enunciado formal, não que o enunciado formal é o teorema que o nome promete. A ABC-01 faz só essa segunda pergunta, e só para um enunciado. **O Faros não julga a prova, não comenta a forma de divulgação e não comenta o autor.**

O estudo é **exploratório**: 3 a 5 votos sobre um único enunciado. Ele não estima nenhuma taxa e não generaliza para outros enunciados nem para outros leitores.

## 2. Fontes, com data de acesso

- **Pacote:** `https://alpo.ge/statements_only.tar.gz`, no site do próprio autor, por link no post do anúncio. Nenhum espelho foi usado.
  - Baixado pelo autor do Faros, no navegador do computador dele (o link baixa o arquivo direto), em **14/12/2026 às 22h15 em Brasília**, hora confirmada por ele.
  - A hora de modificação do arquivo é 15/12/2026, 01:15:00 UTC, e bate com essa hora. Ela pode ser o `Last-Modified` do servidor e não prova a hora do download; o SHA-256 é o que fixa a versão.
- **SHA-256 do pacote:** `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796` (69.913 bytes), calculado no computador do autor do Faros e de novo no ambiente de trabalho, sobre a cópia.
- **Conteúdo do pacote:**
  - a pasta `statements_only/` com 41 arquivos `.lean`, 7.424 linhas no total (`wc -l`);
  - todos os arquivos importam só `Mathlib` (varredura); que todos trazem `sorry` no lugar das provas vem do pedido de abertura e das reportagens, e é conferido por varredura na montagem do kit (seção 7), com a saída bruta publicada;
  - não há `lean-toolchain`, `lakefile` nem manifesto, então o pacote **não fixa versão de Lean nem de Mathlib**;
  - não há arquivo LICENSE, e nenhum arquivo tem cabeçalho de licença ou aviso de direitos.
- **Arquivo do item:** `statements_only/AbcInequalityRationals.lean`, SHA-256 `3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`, 926 bytes.
- **Página pessoal** `https://alpo.ge/` (cópia de 14/12/2026, 21h48 UTC): o cabeçalho tem o link "pt&rl, anthropic, pbc" para `https://www.anthropic.com/` e o link "junior fellow, harvard sof". Não tem link para o pacote, para provas nem para licença.
- **Reportagens, vistas só como trechos de busca** em 14/12/2026, entre 22h12 e 22h15 em Brasília, sem arquivar:
  - `https://ai-tldr.dev/releases/anthropic-alpoge-abc-vojta-claude-claim/`: pelo trecho, diz que o post fala em "a strong form of the abc conjecture over number fields" e dá a URL do pacote;
  - `https://letsdatascience.com/news/anthropics-alpoge-claims-claude-assisted-proofs-of-abc-and-v-bac5842a`: data o post da noite de 7 para 8/12/2026 e diz que há só enunciados com `sorry`;
  - `https://aiweekly.co/alerts/anthropics-alpge-claims-claude-aided-abc-vojta-proofs`: diz que o pacote tem 41 arquivos com `sorry` e não fala em "strong form".

  Nenhuma delas é fonte do texto de referência. As páginas podem mudar; o relatório final as reconfere, com data, antes de publicar.
- **Post do anúncio:** `https://x.com/__alpoge__/status/2130080183470411888`, identificado pela URL. Captura arquivada `https://archive.ph/4ApEK`, salva em 15/12/2026 às 01:35:47 UTC pelo autor do Faros. O texto colado na conversa às 22h27 não é usado como fonte.
- **Relatório público de 14/12/2026 e provas oficiais:** os endereços entram na montagem do kit, para a etapa 2. As provas não são baixadas e não vão à etapa 1. Este pré-registro não depende do conteúdo deles.

## 3. Viabilidade (critério fixado no pedido de abertura, 22h10, antes do download)

**Unidade de contagem, para todo este texto:** "linha" é linha física, como conta o `wc -l`, incluindo linhas vazias. "Linha não vazia" é a que tem ao menos um caractere que não é espaço.

**Critério:** é viável se o enunciado, mais o fecho das definições de que ele depende que não estão na Mathlib, couber em até 200 linhas de Lean coladas (o valor 200 conta como dentro), sem comentários longos, e se não depender de nenhuma definição ausente do pacote. (Uma reportagem citada na seção 2, a letsdatascience, diz que uma definição central não foi publicada; o arquivo do item não usa nenhum nome fora dele e da Mathlib.)

**Medida:**
- O arquivo do item tem **51 linhas**, das quais **29 não vazias** e 0 de comentário. O kit cola o arquivo inteiro (seção 7), então o que se cola são essas 51 linhas.
- O fecho fora da Mathlib tem 4 definições, todas no próprio arquivo, mais o `Statement`: `naturalRadical`, `NaturalInequalityAt`, `tower`, `AbcInequality` e `Statement`.
- A divisão das 29 linhas não vazias por tipo (`import`, `set_option`, abertura de espaço de nomes, cabeçalhos de declaração, corpo de declaração, outras) é feita **por script** na montagem do kit, sem leitura humana, e publicada no desvio do kit. A v0.5 citava "9 linhas de código de definição" sem dizer como contou; esse número não entra em nenhuma regra.
- O arquivo não importa nenhum outro arquivo do pacote, e nenhum outro arquivo usa esses nomes.
- Fora dessas definições, usa só objetos da Mathlib, por exemplo `Nat.primeFactors` e `Nat.Coprime`.

**Resultado: viável** (51 ≤ 200; nenhuma definição ausente). Por isso não há `VIABILIDADE.md`.

**Compilação, antes do kit, em regra única:**
- Compila-se o arquivo **sem nenhuma edição** contra o último commit da `master` da Mathlib no dia da compilação, com o `lean-toolchain` dele.
- Registram-se o commit e o resultado. A semântica dos nomes da Mathlib usada no kit é a desse commit.
- Se não compilar, compila-se, ainda sem edição, contra a última versão marcada (tag) da Mathlib publicada até 06/12/2026, inclusive. Se também não compilar, isso entra como desvio datado, e o item fica parado até uma decisão das três auditorias do kit (seção 7), todas de acordo, antes de qualquer voto; sem acordo, a ABC-01 é encerrada.

## 4. Item: um só, e por quê

O item `AbcInequalityRationals.Statement` foi fixado pelo nome no pedido de abertura (22h10), antes do download, e portanto antes de qualquer arquivo ser aberto. O pedido o descreve como "o da abc racional". O nome veio do conhecimento prévio do autor do Faros sobre o anúncio e o relatório (seção 0). A escolha pode ter sido feita conhecendo o que se diz publicamente sobre o item; isso não muda a resposta sobre ele, mas é declarado.

Dos outros dois arquivos com "Abc" no nome, `AbcInequalityFields` e `AbcInequalityRelative`, só as 5 linhas de cabeçalho do primeiro foram vistas (seção 0). A leitura de que tratam de corpos de números é só uma interpretação dos nomes.

Não há amostra porque a pergunta é sobre uma única afirmação nomeada. Os 41 arquivos tratam de problemas diferentes, e uma taxa de fidelidade entre eles não teria interpretação comum.

## 5. Texto de referência (o "original")

### 5.1 A regra original e o abandono declarado do passo (i)

A regra da referência foi escrita pelo autor do Faros no pedido de abertura do estudo, em 14/12/2026 às 22h10 em Brasília, antes do download (22h15) e antes de qualquer leitura de arquivo do pacote. O texto literal é:

> "(i) o enunciado da abc no próprio anúncio/nota do autor, se ele der um; (ii) uma formulação clássica citável e de acesso aberto (ex.: Oesterlé/Masser 1985 citado num survey aberto de autor reconhecido)"

**O passo (i) foi abandonado de forma declarada desde a v0.5** (decisão do autor do Faros, 14/12/2026, 22h49). Motivos:
- aplicá-lo exigiria identificar e ler todo texto do autor que pudesse contar como "nota": o relatório de 14/12, as provas e outros. Os critérios para isso só poderiam ser escritos depois de quem escreve ter lido o Lean (auditoria, rodada 4, B1);
- a pergunta passa a ser só sobre a abc clássica (seção 1), e o limite fica na seção 11 e na caixa de escopo.

**Registro, sem efeito na regra:** a verificação do post feita em 14/12/2026 pelo autor do Faros, que declara não ter lido nenhum arquivo do pacote, não achou desigualdade escrita com quantificadores (captura `https://archive.ph/4ApEK`). Isso fica só como registro. A v1.0 não depende dessa verificação.

### 5.2 A referência: o passo (ii) da regra original

A referência é definida **pelo conteúdo**: a forma ε–κ_ε de Oesterlé e Masser. Para todo ε > 0 existe uma constante κ_ε tal que, para inteiros positivos coprimos a, b, c com a + b = c, vale c ≤ κ_ε · (∏_{p | abc} p)^{1+ε}.

- **Esta é a forma que o próprio exemplo da regra original dá** ("Oesterlé/Masser 1985 citado num survey aberto de autor reconhecido"). O conteúdo da referência, portanto, não foi escolhido depois da leitura do Lean.
- **Só a obra da citação foi escolhida depois da leitura do Lean.** Uma forma "forte" ou efetiva não cabe, porque a regra pede "formulação clássica".
- **Fonte da citação literal:** A. Granville e T. J. Tucker, "It's As Easy As abc", *Notices of the AMS* 49(10), nov. 2002, p. 1224–1231. O enunciado rotulado "Oesterlé and Masser's abc-conjecture" está na **p. 1227**, segundo a rodada 4 e as duas auditorias finais da v0.5. **Ainda será conferido** na página impressa, na montagem do kit (seção 12, passo 3), e uma imagem da p. 1227 vai ao desvio do kit, junto com a transcrição.
- O PDF é de leitura gratuita em `https://www.ams.org/notices/200210/fea-granville.pdf`. O kit dá a referência completa **sem afirmar quem é o titular dos direitos**.
- O kit transcreve o enunciado literalmente, com o produto ∏_{p | abc} p como está na fonte (sem a palavra "radical"), e dá a página.

**Salvaguardas da referência:**
1. **A referência é o conteúdo, não a obra.** Qualquer fonte confiável que dê a forma ε–κ_ε dá o mesmo texto de referência, a menos de notação. Granville e Tucker é só a fonte da citação. Foi escolhida por ser em inglês (a língua do kit), de leitura gratuita, de autores com publicações em teoria dos números, e por dar o enunciado isolado.
2. **Candidatas que não foram escolhidas como fonte da citação:**
   - Oesterlé (1988), Séminaire Bourbaki, exposé 694, *Astérisque* 161–162: tem leitura gratuita no Numdam, mas está em francês;
   - Masser (1985): sem leitura gratuita conferida;
   - Lang (1990), *Bull. AMS* 23: não foi aberto;
   - Waldschmidt: notas em mais de uma versão.
3. **Conferência às cegas:** uma das partes da auditoria do kit, numa conversa **sem o Lean**, confere que a transcrição é a forma ε–κ_ε descrita acima e que ela tem menos de 50 palavras (seção 7).
4. **Comparação secundária:** o kit traz também a forma "para todo ε > 0, só finitas triplas coprimas positivas com a + b = c e c > (∏_{p|abc} p)^{1+ε}". Ela é equivalente à principal por um argumento curto padrão (seção 6). Uma divergência entre as categorias dadas às duas **mede ruído dos leitores**, não sensibilidade à escolha da referência, e é relatada assim. O voto é o da referência principal.

## 6. Categorias, argumento curto, testemunha e o mesmo crivo para os dois lados

Estas definições prevalecem sobre qualquer outro documento do Faros, para a ABC-01.

- **Argumento curto:** um texto de **no máximo 15 linhas**, escrito pelo votante, que deduz um enunciado do outro. Pode usar só:
  - as definições dos dois enunciados (com as da Mathlib que o kit traz);
  - fatos elementares: aritmética de inteiros e racionais, propriedades de primos e do mdc, desigualdades com potências reais e escolha de constantes.

  Não pode usar que algum dos enunciados é verdadeiro.
- **"A implica B"** quer dizer que há um argumento curto que deduz B de A. **FIEL** quer dizer que o enunciado em Lean e a referência se implicam mutuamente, como na PAP-01 e na LTS-01. Não há lista fechada de reformulações permitidas.
- **Diferenças que contam como FIEL** quando o voto mostra o argumento curto que as atravessa, nas duas direções. Os exemplos são **ilustrativos, não exaustivos**:
  - inteiros contra racionais;
  - a + b = c contra a + b + c = 0;
  - positivos contra não nulos;
  - variantes de "coprimos";
  - "existe κ_ε" contra "só finitas exceções";
  - ε restrito (por exemplo, a (0, 1] ou à forma 1/n) contra ε > 0;
  - desigualdade estrita contra não estrita;
  - finitos casos absorvidos pela constante;
  - o produto dos primos distintos escrito de outro jeito.
- **Testemunha** (a "diferença concreta" da v0.5): um caso específico, nomeado no voto, que mostra por que um enunciado não se deduz do outro, **com a direção que ele bloqueia**. Pode ser uma hipótese que um enunciado tem e o outro não, um valor de ε ou uma tripla coberta por um e não pelo outro, ou uma quantidade que um dá de forma explícita e o outro só afirma existir. "Explícito contra existencial" só pode ser usado contra a direção "existencial ⇒ explícito".

**O mesmo crivo para os dois lados (substitui a "regra simétrica" da v0.5):**
- Cada **elemento** de um voto, seja um argumento curto, seja uma testemunha, vale só se estiver **matematicamente certo**. Os dois tipos passam pelo mesmo juízo, dos mesmos registradores, pela mesma regra de maioria (seção 8, item 4 da validade).
- Um argumento curto e uma testemunha para a mesma direção não podem estar ambos certos. Assim:
  - **um argumento curto cai** se uma testemunha certa mostrar que ele está errado;
  - **uma testemunha cai** se um argumento curto certo deduzir, apesar dela, o enunciado na direção que ela diz bloquear.
- Os elementos que podem derrubar outros são **os de qualquer entrega do lote** (seção 8) **e os das notas dos registradores**, dos dois lados, sem distinção de categoria nem de ordem de chegada. Nada de fora do lote e das notas conta, e nada que chegue depois do fechamento da coleta reabre a validação (seção 8).

**Categorias, com o que cada uma exige:**

| Categoria | Lean ⇒ referência | Referência ⇒ Lean |
|---|---|---|
| **FIEL** | argumento curto | argumento curto |
| **MAIS FORTE** | argumento curto | testemunha |
| **MAIS FRACO** | testemunha | argumento curto |
| **OUTRO PROBLEMA** | testemunha | testemunha |

Se o votante não consegue dar nem o argumento nem a testemunha para uma das direções, a resposta é **"não sei"**: não é voto. O relatório diz à parte quantos "não sei" houve.

**O que cada categoria quer dizer, e o que não quer.**
- FIEL: os dois textos afirmam o mesmo.
- MAIS FRACO: a referência implica o Lean por argumento curto, e o Lean não implica a referência por argumento curto.
- MAIS FORTE: o Lean implica a referência por argumento curto, e a referência não implica o Lean por argumento curto. MAIS FORTE, em particular, não indica erro e pode ser compatível com o que o anúncio diz.
- OUTRO PROBLEMA: nenhum dos dois se deduz do outro por argumento curto.

As quatro categorias se excluem: um voto MAIS FORTE e um voto MAIS FRACO dizem coisas incompatíveis, e **nunca contam como concordantes** (seção 8). Nos registros, o voto é guardado pela categoria; os rótulos "confirma" e "refuta" do PROTOCOLO só aparecem no campo técnico do schema (seção 8) e não decidem nada.

**Nenhuma categoria diz que o enunciado, a prova ou o anúncio está certo ou errado.** Um resultado decidido, em qualquer categoria, quer dizer que os leitores cegos concordaram, não que um especialista concordaria.

**"Trivial" (pergunta secundária, descritiva, só depois do voto travado):**
- **Onde fica:** fora da etapa 1. O Texto 1 do kit **não** traz a pergunta, a definição de "trivial", nem as palavras "trivial", "vazio" ou "vácuo"; a auditoria do kit confere isso. A pergunta vem num **Texto 1b**, colado na mesma conversa só depois de a resposta da etapa 1, com a categoria, estar escrita (voto travado; AUDITAR, item 2, confere a ordem pelo link). Ela é respondida só pelo enunciado, antes da etapa 2.
- **Texto da pergunta:** o mesmo da LTS-01, adaptado só no sujeito: "o enunciado em Lean, mesmo fiel, se resolve por uma conta finita pequena, uma identidade que sai da definição ou um argumento de poucas linhas que um leitor sem especialização reconstrói?" Respostas: sim, não, não sei. O relatório dá a distribuição completa, e "trivial" não vota.
- **Que a pergunta não foi criada para este item:** ela já existia, como pergunta secundária respondida na leitura, no pré-registro da LTS-01, v0.3, commit `3f26439799cc7f96265bf90d4247688c2df67880` ("LTS-01: pré-registro v0.3 antes do sorteio"), seções 6 e 7, `analises/LTS-01/PREREGISTRO.md`. Data do commit: 07/12/2026, 17:22:32 (horário de Brasília). Carimbo externo: a execução 47910650851 do GitHub Actions ("Site (GitHub Pages)") desse commit foi criada pelo GitHub em **2026-12-07T20:22:36Z**. Não há commit anterior a 07/12/2026 com essa pergunta. O post do anúncio, pela data embutida no identificador (formato "snowflake" do X: milissegundos = (id >> 22) + 1288834974657), é de **2026-12-07T23:21:05Z**: o commit é cerca de 3 horas anterior. A conta é reprodutível; o horário não foi conferido na página do post. A v0.5 usava outro texto ("hipóteses vazias…"); a v1.0 volta ao texto da LTS-01 para não descrever um defeito específico.

## 7. Kit

- **Autorização do autor do anúncio, antes de montar o kit (plano A e plano B, declarados agora):**
  - Depois da aprovação desta v1.0 (seção 12) e antes de montar o kit, o Faros pede, em nome do projeto, por um canal público do autor do anúncio, autorização escrita para colar no kit o arquivo do item e a forma elaborada dele. O texto do pedido é publicado no desvio do kit. O pedido não pede opinião sobre a fidelidade nem descreve resultado nenhum.
  - **Plano A** (autorização escrita recebida em até 14 dias corridos do envio): o kit cola o arquivo e a forma elaborada, como abaixo, e a autorização é registrada no desvio.
  - **Plano B** (recusa, ou sem resposta em 14 dias): o kit **não** cola o arquivo nem a forma elaborada. A **pessoa** que vota baixa o pacote no site do autor, confere o SHA-256 (o kit dá o valor e o comando), abre o arquivo do item e o anexa à conversa da etapa 1, como na regra dos kits com PDF da fonte (AUDITAR, item 11). O texto para a IA diz que o arquivo está anexado, que ela não use a internet, e que, se ele não estiver anexado ou não puder ser lido, responda só `LEAN FILE MISSING`. O resto do kit (Mathlib, referência, tabela, nota de notação) não muda. O piloto é feito na versão do plano que valer.
  - O plano é decidido só pela resposta do autor do anúncio, nunca pelo conteúdo do arquivo.
- **Etapa 1 (o voto), sem internet:** a busca e a navegação ficam desligadas até a resposta que vota (AUDITAR, item 10, no commit `b852da9`). O kit é autossuficiente (no plano B, com o arquivo anexado) e traz:
  1. no plano A, o arquivo do item **inteiro, sem nenhuma linha suprimida**, inclusive as linhas `set_option`, que a nota de notação explica. Suprimir qualquer linha só é possível por desvio datado aprovado pelas três auditorias do kit;
  2. a definição e o docstring de cada nome da Mathlib que o enunciado usa, tirados do commit da seção 3, com a atribuição, o link e o texto da licença Apache-2.0 e os avisos de copyright e o NOTICE dos arquivos de origem, como pede a seção 4 dessa licença;
  3. no plano A, a forma elaborada do `Statement`, com as coerções visíveis (`#print` com `set_option pp.coercions true`);
  4. o texto de referência principal e a forma secundária (seção 5), com a referência completa;
  5. as definições e a tabela da seção 6, **sem** o parágrafo "Trivial";
  6. a caixa de escopo;
  7. a nota de notação.

  O kit **não traz opinião de ninguém** sobre a correspondência.
- **Escolha dos trechos da Mathlib:** entram todos os nomes da Mathlib que aparecem no fecho e na forma elaborada (inclusive instâncias, coerções como `Nat.cast` e funções como `Real.rpow`), extraídos por procedimento mecânico (script publicado), e nenhum outro. A auditoria do kit confere que nada foi omitido nem acrescentado.
- **Teto do kit inteiro:** até **400 linhas** somando o arquivo do item, os trechos da Mathlib e a forma elaborada; o valor 400 conta como dentro. Acima disso, entra um desvio datado e a viabilidade é reavaliada pelas três auditorias do kit, todas de acordo, antes de qualquer voto; sem acordo, a ABC-01 é encerrada.
- **Nota de notação:**
  - diz só o que cada símbolo de Lean escreve (por exemplo, que `∏ p ∈ s, f p` é um produto sobre um conjunto finito) e o que cada `set_option` do arquivo faz em geral;
  - não compara o Lean com a referência, não calcula nem estima valores das definições, não destaca nenhuma definição do arquivo e não usa as palavras das categorias nem "trivial", "vazio" ou "vácuo";
  - é **escrita por um terceiro que não leu o relatório de 14/12 nem o post**, escolhido como os pilotos (abaixo), ou, se escrita por quem montou o kit, conferida linha a linha contra esta regra pelas três auditorias do kit;
  - é **congelada num desvio datado antes de qualquer voto**.
- **Texto 1b (depois do voto travado, antes da etapa 2):** só a pergunta "trivial" da seção 6.
- **Etapa 2 (só depois do Texto 1b):** o relatório público de verificação de 14/12/2026, comentários e notas públicas sobre o pacote e o debate público, com links fixados ou arquivados. Nada da etapa 2 muda o voto.
- **Auditoria do kit (quem a faz e quem a escolhe):**
  - **Quem:** três modelos de famílias que não são da Anthropic, um de cada: GPT (OpenAI), Gemini (Google) e Sabiá (Maritaca).
  - **Qual modelo de cada família:** o mais recente que o provedor oferece na interface de conversa no dia da auditoria **cuja data de corte de conhecimento, pela documentação do provedor, seja até 06/12/2026, inclusive**. O nome, a versão e a página da documentação vão ao registro. Se uma família não tiver modelo que cumpra isso, ou não documentar a data de corte, ela é trocada pela primeira, nesta ordem, que cumpra: Mistral, DeepSeek, Qwen. Quem escolhe é esta regra; o autor do Faros só a executa.
  - **Conflito:** nenhum modelo da Anthropic; nenhum modelo de provedor em que o autor do anúncio ou seus coautores declarem trabalhar.
  - **Como:** cada modelo, numa conversa nova, sem memória do Faros, recebe só o kit e um pedido fixo publicado antes no desvio do kit, que pede para conferir o kit contra esta v1.0 e proíbe a web, exceto para conferir citações. Uma conversa à parte, **sem o Lean**, confere a transcrição da referência (seção 5.2). O autor do Faros conduz as conversas e não escreve nada além do pedido fixo e dos arquivos; os links das conversas são publicados.
  - **Regra:** o kit só vai aos leitores se os três aprovarem. Correções de clareza que não toquem a correspondência voltam aos três. Se, depois de uma rodada de correções, algum ainda reprovar, a ABC-01 é encerrada.
- **Teste-piloto:**
  - **Quem:** dois leitores **leigos** que não votam. Leigo, aqui, é quem declara não ter pós-graduação em matemática, não ter publicado em teoria dos números e não ter escrito Lean. Os pilotos cumprem as mesmas condições de cegueira e de conflito dos votantes (seção 8), e o modelo de IA que cada um usa tem data de corte, pela documentação do provedor, até 06/12/2026.
  - **Quem os escolhe:** o mesmo sorteio dos registradores (seção 8), na lista de quem se candidatou como piloto.
  - **Como:** cada um faz o kit inteiro, com no máximo **2 horas**. Registram-se o tempo, o assistente e as dúvidas.
  - **Critério: 2 de 2.** O piloto passa só se **os dois** chegarem a uma resposta completa no formato da seção 6 (categoria com os dois lados da tabela) dentro do tempo. A resposta deles não é publicada antes do fim da coleta e não vota.
  - **Se não passar:** entra um desvio datado. O kit pode mudar só em pontos de clareza que não toquem a correspondência, e quem reavalia a viabilidade e aprova cada mudança são as três auditorias do kit, todas de acordo. Faz-se um novo piloto, com dois outros leitores do mesmo sorteio. Se o segundo piloto também não passar 2 de 2, a ABC-01 é encerrada como "inviável para leitores leigos no prazo".
- **Licença e citação** (o Faros não dá parecer jurídico; isto registra a base usada):
  - O pacote não tem licença. No plano A, o kit cola o **arquivo inteiro do item**: 51 linhas (29 não vazias), 926 bytes, cerca de 0,7% das 7.424 linhas do pacote, mas 100% do arquivo do item.
  - **Por que é preciso colar tudo:** a fidelidade depende de cada termo, e um termo omitido pode mudar a categoria.
  - **Base legal no Brasil:** citação para estudo e crítica, com autor e origem identificados (URL e SHA-256), na medida justificada para o fim a atingir (Lei 9.610/1998, art. 46, III). Se o arquivo for tratado como programa de computador (Lei 9.610, art. 7º, § 1º, remete à lei específica), registra-se a Lei 9.609/1998, art. 6º, II ("citação parcial do programa, para fins didáticos"). Se essa base vale para um estudo de metaciência, e se um arquivo de enunciados é "programa", são pontos discutíveis, e isso fica declarado. Registra-se também a Lei 9.610, art. 8º, I (conceitos matemáticos como tais não são protegidos).
  - **Outras jurisdições:** o repositório e o site ficam hospedados no GitHub, nos EUA. Registra-se, sem opinião sobre se se aplica, o *fair use* (17 U.S.C. § 107). Por isso mesmo, o plano A depende de autorização escrita.
  - **Pedido de retirada** (depois da autorização ou no plano A): se o autor do anúncio pedir, o kit passa ao plano B por desvio, retirando **o arquivo e também a forma elaborada**, que é derivada dele.
  - O pacote em si não vai para o repositório.
  - O texto de referência é citação curta, com referência completa; que ele tem menos de 50 palavras **ainda será conferido** na transcrição (seção 5.2). O kit não afirma quem é o titular dos direitos.
  - Os trechos da Mathlib vão com a licença Apache-2.0, como no item 2 acima.
  - Nada disso fica sob a CC BY 4.0 dos documentos do Faros, e o kit marca isso.
- **Recibo:** igual ao dos outros kits (AUDITAR, item 8).
- **Montagem e publicação:** o kit não é montado junto com este pré-registro e não vai ao site antes da aprovação das três auditorias do kit.

## 8. Votos, validade, registradores, decisão e prazo

### 8.1 A afirmação e o voto

- **A afirmação:** "o enunciado `AbcInequalityRationals.Statement` do pacote de SHA-256 `8320c39d…6796` diz a abc do texto de referência da seção 5". Ela usa o campo `fidelidade` e o tipo `leitura_fidelidade` (PROTOCOLO, "Leituras de fidelidade", commit `b852da9`): um voto não sobe nível, V2 só com decisão FIEL, nunca V1 nem V3. `ja_resolvido` é registrado como `nao_sei`, porque não há etapa de "já resolvido".
- **Voto:** uma das quatro categorias da seção 6, com o que a tabela exige para as duas direções. No campo técnico do schema, FIEL é gravado como `confirma` e as outras três como `refuta`; esse rótulo não decide nada e não aparece em material público (seção 6).

### 8.2 Coleta: um lote, fechado de uma vez

- **Quem vota:** qualquer pessoa, pelo site do Faros, uma vez só, como nos outros kits (a verificação de identidade é a mesma deles, com o mesmo limite declarado de contas falsas). Não votam: o autor do Faros, agentes operados por ele, os registradores, os pilotos, quem escreveu a nota de notação, o autor do anúncio e seus coautores, e quem declarar vínculo de trabalho com a Anthropic.
- **Abertura:** depois da designação dos registradores e do piloto aprovado (seção 12).
- **Fechamento da coleta:** no que vier primeiro: (a) **23h59 de 31/03/2027, horário de Brasília**, pelo carimbo de hora do site do Faros no recebimento (uma entrega recebida às 23h59 conta; uma recebida às 00h00 de 01/04/2027 não conta); ou (b) o recebimento da **10ª entrega** que marque uma das quatro categorias (as respostas "não sei" não contam para esse número). A ordem de chegada serve só para saber quando a coleta fecha; ela **não decide quais votos contam** (seção 8.5).
- **Nada é publicado antes do fechamento:** nenhum voto, nenhuma categoria, nenhuma contagem por categoria. Durante a coleta, o site mostra só quantas entregas chegaram. No fechamento, publica-se a lista dos identificadores das entregas e o SHA-256 de cada uma, num commit com execução do GitHub Actions (carimbo externo); o conteúdo só é publicado com o resultado (seção 8.6).
- **O lote** é o conjunto de todas as entregas recebidas até o fechamento. Entregas recebidas depois são publicadas à parte, não entram no lote e não derrubam nada.

### 8.3 Validade, por regra fixa e em lote

Um voto só vale se cumprir todas estas condições:
1. cada elemento exigido pela tabela da seção 6 está presente para as duas direções;
2. cada argumento curto tem no máximo 15 linhas;
3. a categoria é uma das quatro;
4. **cada elemento do voto, argumento curto ou testemunha, está matematicamente certo e não cai pelo crivo da seção 6**, julgado contra todos os elementos do lote e das notas dos registradores, dos dois lados; para testemunha, também a restrição "explícito contra existencial";
5. a justificativa não contradiz a categoria marcada (por exemplo, um voto MAIS FORTE cuja testemunha é atravessada por um argumento curto do próprio voto, ou um voto FIEL que aponta uma testemunha que não cai);
6. valem as condições de leitura cega (seção 8.7) e a data de corte do modelo (seção 8.7).

**Como se decide cada item:** os três registradores (seção 8.4) julgam cada item de cada voto, cada um sem ver o julgamento dos outros. **Cada item é decidido por maioria de 2 dos 3.** Para o item 4, cada registrador julga cada elemento (certo ou errado) e a maioria de 2 dos 3 decide cada elemento. O voto vale se a maioria considerar cumpridos os seis itens. A ordem de chegada dos votos não entra em nenhum desses juízos.

O voto que falha em qualquer item é **anulado**. Todos os votos, inclusive os anulados (com o motivo e o julgamento de cada registrador) e os "não sei", são publicados com o resultado.

**Nota de correção:** cada registrador escreve, para cada voto, uma nota com a sua opinião sobre os argumentos e as testemunhas. As notas são publicadas ao lado do resultado. Os elementos que elas trazem (argumentos curtos e testemunhas dos próprios registradores) entram no crivo do item 4, como os das entregas.

### 8.4 Registradores: três, pré-designados por critério impessoal

- **Quantos:** três titulares, mais reservas.
- **Quem pode ser** (declarado por escrito no formulário de candidatura, publicado com o nome ou o pedido de anonimato):
  - não é o autor do Faros, nem parente, parceiro(a), quem mora com ele, sócio ou colega de trabalho dele, nem agente operado por ele;
  - não escreveu, montou, auditou ou pilotou nenhuma parte da ABC-01;
  - não é o autor do anúncio nem coautor dele, e não tem vínculo de trabalho com a Anthropic;
  - não leu o relatório de 14/12/2026, comentários ou notas públicas sobre a fidelidade de qualquer enunciado do pacote, nem discussão pública sobre isso, e se compromete a não ler até entregar a validação;
  - se usar assistente de IA, usa um modelo **que não é da Anthropic**, com data de corte de conhecimento, **pela documentação do provedor**, até 06/12/2026, inclusive; o modelo e a página da documentação vão ao registro. Pode não usar assistente;
  - declara a própria formação; não há formação mínima, e isso fica como limite declarado.
- **Quem os escolhe:** ninguém escolhe; é um **sorteio** fixado agora, com a regra da PAP-01 e da LTS-01:
  1. A candidatura (para registrador, para piloto ou para escrever a nota de notação) fica aberta por 21 dias corridos, a partir do anúncio público feito depois da aprovação das auditorias do kit.
  2. No fechamento da candidatura, a lista de candidatos elegíveis pelas declarações, cada um com um identificador, é publicada num commit com execução do GitHub Actions. O autor do Faros não exclui ninguém da lista, exceto por declaração que não cumpre os critérios acima, com o motivo publicado.
  3. Aleatoriedade: o `randomness` da primeira rodada do drand (cadeia padrão da League of Entropy) cujo horário seja ao menos **48 horas** depois da criação da execução do Actions do passo 2.
  4. Cada candidato recebe a ordem SHA-256(randomness + identificador). Os 3 primeiros candidatos a registrador são os titulares; os seguintes, na ordem, são as reservas. Os 2 primeiros candidatos a piloto que não sejam registradores são os pilotos do primeiro piloto, e os 2 seguintes, os do segundo, se houver. O primeiro candidato a nota de notação que não seja registrador nem piloto a escreve.
  5. Se houver menos de 3 candidatos a registrador elegíveis, a candidatura é reaberta uma vez, por mais 21 dias, e a lista nova passa pelos passos 2 a 4. Se ainda houver menos de 3, a ABC-01 é encerrada como "sem registradores".
- **Prazo dos registradores:** cada titular entrega a validação do lote inteiro em até 21 dias corridos depois do fechamento da coleta. Cada validação, ao chegar, tem o SHA-256 publicado num commit, sem o conteúdo. Quem não entregar no prazo é trocado pela próxima reserva na ordem, que valida o lote inteiro em até 21 dias. Se as reservas acabarem, o item fica **sem quórum**.
- O autor do Faros recebe as entregas e as validações e as publica; ele não julga nada.

### 8.5 Decisão: só na mesma categoria, sem depender da ordem de chegada

Depois das três validações:
1. **Votos que contam:** os válidos (seção 8.3), cegos e com modelo dentro da data de corte (seção 8.7). Chame-se V o número deles.
2. **Ordem sorteada:** o `randomness` da primeira rodada do drand cujo horário seja ao menos 48 horas depois da criação da execução do Actions do commit que publica as três validações. Cada voto que conta recebe a ordem SHA-256(randomness + identificador da entrega). Essa ordem substitui a ordem de chegada.
3. **Se V < 3:** o item fica **sem quórum**.
4. **Primeiros 3 da ordem sorteada:** se os três são **da mesma categoria** e ao menos um deles foi feito com modelo de outra família que não Claude (ou sem assistente), o item está **decidido** nessa categoria.
5. **Senão, se V ≥ 5:** olham-se os 5 primeiros da ordem sorteada. Se ao menos 4 são **da mesma categoria** e ao menos um desses 4 foi feito com modelo de outra família que não Claude (ou sem assistente), o item está **decidido** nessa categoria. Senão, o item fica **contestado**, e conta como sem quórum.
6. **Senão (V = 3 ou 4, sem decisão no passo 4):** o item fica **sem quórum**.
7. Votos que contam além do 5º na ordem sorteada são publicados e não decidem.

Categorias diferentes nunca se somam: três votos "não FIEL" de categorias diferentes não decidem nada.

**Exemplos:**
- V = 6; ordem sorteada: FIEL (GPT), FIEL (Claude), FIEL (Claude), … → decidido FIEL no passo 4.
- V = 5; ordem: MAIS FORTE, MAIS FRACO, MAIS FORTE, MAIS FORTE, MAIS FORTE (dois deles com Gemini) → passo 4 falha; no passo 5, 4 de 5 MAIS FORTE, com ao menos um de outra família → decidido MAIS FORTE.
- V = 5; ordem: MAIS FORTE, MAIS FORTE, MAIS FRACO, OUTRO PROBLEMA, FIEL → contestado.
- V = 3, os três FIEL e os três com Claude → passo 4 falha por família; V < 5 → sem quórum.

### 8.6 Publicação, prazo dos passos e o que não reabre

- **Publicação:** em até 7 dias corridos depois da rodada do drand do passo 2 da seção 8.5, publicam-se juntos: todas as entregas do lote, as três validações, as notas de correção, a ordem sorteada e o resultado.
- **Categoria e manchete:** em tudo o que for público, o resultado é escrito "FIEL", "não FIEL (MAIS FORTE)", "não FIEL (MAIS FRACO)" ou "não FIEL (OUTRO PROBLEMA)", nunca "refutado" sozinho, sempre com a caixa de escopo. "Contestado" e "sem quórum" são escritos assim.
- **Item decidido não reabre.** Depois da publicação, nenhum argumento, testemunha, objeção ou voto novo muda a validade de um voto, a ordem sorteada ou o resultado. Uma objeção posterior, de qualquer pessoa, inclusive de um registrador, vira um **aditivo datado**, publicado ao lado do resultado, com a resposta que houver, sem mudá-lo. O mesmo vale para "contestado" e "sem quórum".
- **Família de modelo:** cada voto registra o assistente e o modelo; a família é autodeclarada, e esse limite fica declarado. Um voto feito sem assistente conta como de outra família que não Claude. O relatório dá os votos separados por família.

### 8.7 Cegueira e data de corte dos votantes

- **Quem não conta como cego:** valem as condições do PROTOCOLO e do AUDITAR (itens 5, 6, 8 e 10, commit `b852da9`). Também não conta quem declara ter lido, antes de votar, o relatório público de 14/12/2026, comentários ou notas públicas sobre a fidelidade de qualquer enunciado do pacote, ou discussão pública sobre isso. Isso é perguntado no fim da conversa. Um voto não cego é publicado e não conta.
- **Data de corte:** só contam votos feitos sem assistente ou com modelo cuja data de corte de conhecimento, **pela documentação do provedor**, seja até 06/12/2026, inclusive. Quem confere a data são os registradores, pela documentação pública, no item 6 da validade. Os outros votos são publicados e relatados à parte, e não contam.

## 9. Declaração de conflito

- **Uso do Claude:** o Faros usa o Claude, da Anthropic, para montar e auditar seus estudos. As v0.1 a v0.5 e esta v1.0 foram escritas com o Claude, e **as quatro primeiras auditorias do desenho também foram feitas com o Claude**. A auditoria final da v0.5 foi feita pelo Sabiá e pelo Gemini; a da v1.0 é feita por GPT, Gemini e Sabiá (seção 12).
- **Relação com a Anthropic:** o autor do Faros declara por escrito (seção 0) que é só usuário do plano Pro do Claude e não tem nenhuma relação com a Anthropic nem com o autor do anúncio.
- **Afiliação do autor do anúncio:** pela página pessoal dele (seção 2), o autor do anúncio tem ligação com a Anthropic.

Por isso:
- os votos são de pessoas, cegos, e a decisão exige ao menos um voto concordante de outra família de modelo (seção 8.5);
- os registradores e as auditorias do kit não usam modelos da Anthropic e têm trava de data de corte e exclusão de conflito (seções 7 e 8.4), e são escolhidos por regra fixada agora, não pelo autor do Faros;
- a auditoria cega do relatório final é feita por pessoa ou por outra família de modelo;
- o autor do Faros e agentes operados por ele não votam, não validam votos e não escolhem quem valida.

## 10. Precedência, borda e ambiguidade

Este pré-registro é fixado na `main` depois de 11/12/2026, então vale a regra do PROTOCOLO ("borda, precedência e ambiguidade"):

- **Borda:** os limites contam o valor exato como dentro: 200 e 400 linhas, 15 linhas, 2 horas, 14 e 21 dias, 48 horas, 10 entregas, data de corte até 06/12/2026, prazo até 23h59 de 31/03/2027. Os prazos em dias são corridos e terminam às 23h59 do último dia, horário de Brasília.
- **Precedência:** onde este texto divergir do PROTOCOLO, do AUDITAR, da v0.5 ou de uma entrada `entries/ABC-01.yaml` futura, **vale este pré-registro**, para a ABC-01.
- **Ambiguidade:** uma ambiguidade descoberta depois do resultado não é decidida para resolver a pergunta. O item fica **"sem decisão por ambiguidade"**; os votos e a ambiguidade são publicados, e o item conta como sem quórum. Uma ambiguidade descoberta antes do resultado é resolvida por desvio datado aprovado pelas três auditorias do kit, antes do fechamento da coleta.

Qualquer mudança entra numa seção "Desvios registrados", datada, sem apagar o texto acima.

## 11. O que o resultado NÃO diz

- Nada sobre a prova: nem se existe, nem se está certa.
- Nada sobre os outros 40 enunciados do pacote.
- Nada sobre o autor, sobre o anúncio como um todo ou sobre a forma de divulgação.
- Nenhuma categoria diz que o enunciado está errado como matemática (seção 6).
- O resultado vale para a abc clássica da seção 5. **Não mede se o enunciado diz o que o autor do anúncio quis dizer.** Segundo uma reportagem vista só como trecho de busca (ai-tldr, seção 2), o post fala em uma forma forte da abc sobre corpos de números; quem escreveu este texto não conferiu isso no post. O passo (i) da regra original foi abandonado (seção 5.1). Um enunciado pode diferir da abc clássica e ainda dizer exatamente o que o autor pretendia.
- Mede leitores com assistente de IA, em geral sem especialização, num estudo exploratório de 3 a 5 votos (seção 1). Um resultado decidido quer dizer que os leitores cegos concordaram, não que um especialista concordaria.

A caixa de escopo (topo deste texto) vai em todo material público, com o mesmo destaque do resultado.

## 12. Ordem

1. **Auditoria final do desenho da v1.0:**
   - feita por **GPT (OpenAI), Gemini (Google) e Sabiá (Maritaca)**, os três, cada um numa **conversa nova** (não as da auditoria da v0.5), sem memória do Faros, com o modelo padrão mais capaz que o autor do Faros tiver em cada um, registrado com nome e versão;
   - cada um recebe só este arquivo (`PREREGISTRO-v1.md`, no commit do branch indicado no relatório) e o **mesmo pedido fixo** da auditoria final da v0.5 (`AUDITORIA-desenho.md`), trocando só o nome do arquivo;
   - **regra, fixada agora:** a v1.0 é aprovada só se **os três** derem "VEREDITO: aprovado". Os relatórios (texto e link) são registrados no `AUDITORIA-desenho.md`, inclusive os que reprovarem;
   - **se algum reprovar, a ABC-01 é encerrada.** Não há v1.1 nem outro pré-registro para esta pergunta; o encerramento é registrado com os relatórios;
   - se os três aprovarem, este pré-registro vai para a `main`.
2. Pedido de autorização ao autor do anúncio e decisão entre plano A e plano B (seção 7).
3. Compilação (seção 3) e conferência da p. 1227 de Granville e Tucker na página impressa (seção 5.2); varredura de `sorry` nos 41 arquivos, com a saída bruta publicada.
4. Montagem do kit e aprovação pelas três auditorias do kit (seção 7).
5. Candidatura e sorteio de registradores, pilotos e quem escreve a nota de notação (seção 8.4).
6. Nota de notação, congelada num desvio, e conferida pelas três auditorias do kit.
7. Teste-piloto, 2 de 2 (seção 7).
8. Abertura da coleta, fechamento, validação em lote, sorteio da ordem e publicação (seção 8).

## 13. Versões

- **v0.1 a v0.4** (14/12/2026): reprovadas por quatro auditorias cegas feitas com o Claude (`AUDITORIA-desenho.md`, rodadas 1 a 4).
- **v0.5** (14/12/2026, `PREREGISTRO.md`, commit `914ac5f`): **reprovada** na auditoria final pela regra fixada antes de rodar. Sabiá: aprovado, nenhum bloqueante, 11 ressalvas. Gemini: reprovado, 5 bloqueantes. Os dois relatórios estão transcritos por inteiro no `AUDITORIA-desenho.md`.
- **v1.0** (14/12/2026, este arquivo), pré-registro novo. O que mudou por bloqueante do Gemini:
  - **B1 (registrador único e ordem da fila):** três registradores, pré-designados por sorteio do drand sobre uma lista de candidatos publicada antes, com reservas; cada item da validade decidido por maioria de 2 dos 3; os votos que contam são escolhidos por ordem sorteada depois da validação, e nenhuma regra depende da posição do voto na fila (seções 8.3 a 8.5).
  - **B2 (assimetria e tempo):** o mesmo crivo para argumentos curtos e testemunhas, julgados contra todo o lote e as notas dos registradores (seção 6 e item 4 da seção 8.3); nada é publicado antes do fechamento da coleta; validação em lote, com prazos; item decidido não reabre, e objeção posterior vira aditivo datado (seções 8.2 e 8.6).
  - **B3 (categorias somadas):** decidir exige 3 de 3 ou 4 de 5 **na mesma categoria**; senão, contestado ou sem quórum (seção 8.5).
  - **B4 (data de corte e conflito):** trava de data de corte até 06/12/2026, pela documentação do provedor, e exclusão de conflito (autor do anúncio, coautores, vínculo com a Anthropic ou com o Faros) para registradores, auditorias do kit, pilotos e quem escreve a nota de notação; quem os escolhe é uma regra fixada agora (seções 7 e 8.4). A data de corte dos votantes passou também a ser a da documentação do provedor (seção 8.7).
  - **B5 ("trivial"):** a pergunta saiu da etapa 1 e vai num Texto 1b, depois do voto travado, com o texto da LTS-01; cita-se o commit `3f26439` (07/12/2026, Actions 2026-12-07T20:22:36Z), cerca de 3 horas antes do post, em que ela já existia; não há commit anterior a 07/12 com ela (seção 6).
- Ressalvas aplicadas:
  - do Sabiá: **R1**, caixa de escopo fixa em todo material público (topo e seção 11); **R3**, piloto 2 de 2, definição de leigo, quem escolhe e quem reavalia (seção 7); **R4**, pedido de autorização antes de montar o kit, com plano B declarado (seção 7); **R6**, item decidido não reabre (seção 8.6);
  - do Gemini: **R2**, conferências futuras escritas no futuro (seções 5.2 e 7); **R4**, nenhuma `set_option` suprimida sem desvio aprovado (seção 7); **R5**, o kit não afirma o titular dos direitos da referência (seções 5.2 e 7); **R6**, unidade de contagem de linhas única, divisão das linhas não vazias por script, *fair use*, retirada que inclui a forma elaborada, Apache-2.0 com NOTICE (seções 3 e 7); **R8**, numeração da seção 12 e regra de aprovação com os três modelos (seção 12); **R11**, a frase sobre o anúncio atribuída à fonte (seção 11).
- **Ainda não auditada.** A auditoria final é a da seção 12, passo 1.

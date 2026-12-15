# ABC-01: pré-registro v0.3

> **NÃO APROVADO.** Reprovado na 3ª auditoria cega (14/12/2026), com 2 bloqueantes em aberto (`AUDITORIA-desenho.md`, rodada 3). Não vale como pré-registro e não vai para a `main` até ser aprovado.

**Estado:** escrito em 14/12/2026, à noite (horário de Brasília), antes de montar qualquer kit e antes de qualquer voto. As versões v0.1 e v0.2 foram reprovadas por auditorias cegas; esta v0.3 aplica as correções das duas (seção 14 e `AUDITORIA-desenho.md`).

## 0. Quem viu o quê, e quando

**O autor do Faros (pessoa), que escreveu o pedido de abertura às 22h10 de 14/12/2026 em Brasília:**
- O pedido cita o prefixo do hash e uma frase do relatório público de 14/12/2026 sobre as provas. Então o autor do Faros teve contato com esse relatório, ou com uma descrição dele, antes de fixar a regra da fonte e o critério de viabilidade.
- Ele baixou o pacote pelo link do post do anúncio às 22h15 e colou o texto do post na conversa às 22h27.
- Não há declaração dele sobre se leu algum arquivo `.lean` nem sobre quando viu o post pela primeira vez.

**Suposição conservadora, que vale até uma declaração escrita e datada dele em contrário:** ele viu o post, o relatório e discussão pública sobre o anúncio antes das 22h10. Por isso:
- a aplicação do passo (i) da seção 5 fica com um terceiro cego (seção 5);
- a nota de notação do kit é escrita ou conferida por um terceiro cego (seção 7);
- ele não vota nem valida votos (seção 8).

**Quem escreveu este texto (o assistente Claude, operado pelo autor do Faros), nesta ordem (horários aproximados, em Brasília, com diferença de poucos minutos):**
1. Às 22h10–22h12, a página inicial do alpo.ge, por uma cópia em cache da ferramenta de leitura da web, com data de 14/12/2026, 21h48 UTC. O ambiente não alcança o alpo.ge diretamente.
2. Às 22h12–22h15, trechos de resultados de busca sobre o anúncio (seção 2).
3. Às 22h18, os nomes dos 41 arquivos do pacote e o arquivo do item, lido por inteiro para medir a viabilidade. Quem leu pode ter formado uma impressão sobre a fidelidade. Ela não foi registrada, não vai ao kit e não vota.
4. Às 22h22, o PDF de Granville e Tucker, por uma ferramenta que devolveu um resumo do enunciado, sem a fórmula. Foi depois da leitura do Lean.
5. Lang (1990), Oesterlé (1988) e as notas de Waldschmidt não foram abertos.
6. O relatório público de 14/12 e o post não foram abertos. O texto do post só foi visto quando o autor do Faros o colou, às 22h27.

## 1. Pergunta e escopo

O enunciado `AbcInequalityRationals.Statement`, do pacote `statements_only.tar.gz` de Levent Alpöge, diz a conjectura abc **tal como está no texto de referência escolhido pela seção 5**? A resposta é uma das categorias da seção 6.

Se valer o passo (ii), a pergunta é "o Lean diz a abc clássica, na formulação de Oesterlé e Masser?". Se valer o passo (i), é "o Lean diz a abc sobre os inteiros como o próprio autor a enunciou?". O relatório final diz qual das duas foi respondida.

O Lean garante que uma prova vale para o enunciado formal, não que o enunciado formal é o teorema que o nome promete. A ABC-01 faz só essa segunda pergunta, e só para um enunciado. **O Faros não julga a prova, não comenta a forma de divulgação e não comenta o autor.**

## 2. Fontes, com data de acesso

- **Pacote:** `https://alpo.ge/statements_only.tar.gz`, no site do próprio autor, por link no post do anúncio. Nenhum espelho foi usado.
  - Baixado pelo autor do Faros, no navegador do computador dele (o link baixa o arquivo direto), em **14/12/2026 às 22h15 em Brasília**, hora confirmada por ele.
  - A hora de modificação do arquivo é 15/12/2026, 01:15:00 UTC, e bate com essa hora.
- **SHA-256 do pacote:** `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796` (69.913 bytes), calculado no computador do autor do Faros e de novo no ambiente de trabalho, sobre a cópia.
- **Conteúdo do pacote:**
  - a pasta `statements_only/` com 41 arquivos `.lean`, 7.424 linhas no total;
  - todos os arquivos importam só `Mathlib` e trazem `sorry` no lugar das provas;
  - não há `lean-toolchain`, `lakefile` nem manifesto, então o pacote **não fixa versão de Lean nem de Mathlib**;
  - não há arquivo LICENSE, e nenhum arquivo tem cabeçalho de licença ou aviso de direitos.
- **Arquivo do item:** `statements_only/AbcInequalityRationals.lean`, SHA-256 `3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`, 926 bytes.
- **Página pessoal** `https://alpo.ge/` (cópia de 14/12/2026, 21h48 UTC): o cabeçalho tem o link "pt&rl, anthropic, pbc" para `https://www.anthropic.com/` e o link "junior fellow, harvard sof". Não tem link para o pacote, para provas nem para licença.
- **Reportagens, vistas só como trechos de busca** em 14/12/2026, entre 22h12 e 22h15 em Brasília, sem arquivar:
  - `https://ai-tldr.dev/releases/anthropic-alpoge-abc-vojta-claude-claim/`: diz que o post fala em "a strong form of the abc conjecture over number fields" e dá a URL do pacote. Segundo a auditoria cega, a página também reproduz comentários de notas de leitura de terceiros sobre o pacote; quem escreveu não leu essa parte.
  - `https://letsdatascience.com/news/anthropics-alpoge-claims-claude-assisted-proofs-of-abc-and-v-bac5842a`: data o post da noite de 7 para 8/12/2026 e diz que há só enunciados com `sorry`.
  - `https://aiweekly.co/alerts/anthropics-alpge-claims-claude-aided-abc-vojta-proofs`: diz que o pacote tem 41 arquivos com `sorry` e não fala em "strong form".

  Nenhuma delas é fonte do texto de referência.
- **Post do anúncio (X, 07/12/2026):** a URL e a captura arquivada são registradas na verificação do passo (i). O texto colado pelo autor do Faros às 22h27 não é usado como fonte; a verificação usa a captura.
- **Relatório público de 14/12/2026 e provas oficiais:** os endereços entram na montagem do kit, para a etapa 2. As provas não são baixadas e não vão à etapa 1. Este pré-registro não depende do conteúdo deles.

## 3. Viabilidade (critério fixado no pedido de abertura, 22h10, antes do download)

**Critério:** é viável se o enunciado, mais o fecho das definições de que ele depende que não estão na Mathlib, couber em até 200 linhas de Lean coladas (o valor 200 conta como dentro), sem comentários longos, e se não depender de nenhuma definição que o autor retirou do pacote.

**Medida:**
- O arquivo tem 51 linhas: 29 não vazias e 0 de comentário.
- O fecho fora da Mathlib tem 4 definições, todas no próprio arquivo, mais o `Statement`: `naturalRadical`, `NaturalInequalityAt`, `tower`, `AbcInequality` e `Statement`. São 9 linhas de código de definição.
- O arquivo não importa nenhum outro arquivo do pacote, e nenhum outro arquivo usa esses nomes.
- Fora dessas definições, usa só objetos da Mathlib, por exemplo `Nat.primeFactors` e `Nat.Coprime`.

**Resultado: viável** (51 ≤ 200; nenhuma definição ausente). Por isso não há `VIABILIDADE.md`.

**Compilação, antes do kit, em regra única:**
- Compila-se o arquivo **sem nenhuma edição** contra o último commit da `master` da Mathlib no dia da compilação, com o `lean-toolchain` dele.
- Registram-se o commit e o resultado. A semântica dos nomes da Mathlib usada no kit é a desse commit.
- Se não compilar, isso entra como desvio datado, e o item fica parado até uma decisão tomada por auditoria cega, antes de qualquer voto.

## 4. Item: um só, e por quê

O item `AbcInequalityRationals.Statement` foi fixado pelo nome no pedido de abertura (22h10), antes do download, e portanto antes de qualquer arquivo ser aberto. O pedido o descreve como "o da abc racional".

Os outros dois arquivos com "Abc" no nome, `AbcInequalityFields` e `AbcInequalityRelative`, não foram abertos. A leitura de que tratam de corpos de números é só uma interpretação dos nomes.

Não há amostra porque a pergunta é sobre uma única afirmação nomeada. Os 41 arquivos tratam de problemas diferentes, e uma taxa de fidelidade entre eles não teria interpretação comum.

## 5. Texto de referência (o "original"): regra da fonte, em ordem fixa

A ordem (i) e depois (ii) foi fixada no pedido de abertura (seção 0: sob a suposição de que quem fixou já tinha visto o post e o relatório). A fonte bibliográfica do passo (ii) foi escolhida por quem escreve este texto **depois** de ler o Lean. As salvaguardas estão no fim desta seção.

- **(i) O enunciado do próprio autor:**
  - **O que vale:** um enunciado explícito da abc, isto é, uma desigualdade com quantificadores, **sobre ℤ ou ℚ**, que esteja no próprio texto do post de 07/12/2026 ou em texto do autor que o post apresenta como anúncio ou nota.
  - **O que não vale:** o pacote `statements_only.tar.gz` e qualquer arquivo dele; qualquer arquivo Lean; um nome de resultado (como "abc (over number fields, …)"); e um enunciado só sobre corpos de números, que não se especializa por regra.
  - **Se houver vários** enunciados que valem, vale o primeiro na ordem do texto.
  - **Quem verifica:** um terceiro designado pelo autor do Faros, que declara por escrito não ter lido nenhum arquivo do pacote, o relatório de 14/12 nem discussão sobre a fidelidade do pacote. Ele recebe só este critério e o endereço do post.
  - **Como:** ele faz uma captura da página (arquivo com SHA-256; o web.archive.org pode ser usado além disso) e registra a decisão num desvio datado, antes de montar o kit. A auditoria cega do kit refaz a verificação pela captura.
- **(ii) A forma clássica:** senão, a referência é definida **pelo conteúdo**: a forma ε–κ_ε de Oesterlé e Masser. Para todo ε > 0 existe uma constante κ_ε tal que, para inteiros positivos coprimos a, b, c com a + b = c, vale c ≤ κ_ε · (∏_{p | abc} p)^{1+ε}.
  - A citação literal vem de **A. Granville e T. J. Tucker, "It's As Easy As abc", *Notices of the AMS* 49(10), nov. 2002, p. 1224–1231**, no enunciado rotulado "Oesterlé and Masser's abc-conjecture", na p. 1226 ou 1227. As duas auditorias divergiram sobre a página; ela é conferida na página impressa antes do kit.
  - O PDF é de leitura gratuita, com direitos da AMS: `https://www.ams.org/notices/200210/fea-granville.pdf`.
  - O kit transcreve o enunciado literalmente, com o produto ∏_{p | abc} p como está na fonte (sem a palavra "radical"), e dá a página.

Pelo texto do post colado na conversa (seção 2), espera-se o passo (ii). **Quem decide é a verificação do passo (i).**

**Salvaguardas do passo (ii):**
1. **A referência é o conteúdo, não a obra.** Qualquer fonte confiável que dê a forma ε–κ_ε dá o mesmo texto de referência, a menos de notação. Granville e Tucker é só a fonte da citação. Foi escolhida por ser em inglês (a língua do kit), de leitura gratuita, de autores com publicações em teoria dos números, e por dar o enunciado isolado.
2. **Candidatas que não foram escolhidas como fonte da citação:**
   - Oesterlé (1988), Séminaire Bourbaki, exposé 694, *Astérisque* 161–162: tem leitura gratuita no Numdam, mas está em francês;
   - Masser (1985): sem leitura gratuita conferida;
   - Lang (1990), *Bull. AMS* 23: não foi aberto;
   - Waldschmidt: notas em mais de uma versão.

   A v0.2 dizia que Oesterlé não era de leitura gratuita, o que estava errado.
3. **Conferência às cegas:** a auditoria cega do kit, **sem ver o Lean**, confere que a transcrição é a forma ε–κ_ε descrita acima.
4. **Comparação secundária:** o kit traz também a forma "para todo ε > 0, só finitas triplas coprimas positivas com a + b = c e c > (∏_{p|abc} p)^{1+ε}". Pela seção 6, ela é equivalente à principal. Uma divergência entre as categorias dadas às duas **mede ruído dos leitores**, não sensibilidade à escolha da referência, e é relatada assim. O voto é o da referência principal.

## 6. Categorias, "trivial" e implicação

Estas definições prevalecem sobre qualquer outro documento do Faros, para a ABC-01.

- **Argumento curto:** um texto de **no máximo 15 linhas**, escrito pelo votante, que deduz um enunciado do outro. Pode usar só:
  - as definições dos dois enunciados (com as da Mathlib que o kit traz);
  - fatos elementares: aritmética de inteiros e racionais, propriedades de primos e do mdc, desigualdades com potências reais e escolha de constantes.

  Não pode usar que algum dos enunciados é verdadeiro.
- **Diferença concreta contra uma direção:** um caso, uma hipótese ou uma quantidade apontada que mostra por que um enunciado não se deduz do outro por argumento curto. Por exemplo:
  - uma hipótese que um tem e o outro não;
  - valores de ε, ou triplas, cobertos por um e não pelo outro;
  - uma quantidade que um dá de forma explícita e o outro só afirma existir.
- **Reformulações que contam como FIEL** quando a equivalência sai por argumento curto, mostrado no voto:
  - inteiros contra racionais (mudança de denominador);
  - a + b = c contra a + b + c = 0;
  - positivos contra não nulos (troca de sinal);
  - "coprimos" contra "mdc = 1" contra "dois a dois coprimos" (quando um sai do outro pela equação);
  - "existe κ_ε" contra "só finitas exceções";
  - o produto dos primos distintos escrito de outro jeito.

**Categorias, com o que cada uma exige:**

| Categoria | Lean ⇒ referência | Referência ⇒ Lean |
|---|---|---|
| **FIEL** | argumento curto | argumento curto |
| **MAIS FORTE** | argumento curto | diferença concreta |
| **MAIS FRACO** | diferença concreta | argumento curto |
| **OUTRO PROBLEMA** | diferença concreta | diferença concreta |

Se o votante não consegue dar nem o argumento nem a diferença concreta para uma das direções, a resposta é **"não sei"**: não é voto, e entra um substituto. O relatório diz à parte quantos "não sei" houve e quantos OUTRO PROBLEMA.

**Trivial** (pergunta secundária, descritiva): as hipóteses são vazias, ou a conclusão não tem conteúdo, de modo que o enunciado se decide pelas próprias definições. Respostas: sim, não, não sei. O relatório dá a distribuição completa, e "trivial" não vota.

**O que cada categoria quer dizer, e o que não quer.**
- FIEL: os dois textos afirmam o mesmo.
- MAIS FRACO: o Lean afirma menos, e uma prova dele não basta para a referência.
- MAIS FORTE: o Lean afirma mais, e uma prova dele também prova a referência.
- OUTRO PROBLEMA: nenhum dos dois se deduz do outro por argumento curto.

**Nenhuma categoria diz que o enunciado, a prova ou o anúncio está certo ou errado.** Um resultado decidido, em qualquer direção, quer dizer que os leitores cegos concordaram, não que um especialista concordaria.

## 7. Kit

- **Etapa 1 (o voto), sem internet:** a busca e a navegação ficam desligadas até a resposta que vota (AUDITAR, item 10, no commit `b852da9`). O kit é autossuficiente e traz:
  1. o enunciado e o fecho de definições da seção 3, colados como estão no arquivo, sem as linhas de `set_option`;
  2. a definição e o docstring de cada nome da Mathlib que o enunciado usa, tirados do commit da seção 3, com a atribuição e o aviso da licença Apache-2.0 da Mathlib;
  3. a forma elaborada do `Statement`, com as coerções visíveis (`#print` com `set_option pp.coercions true`);
  4. o texto de referência principal e a forma secundária (seção 5), com a referência completa;
  5. as definições e a tabela da seção 6;
  6. a nota de notação.

  O kit **não traz opinião de ninguém** sobre a correspondência.
- **Escolha dos trechos da Mathlib:** entram todos os nomes da Mathlib que aparecem no fecho e nenhum outro. Na forma elaborada entra o `Statement` inteiro. A auditoria cega do kit confere que nada foi omitido nem acrescentado.
- **Teto do kit inteiro:** até **400 linhas** somando o Lean, os trechos da Mathlib e a forma elaborada; o valor 400 conta como dentro. Acima disso, entra um desvio datado e a viabilidade é reavaliada antes de qualquer voto.
- **Nota de notação:**
  - diz só o que cada símbolo de Lean escreve (por exemplo, que `∏ p ∈ s, f p` é um produto sobre um conjunto finito, ou como se lê uma definição recursiva);
  - não compara o Lean com a referência, não calcula nem estima valores das definições e não usa as palavras das categorias;
  - é **escrita por um terceiro que não leu o relatório**, ou, se escrita por quem montou o kit, conferida linha a linha contra esta regra por uma auditoria cega;
  - é **congelada num desvio datado antes de qualquer voto**.
- **Etapa 2 (só depois do voto):** o relatório público de verificação de 14/12/2026, comentários e notas públicas sobre o pacote e o debate público, com links fixados ou arquivados. Nada da etapa 2 muda o voto.
- **Teste-piloto:** antes de abrir os votos, **dois** leitores leigos que não votam fazem o kit, com no máximo **2 horas** cada.
  - Registram-se o tempo e as dúvidas.
  - O kit só muda em pontos de clareza que não toquem a correspondência, cada mudança conferida pela auditoria cega do kit.
  - Se nenhum dos dois chegar a uma resposta completa no formato da seção 6 (categoria com os dois lados da tabela) dentro do tempo, entra um desvio datado e a viabilidade é reavaliada antes de qualquer voto.
- **Licença e citação** (o Faros não dá parecer jurídico; isto registra a base usada):
  - O pacote não tem licença. O enunciado colado é **quase o arquivo inteiro** do item: 29 das 51 linhas, num pacote de 7.424.
  - **Por que é preciso colar tudo:** a fidelidade depende de cada termo, e um termo omitido pode mudar a categoria.
  - **Base legal:** citação para estudo e crítica, com autor e origem identificados (URL e SHA-256), na medida justificada para o fim a atingir (Lei 9.610/1998, art. 46, III). Se o arquivo for tratado como programa de computador (Lei 9.610, art. 7º, § 1º, remete à lei específica), registra-se a Lei 9.609/1998, art. 6º, II ("citação parcial do programa, para fins didáticos"). Se essa base vale para um estudo de metaciência, e se um arquivo de enunciados é "programa", são pontos discutíveis, e isso fica declarado. Registra-se também a Lei 9.610, art. 8º, I (conceitos matemáticos como tais não são protegidos).
  - **Pedido de retirada:** se o autor do anúncio pedir, o kit passa a dar só o link e os hashes, por desvio.
  - O pacote em si não vai para o repositório.
  - O texto de referência é citação curta (menos de 50 palavras, conferido na transcrição), com referência, e direitos da AMS.
  - Os trechos da Mathlib vão com o aviso Apache-2.0.
  - Nada disso fica sob a CC BY 4.0 dos documentos do Faros, e o kit marca isso.
- **Recibo:** igual ao dos outros kits (AUDITAR, item 8).
- **Montagem e publicação:** o kit não é montado junto com este pré-registro e não vai ao site antes da auditoria cega do kit. **Ao menos uma auditoria do kit é feita por uma pessoa, ou por um modelo de outra família que não Claude.**

## 8. Votos, validade, quórum e prazo

- **A afirmação:** "o enunciado `AbcInequalityRationals.Statement` do pacote de SHA-256 `8320c39d…6796` diz a abc do texto de referência da seção 5". Ela usa o campo `fidelidade` e o tipo `leitura_fidelidade` (PROTOCOLO, "Leituras de fidelidade", commit `b852da9`): um voto não sobe nível, V2 só com quórum, nunca V1 nem V3. `ja_resolvido` é registrado como `nao_sei`, porque não há etapa 1b.
- **Voto:** **confirma** = FIEL; **refuta** = MAIS FRACO, MAIS FORTE ou OUTRO PROBLEMA. Cada voto traz, para as duas direções, o que a tabela da seção 6 exige.
- **Validade, por checklist só de forma:**
  - cada elemento exigido pela tabela está presente para as duas direções;
  - cada argumento curto tem no máximo 15 linhas;
  - a categoria é uma das quatro;
  - valem as condições de leitura cega.

  **A correção matemática dos argumentos não decide a validade.** Quem confere o checklist é um auditor cego designado para cada voto, que não é o autor do Faros nem agente operado por ele. Esse mesmo auditor anota à parte, sem efeito no voto, se os argumentos lhe parecem corretos.
- **Publicação:** todos os votos, inclusive os invalidados (com o motivo) e os "não sei", são publicados.
- **Ordem e sequência:**
  1. Os votos entram pela ordem do carimbo de hora do site do Faros no recebimento da entrega.
  2. Contam os 3 primeiros votos válidos. Se os 3 dizem o mesmo (confirma ou refuta), e a regra de família abaixo for cumprida, o item está decidido.
  3. Se houver divergência, contam mais 2 (até 5 válidos). Com 5, 4 iguais decidem, com a mesma regra de família. Com 4 votos, nada se decide.
  4. Com 5 válidos sem decisão, o item fica **contestado** e conta como sem quórum.
  5. Votos válidos além do quinto são publicados e não contam.
- **Família de modelo:** cada voto registra o assistente e o modelo. Um conjunto que decidiria só decide se **ao menos um dos votos concordantes foi feito com um modelo de outra família que não Claude**. Se não houver, colhe-se o próximo voto válido até completar 5. Com 5 votos e nenhum concordante de outra família, o item fica **sem quórum**. O relatório dá os votos separados por família.
- **Categoria e manchete:** a concordância que decide é a do voto. Num item refutado, a manchete traz a direção:
  - se as categorias dos votos concordantes forem iguais, é essa categoria;
  - se divergirem, "não FIEL; direção não decidida", com a categoria de cada voto.
- **Quem vota:** qualquer pessoa, pelo site do Faros, uma vez só, como nos outros kits (a verificação de identidade é a mesma deles, com o mesmo limite declarado de contas falsas). Não votam o autor do Faros, agentes operados por ele, o terceiro do passo (i), o autor do anúncio nem seus coautores.
- **Quem não conta como cego:** valem as condições do PROTOCOLO e do AUDITAR (itens 5, 6, 8 e 10, commit `b852da9`). Também não conta quem declara ter lido, antes de votar, o relatório público de 14/12/2026, comentários ou notas públicas sobre a fidelidade de qualquer enunciado do pacote, ou discussão pública sobre isso. Isso é perguntado no fim da conversa. Um voto não cego é publicado, não conta e não ocupa vaga.
- **Prazo:** até **23h59 de 31/03/2027, horário de Brasília**, pelo carimbo de hora do site do Faros no recebimento da entrega. Uma entrega recebida às 23h59 conta; uma recebida às 00h00 de 01/04/2027 não conta. Sem decisão até lá, o item fica **sem quórum**.

## 9. Declaração de conflito

- **Uso do Claude:** o Faros usa o Claude, da Anthropic, para montar e auditar seus estudos. Este pré-registro foi escrito com o Claude, e **as três auditorias cegas do desenho também foram feitas com o Claude**.
- **Relação com a Anthropic:** a relação declarada do Faros com a Anthropic é só de usuário do Claude. O autor do Faros confirma isso por escrito antes do kit; se houver outra, ela é registrada aqui por desvio.
- **Afiliação do autor do anúncio:** pela página pessoal dele (seção 2), o autor do anúncio tem ligação com a Anthropic.

Por isso:
- os votos são de pessoas, cegos, e o quórum exige ao menos um voto de outra família de modelo (seção 8);
- ao menos uma auditoria do kit, e a auditoria cega do relatório final, são feitas por pessoa ou por outra família de modelo;
- o autor do Faros e agentes operados por ele não votam nem validam votos.

## 10. Precedência, borda e ambiguidade

Este pré-registro é fixado na `main` depois de 11/12/2026, então vale a regra do PROTOCOLO ("borda, precedência e ambiguidade"):

- **Borda:** os limites (200 e 400 linhas, 15 linhas, 2 horas, prazo) contam o valor exato como dentro, conforme cada seção.
- **Precedência:** onde este texto divergir do PROTOCOLO, do AUDITAR ou de uma entrada `entries/ABC-01.yaml` futura, **vale este pré-registro**, para a ABC-01.
- **Ambiguidade:** uma ambiguidade descoberta depois do resultado não é decidida para resolver a pergunta.

Qualquer mudança entra numa seção "Desvios registrados", datada, sem apagar o texto acima.

## 11. O que o resultado NÃO diz

- Nada sobre a prova: nem se existe, nem se está certa.
- Nada sobre os outros 40 enunciados do pacote.
- Nada sobre o autor, sobre o anúncio como um todo ou sobre a forma de divulgação.
- Nenhuma categoria diz que o enunciado está errado como matemática (seção 6).
- O resultado vale para o texto de referência da seção 5.
- Mede leitores com assistente de IA, em geral sem especialização. Um resultado decidido, FIEL ou não fiel, quer dizer que os leitores cegos concordaram, não que um especialista concordaria.

## 12. Ordem

1. Este pré-registro passa por auditoria cega antes de ir para a `main`.
2. Declaração escrita e datada do autor do Faros: o que viu antes das 22h10 e qual é a relação do Faros com a Anthropic (seções 0 e 9).
3. Verificação do passo (i) pelo terceiro, com a captura (seção 5).
4. Compilação (seção 3) e conferência da página de Granville e Tucker (seção 5).
5. Montagem do kit, com a nota de notação congelada num desvio, e auditoria cega do kit (seções 5 e 7).
6. Teste-piloto (seção 7).
7. Votos.

## 13. Versões

- **v0.1** (14/12/2026): reprovada com 7 bloqueantes.
- **v0.2** (14/12/2026): reprovada com 4 bloqueantes:
  - B1: não estava definido quem valida os votos;
  - B2: a regra do passo (i) estava mal definida (pacote, corpos de números, vários enunciados);
  - B3: o ônus era assimétrico e favorecia "refuta";
  - B4: não estava declarado o que o autor do Faros tinha visto.
- **v0.3:** corrige os 4 e aplica as ressalvas R1 a R13 da rodada 2. O relatório está em `AUDITORIA-desenho.md`.

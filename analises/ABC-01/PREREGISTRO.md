# ABC-01: pré-registro v0.4

**Estado:** escrito em 14/12/2026, à noite (horário de Brasília), antes de montar qualquer kit e antes de qualquer voto. As versões v0.1, v0.2 e v0.3 foram reprovadas por auditorias cegas; esta v0.4 aplica as correções (seção 13 e `AUDITORIA-desenho.md`) e passa por uma 4ª rodada, exceção declarada ao máximo de 3.

## 0. Quem viu o quê, e quando

**O autor do Faros (pessoa), que escreveu o pedido de abertura às 22h10 de 14/12/2026 em Brasília:**
- O pedido cita o prefixo do hash e uma frase do relatório público de 14/12/2026 sobre as provas. Então o autor do Faros teve contato com esse relatório, ou com uma descrição dele, antes de fixar a regra da fonte e o critério de viabilidade.
- Ele baixou o pacote pelo link do post do anúncio às 22h15 (o site faz o download automático) e colou o texto do post na conversa às 22h27.
- **Declaração escrita dele, de 14/12/2026, 22h41 em Brasília:** "Eu só baixei o pacote (o site fez o download automático) e não abri nem li nenhum arquivo dele".
- Não há declaração dele sobre quando viu o post pela primeira vez nem sobre discussões públicas. Para esses pontos vale a **suposição conservadora** de que ele viu o post, o relatório e discussão pública antes das 22h10. Ela não alcança o conteúdo dos arquivos do pacote, que ele declara não ter lido. Por isso:
  - a nota de notação do kit é escrita ou conferida por um terceiro cego (seção 7);
  - ele não vota nem valida votos (seção 8).

**Quem escreveu este texto (o assistente Claude, operado pelo autor do Faros), nesta ordem (horários aproximados, em Brasília, com diferença de poucos minutos):**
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
6. O relatório público de 14/12 e o post não foram abertos. O texto do post só foi visto quando o autor do Faros o colou, às 22h27; a captura arquivada (seção 2) não foi aberta por quem escreveu.

## 1. Pergunta e escopo

O enunciado `AbcInequalityRationals.Statement`, do pacote `statements_only.tar.gz` de Levent Alpöge, diz a conjectura abc **tal como está no texto de referência escolhido pela seção 5**? A resposta é uma das categorias da seção 6.

A verificação do passo (i), em 14/12/2026 (seção 5.3), deu o passo (ii). A pergunta é, então: "o Lean diz a abc clássica, na formulação de Oesterlé e Masser?".

O Lean garante que uma prova vale para o enunciado formal, não que o enunciado formal é o teorema que o nome promete. A ABC-01 faz só essa segunda pergunta, e só para um enunciado. **O Faros não julga a prova, não comenta a forma de divulgação e não comenta o autor.**

## 2. Fontes, com data de acesso

- **Pacote:** `https://alpo.ge/statements_only.tar.gz`, no site do próprio autor, por link no post do anúncio. Nenhum espelho foi usado.
  - Baixado pelo autor do Faros, no navegador do computador dele (o link baixa o arquivo direto), em **14/12/2026 às 22h15 em Brasília**, hora confirmada por ele.
  - A hora de modificação do arquivo é 15/12/2026, 01:15:00 UTC, e bate com essa hora.
- **SHA-256 do pacote:** `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796` (69.913 bytes), calculado no computador do autor do Faros e de novo no ambiente de trabalho, sobre a cópia.
- **Conteúdo do pacote:**
  - a pasta `statements_only/` com 41 arquivos `.lean`, 7.424 linhas no total;
  - todos os arquivos importam só `Mathlib` (varredura); que todos trazem `sorry` no lugar das provas vem do pedido de abertura e das reportagens;
  - não há `lean-toolchain`, `lakefile` nem manifesto, então o pacote **não fixa versão de Lean nem de Mathlib**;
  - não há arquivo LICENSE, e nenhum arquivo tem cabeçalho de licença ou aviso de direitos.
- **Arquivo do item:** `statements_only/AbcInequalityRationals.lean`, SHA-256 `3272d992967acfe7799c9d401e6b77ae1fe6ff5dc43827cfd61ddfb9d7e8f1af`, 926 bytes.
- **Página pessoal** `https://alpo.ge/` (cópia de 14/12/2026, 21h48 UTC): o cabeçalho tem o link "pt&rl, anthropic, pbc" para `https://www.anthropic.com/` e o link "junior fellow, harvard sof". Não tem link para o pacote, para provas nem para licença.
- **Reportagens, vistas só como trechos de busca** em 14/12/2026, entre 22h12 e 22h15 em Brasília, sem arquivar:
  - `https://ai-tldr.dev/releases/anthropic-alpoge-abc-vojta-claude-claim/`: diz que o post fala em "a strong form of the abc conjecture over number fields" e dá a URL do pacote. Segundo a auditoria cega, a página também reproduz comentários de notas de leitura de terceiros sobre o pacote; quem escreveu não leu essa parte.
  - `https://letsdatascience.com/news/anthropics-alpoge-claims-claude-assisted-proofs-of-abc-and-v-bac5842a`: data o post da noite de 7 para 8/12/2026 e diz que há só enunciados com `sorry`.
  - `https://aiweekly.co/alerts/anthropics-alpge-claims-claude-aided-abc-vojta-proofs`: diz que o pacote tem 41 arquivos com `sorry` e não fala em "strong form".

  Nenhuma delas é fonte do texto de referência.
- **Post do anúncio:** `https://x.com/__alpoge__/status/2130080183470411888`, identificado pela URL (a data é 07/12 ou 08/12, conforme o fuso). Captura arquivada `https://archive.ph/4ApEK`, salva em 15/12/2026 às 01:35:47 UTC por Leonardo, autor do Faros, na verificação do passo (i) (seção 5). O texto colado na conversa às 22h27 não é usado como fonte.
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

O item `AbcInequalityRationals.Statement` foi fixado pelo nome no pedido de abertura (22h10), antes do download, e portanto antes de qualquer arquivo ser aberto. O pedido o descreve como "o da abc racional". O nome veio do conhecimento prévio do autor do Faros sobre o anúncio e o relatório (seção 0). A escolha pode ter sido feita conhecendo o que se diz publicamente sobre o item; isso não muda a resposta sobre ele, mas é declarado.

Dos outros dois arquivos com "Abc" no nome, `AbcInequalityFields` e `AbcInequalityRelative`, só as 5 linhas de cabeçalho do primeiro foram vistas (seção 0). A leitura de que tratam de corpos de números é só uma interpretação dos nomes.

Não há amostra porque a pergunta é sobre uma única afirmação nomeada. Os 41 arquivos tratam de problemas diferentes, e uma taxa de fidelidade entre eles não teria interpretação comum.

## 5. Texto de referência (o "original"): regra da fonte

### 5.1 A regra original, escrita antes de qualquer leitura

A regra da referência foi escrita pelo autor do Faros no pedido de abertura do estudo, em 14/12/2026 às 22h10 em Brasília. Isso foi antes do download (22h15), antes de qualquer arquivo do pacote ser lido (22h18, por quem escreve este texto; o autor do Faros declara não ter lido nenhum) e antes de o texto do post ser visto por quem escreve (22h27). O texto literal é:

> "(i) o enunciado da abc no próprio anúncio/nota do autor, se ele der um; (ii) uma formulação clássica citável e de acesso aberto (ex.: Oesterlé/Masser 1985 citado num survey aberto de autor reconhecido)"

Ressalva da seção 0: o autor do Faros pode ter visto o post e o relatório antes de escrever esta regra, mas declara não ter lido nenhum arquivo do pacote.

### 5.2 O que foi reescrito depois, e por quê

Os critérios detalhados das seções 5.3 e 5.4 foram escritos por quem escreve este texto nas versões v0.1 a v0.4, **depois** de ler o arquivo do item (22h18). Os da v0.3 e v0.4 foram escritos também depois de ver o texto do post (22h27). São eles:
- só vale enunciado explícito, com quantificadores, sobre ℤ ou ℚ;
- o pacote fica excluído;
- um nome de resultado não conta;
- com vários enunciados, vale o primeiro;
- no passo (ii), o conteúdo é a forma ε–κ_ε, e a fonte da citação é Granville e Tucker.

**A regra original leva ao mesmo resultado, e por isso a escolha não depende da reescrita:**
- **Passo (i) original** ("o enunciado da abc no próprio anúncio/nota do autor, se ele der um"):
  - A verificação do anúncio (seção 5.3) achou só uma lista de nomes de resultados, sem nenhuma desigualdade escrita. Então o anúncio não "dá um enunciado" da abc, em nenhuma leitura da regra original, e as exclusões acrescentadas depois (ℤ ou ℚ, o primeiro, nomes de resultado) não chegam a ser usadas.
  - A exclusão do pacote se justifica sem olhar o conteúdo do item: tomar como referência o próprio objeto que se compara seria circular, e então a pergunta não teria conteúdo.
  - Como o anúncio não traz enunciado explícito, também não há enunciado do autor sobre corpos de números a especializar para ℚ como comparação secundária. Isso fica registrado.
- **Passo (ii) original** ("uma formulação clássica citável e de acesso aberto (ex.: Oesterlé/Masser 1985 citado num survey aberto de autor reconhecido)"):
  - O exemplo da própria regra já é a formulação de Oesterlé e Masser num survey aberto de autor reconhecido. A forma clássica de Oesterlé e Masser é a forma ε–κ_ε da seção 5.4.
  - Granville e Tucker (2002) é um survey de leitura gratuita, de autores reconhecidos em teoria dos números, que a enuncia com esse nome. Qualquer survey que cumpra o exemplo da regra dá o mesmo conteúdo, a menos de notação. A escolha da obra só muda a fonte da citação, não a referência.
  - A regra original não permite escolher uma forma "forte" ou efetiva, porque pede "formulação clássica".

### 5.3 Passo (i): verificação feita

- **O que vale:** um enunciado explícito da abc, isto é, uma desigualdade com quantificadores, sobre ℤ ou ℚ, no próprio texto do post ou em texto do autor que o post apresenta como anúncio ou nota.
- **O que não vale:** o pacote e qualquer arquivo dele, ou qualquer arquivo Lean (seção 5.2); um nome de resultado; um enunciado só sobre corpos de números, que esta regra não especializa. Com vários enunciados que valem, vale o primeiro na ordem do texto.
- **Verificação (14/12/2026, 22h41 em Brasília):**
  - Feita por Leonardo, autor do Faros, que declara por escrito não ter aberto nem lido nenhum arquivo do pacote.
  - Ele não é cego quanto ao relatório e a discussões (seção 0). A v0.3 exigia isso também; a v0.4 não exige, porque a decisão é só se o post contém uma desigualdade escrita, um fato que se confere na captura arquivada.
  - Captura: `https://archive.ph/4ApEK` (de `https://x.com/__alpoge__/status/2130080183470411888`, salva em 15/12/2026 às 01:35:47 UTC).
  - **Resultado: não há desigualdade escrita com quantificadores. Vale o passo (ii).**
- **Conferências que ficam:**
  - A auditoria cega do kit refaz a verificação pela captura, inclusive as respostas do autor no mesmo fio e as notas ligadas no post, se a captura as mostrar.
  - Na montagem do kit, registra-se o SHA-256 de uma cópia salva da captura.
  - O autor do Faros declara, antes do kit, não ter relação pessoal ou profissional com o autor do anúncio.

### 5.4 Passo (ii): a referência

A referência é definida **pelo conteúdo**: a forma ε–κ_ε de Oesterlé e Masser. Para todo ε > 0 existe uma constante κ_ε tal que, para inteiros positivos coprimos a, b, c com a + b = c, vale c ≤ κ_ε · (∏_{p | abc} p)^{1+ε}.

- A citação literal vem de **A. Granville e T. J. Tucker, "It's As Easy As abc", *Notices of the AMS* 49(10), nov. 2002, p. 1224–1231**, no enunciado rotulado "Oesterlé and Masser's abc-conjecture", na p. 1226 ou 1227. As auditorias divergiram sobre a página; ela é conferida na página impressa antes do kit.
- O PDF é de leitura gratuita, com direitos da AMS: `https://www.ams.org/notices/200210/fea-granville.pdf`.
- O kit transcreve o enunciado literalmente, com o produto ∏_{p | abc} p como está na fonte (sem a palavra "radical"), e dá a página.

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
- **Diferença concreta contra uma direção:** uma **testemunha específica**, nomeada no voto, que mostra por que um enunciado não se deduz do outro por argumento curto, **com a direção que ela bloqueia**. A testemunha pode ser:
  - uma hipótese que um enunciado tem e o outro não;
  - um valor de ε, ou uma tripla, coberto por um e não pelo outro;
  - uma quantidade que um dá de forma explícita e o outro só afirma existir.

  Duas restrições:
  - **Não é diferença concreta** uma diferença que consista só numa das reformulações listadas logo abaixo como FIEL. Uma diferença assim, pelas definições desta seção, não leva a categoria nenhuma diferente de FIEL.
  - "Explícito contra existencial" só pode ser usado contra a direção "existencial ⇒ explícito", nunca contra a direção contrária.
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
- MAIS FRACO: a referência implica o Lean por argumento curto, e o Lean não implica a referência por argumento curto.
- MAIS FORTE: o Lean implica a referência por argumento curto, e a referência não implica o Lean por argumento curto.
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
- **Validade, por regra fixa.** Um voto só vale se cumprir todas estas condições:
  1. cada elemento exigido pela tabela da seção 6 está presente para as duas direções;
  2. cada argumento curto tem no máximo 15 linhas;
  3. a categoria é uma das quatro;
  4. cada diferença concreta nomeia uma testemunha e a direção que ela bloqueia, e respeita as duas restrições da seção 6. Em especial, **não vale a diferença que consista só numa das reformulações que a seção 6 lista como FIEL**: o voto só conta se a diferença apontada levar, pelas definições da seção 6, a uma categoria diferente de FIEL;
  5. **a justificativa não contradiz a categoria marcada.** Por exemplo, um voto MAIS FORTE cuja única diferença é uma reformulação FIEL, ou um voto FIEL que aponta uma diferença concreta válida.
  6. valem as condições de leitura cega.

  O voto que falha em qualquer item é **anulado pelo registrador**, que só aplica esta regra fixa, e é publicado com o motivo.

  O registrador é um auditor cego designado para cada voto, que não é o autor do Faros nem agente operado por ele. A designação é feita antes da abertura dos votos, por uma lista registrada num desvio datado. O registrador não lê o relatório público nem discussões sobre a fidelidade do pacote antes de terminar a conferência.

  **A correção matemática dos argumentos não decide a validade**, fora o que os itens 4 e 5 dizem. O registrador anota à parte, sem efeito no voto, se os argumentos lhe parecem corretos.
- **Publicação:** todos os votos, inclusive os invalidados (com o motivo) e os "não sei", são publicados.
- **Ordem e sequência:**
  1. Os votos entram pela ordem do carimbo de hora do site do Faros no recebimento da entrega.
  2. Contam os 3 primeiros votos válidos. Se os 3 dizem o mesmo (confirma ou refuta), e a regra de família abaixo for cumprida, o item está decidido.
  3. Se houver divergência, contam mais 2 (até 5 válidos). Com 5, ao menos 4 iguais decidem, com a mesma regra de família. Com 4 votos, nada se decide.
  4. Com 5 válidos sem decisão, o item fica **contestado** e conta como sem quórum.
  5. Votos válidos além do quinto são publicados e não contam.
- **Família de modelo:** cada voto registra o assistente, o modelo e a data de corte declarada do modelo; a família é autodeclarada, e esse limite fica declarado. Um voto feito sem assistente conta como de outra família que não Claude. Votos de modelos com data de corte declarada depois de 07/12/2026 são publicados e relatados à parte, e não contam. Um conjunto que decidiria só decide se **ao menos um dos votos concordantes foi feito com um modelo de outra família que não Claude**. Se não houver, colhe-se o próximo voto válido até completar 5. Com 5 votos e nenhum concordante de outra família, o item fica **sem quórum**. O relatório dá os votos separados por família.
- **Categoria e manchete:** a concordância que decide é a do voto. Em tudo o que for público, o resultado é escrito "FIEL" ou "não FIEL (categoria)", nunca "refutado" sozinho. Num item não fiel, a manchete traz a direção:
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
- **Ambiguidade:** uma ambiguidade descoberta depois do resultado não é decidida para resolver a pergunta. O item fica **"sem decisão por ambiguidade"**; os votos e a ambiguidade são publicados, e o item conta como sem quórum.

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
2. Declaração escrita e datada do autor do Faros: quando viu o post e as discussões, qual é a relação do Faros com a Anthropic e se ele tem relação com o autor do anúncio (seções 0, 5.3 e 9). A declaração sobre os arquivos do pacote já foi feita (seção 0).
3. **Feito em 14/12/2026:** verificação do passo (i), com a captura (seção 5.3). Falta registrar o SHA-256 de uma cópia salva da captura.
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
- **v0.3** (14/12/2026): corrige os 4 e aplica as ressalvas R1 a R13 da rodada 2. Foi reprovada com 2 bloqueantes:
  - B1: a regra da referência foi reescrita depois da leitura do Lean e do post, sem declaração;
  - B2: a validade só de forma deixava contar uma diferença que a seção 6 classifica como FIEL.
- **v0.4** (14/12/2026):
  - B1: cita literalmente a regra original e declara o que foi reescrito depois, e por quem. Mostra que a regra original leva ao mesmo resultado (seção 5.2). Registra a verificação do passo (i) feita por Leonardo, que declara não ter lido o pacote.
  - B2: só vale a diferença que leve a uma categoria diferente de FIEL pelas definições da seção 6, com testemunha e direção. O voto cuja justificativa contradiz a categoria é anulado pelo registrador, por regra fixa (seção 8).
  - Aplica também as ressalvas R2, R4, R5, R6, R7 (em parte) e R12 da rodada 3.
  - Passa por uma 4ª rodada, exceção declarada ao máximo de 3. O relatório está em `AUDITORIA-desenho.md`.

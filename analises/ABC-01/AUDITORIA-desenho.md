# ABC-01: auditorias cegas do desenho

Os auditores são agentes sem contexto (Claude, Anthropic), operados pelo autor do Faros, e não votam. Cada um recebe só o `PREREGISTRO.md` (copiado para uma pasta à parte) e um pedido fixo: atacar o desenho, em especial a escolha do texto de referência depois de ver o enunciado, o tamanho do kit para leigos, a licença e a linguagem que julgue a prova ou o autor. Formato fixo da resposta: bloqueantes, ressalvas, o que foi conferido, uma linha `BLOQUEANTES:` e uma linha `VEREDITO:`.

O próprio auditor declarou o conflito: ele também é um modelo Claude (ver R1). Pode buscar na web só para conferir citações bibliográficas.

## Rodada 1 (14/12/2026, perto das 22h20 em Brasília, sobre a v0.1): reprovado

Fatos e contas conferidos:
- 29/7.424 ≈ 0,4%;
- 51 ≤ 200;
- a conversão de 01:15 UTC para 22h15 em Brasília;
- a citação de Granville e Tucker (título, autores, *Notices* 49(10), nov. 2002, p. 1224–1231, rótulo "Oesterlé and Masser's abc-conjecture"; p. 1227 na leitura mais cuidadosa; o artigo não usa a palavra "radical");
- Lei 9.610/1998, art. 46, III, e art. 8º, I;
- Lei 9.609/1998, art. 6º, II.

Não conferidos, por falta de fonte no texto: o post, o relatório, as reportagens, a afiliação e o conteúdo do pacote.

**Bloqueantes, e o que a v0.2 fez com cada um:**
- **B1. A declaração de cegueira contradizia o texto:** o texto descrevia o relatório e as reportagens. **Feito:** o "Estado" passou a dizer com exatidão o que foi visto (o Lean, os nomes dos arquivos, os trechos de busca com data) e o que não foi (o relatório e o post). Saiu a descrição do conteúdo do relatório. Ficou dito que a impressão de quem leu o Lean não foi registrada e não vota.
- **B2. O passo (i) mudava a pergunta.** **Feito pela opção (b):** a pergunta agora é condicional à regra (seção 1), e o relatório diz qual delas foi respondida. A verificação do post é feita por uma pessoa que declara não ter lido o pacote, com o post arquivado, num desvio datado antes do kit, e refeita pela auditoria cega do kit. A nota sobre MAIS FORTE passou a falar em "texto de referência".
- **B3. A obra do passo (ii) foi escolhida sem salvaguarda.** **Feito:**
  - candidatas consideradas e por que cada uma ficou de fora (Masser 1985, Oesterlé 1988, Lang 1990, Waldschmidt);
  - critério escrito que elege Granville e Tucker;
  - conferência do critério pela auditoria cega do kit, sem ver o Lean;
  - comparação secundária obrigatória com a forma de finitas exceções, relatada à parte (o voto é o da referência principal).
- **B4. As categorias não eram operacionais.** **Feito:** "implica" passou a ser um argumento curto, escrito pelo votante, com os fatos permitidos listados. "Não o contrário" passou a ser uma diferença concreta apontada. Foram listadas as reformulações que contam como FIEL. O voto exige os argumentos.
- **B5. Kit sem internet, sem a semântica da Mathlib e sem compilação.** **Feito:** compilação contra um commit fixado da Mathlib antes do kit, com desvio se não compilar. O kit traz a definição e o docstring de cada nome da Mathlib usado e a forma elaborada com as coerções. Saiu a contradição entre as seções 3 e 7.
- **B6. Quórum e prazo ambíguos.** **Feito:**
  - sequência completa (3, depois até 5);
  - a concordância é no voto, e a categoria é relatada voto a voto;
  - "não sei" não ocupa vaga;
  - quem vota e quem não conta como cego;
  - prazo até 23h59 de 31/03/2027, horário de Brasília, pela hora da resposta que vota.
- **B7. Afirmações factuais sem fonte.** **Feito:** a afiliação vem da página pessoal do autor (link "anthropic, pbc"). As reportagens estão com URL e data. O prefixo do hash é atribuído ao pedido de abertura. O post e o relatório não são usados como fonte, e seus endereços serão registrados quando forem usados.

**Ressalvas, e o que a v0.2 fez:**
- **R1 (conflito):** **feito.** O quórum exige ao menos um voto concordante de outra família de modelo, os votos são relatados por família, e ao menos uma auditoria do kit é feita por pessoa ou por outra família.
- **R2 (licença):** **feito.** Entraram a Lei 9.609, art. 6º, II, e a Lei 9.610, art. 8º, I. O texto diz com franqueza que o trecho é quase o arquivo inteiro, registra a jurisdição dos EUA, troca "acesso aberto" por "leitura gratuita, © AMS" e prevê o caso de pedido de retirada.
- **R3 (linguagem):** **feito.** Há um parágrafo simétrico sobre o que cada categoria quer dizer e o que não quer. Saiu "o nome promete outra coisa".
- **R4 (hora do download):** **feito.** O texto diz que a hora de modificação não prova a hora do download, e a confirmação pelo histórico do navegador vem antes do kit.
- **R5 (página e termo "radical"):** **feito.** O texto fala em "produto sobre os primos que dividem abc", e a página 1227 fica a conferir na página impressa.
- **R6 (frase truncada no §4):** **feito.** A regra do item passou a usar só os nomes dos arquivos.
- **R7 (dependência de outros documentos):** **feito.** Este texto prevalece, e o PROTOCOLO e o AUDITAR ficam fixados no commit `b852da9`.
- **R8 (nota de notação):** **feito.** O texto da nota é congelado num desvio antes dos votos, com o que ela pode e não pode dizer.
- **R9 ("trivial"):** **feito.** O relatório dá a distribuição completa.
- **R10 (dificuldade para leigos):** **feito.** Há um teste-piloto com um leitor que não vota.

## Rodada 2 (14/12/2026, perto das 22h35 em Brasília, sobre a v0.2, auditor novo sem contexto): reprovado

Conferido pelo auditor:
- Granville e Tucker: a obra, o rótulo, a forma ε–κ_ε e ∏ p | abc; a página saiu como 1226 pela extração do texto;
- Lang (*Bull. AMS* 23(1), 1990);
- Oesterlé (1988), Séminaire Bourbaki 694, no Numdam, com PDF gratuito;
- Lei 9.609/98, art. 6º, II, e Lei 9.610/98, art. 7º, § 1º, art. 8º, I, e art. 46, III;
- a cópia do alpo.ge;
- as três reportagens.

Não conferido: os hashes, o Lean, o post e o relatório.

**Bloqueantes, e o que a v0.3 fez:**
- **B1. Não estava definido quem valida um voto.** **Feito:**
  - a validade é um checklist só de forma (elementos presentes, no máximo 15 linhas, categoria, cegueira);
  - um auditor cego designado, que não é o autor do Faros, confere o checklist;
  - a correção matemática é anotada à parte, sem efeito no voto;
  - todos os votos são publicados, inclusive os invalidados;
  - a ordem é a do carimbo do site.
- **B2. A regra do passo (i) estava mal definida.** **Feito:** o pacote e qualquer arquivo Lean ficam excluídos; só vale um enunciado sobre ℤ ou ℚ; um enunciado só sobre corpo de números não vale; com vários, vale o primeiro na ordem do texto; o verificador é um terceiro que declara não ter lido o pacote, o relatório nem discussões; a captura com SHA-256 é o padrão.
- **B3. O ônus era assimétrico.** **Feito:** uma tabela exige argumento curto ou diferença concreta para cada direção; OUTRO PROBLEMA exige diferença concreta nas duas; quem não consegue dar uma direção responde "não sei", que não é voto; o relatório conta "não sei" e OUTRO PROBLEMA à parte.
- **B4. Não estava declarado o que o autor do Faros tinha visto.** **Feito:** nova seção 0. Até uma declaração datada dele em contrário, supõe-se que ele viu o post, o relatório e discussões antes de fixar a regra. Por isso o passo (i) e a nota de notação ficam com terceiros cegos, e ele não vota nem valida votos.

**Ressalvas, e o que a v0.3 fez:**
- **R1 (página):** **feito.** O texto diz "p. 1226 ou 1227", a conferir na página impressa, com ∏ p | abc sem "radical".
- **R2 (Oesterlé e critério circular):** **feito.** A referência passou a ser definida pelo conteúdo (a forma ε–κ_ε), e a obra é só a fonte da citação. Corrigido o motivo dado para Oesterlé (gratuito no Numdam, mas em francês). Ficou dito que a forma secundária é equivalente, e que uma divergência entre as duas mede ruído.
- **R3 (reportagens):** **feito.** O texto diz o que cada página contém pelos trechos vistos. A cegueira passou a excluir quem leu discussão sobre a fidelidade de qualquer enunciado do pacote.
- **R4 (afiliação):** **feito.** Os links da página pessoal são citados literalmente. Saiu "provavelmente nos EUA".
- **R5 (o que foi visto):** **feito.** A seção 0 dá a ordem e os horários, inclusive a cópia em cache do alpo.ge e a abertura de Granville e Tucker depois do Lean.
- **R6 (mecânica do quórum):** **feito.** Carimbo do site; 5 primeiros válidos; nada se decide com 4; sem voto de outra família com 5 votos, sem quórum; voto não cego não ocupa vaga; um voto por pessoa; prazo pelo carimbo do site.
- **R7 (direção da manchete):** **feito.** A manchete traz a direção, e "não FIEL; direção não decidida" quando as categorias divergem. A frase simétrica está na seção 11.
- **R8 (tamanho do kit):** **feito.** Teto de 400 linhas para o kit inteiro; a regra dos trechos da Mathlib é conferida às cegas; o piloto tem 2 leitores, até 2 horas cada, com critério de parada.
- **R9 (compilação):** **feito.** Regra única: a `master` do dia, sem edição, e a semântica fica a do commit.
- **R10 (licença):** **feito.** O texto justifica por que é preciso colar o arquivo, registra o art. 7º, § 1º, e o caráter discutível da base do art. 6º, II, põe o aviso Apache-2.0 nos trechos da Mathlib e fala em "direitos da AMS".
- **R11 (conflito):** **feito.** O texto declara que as auditorias do desenho foram feitas com Claude, exige auditoria por pessoa ou por outra família no kit e no relatório final, e diz que a relação do Faros com a Anthropic é declarada pelo autor do Faros antes do kit.
- **R12 (escolha do item):** **feito.** O item foi fixado pelo nome no pedido de abertura, antes do download. Ler "Relative" como corpo de números é declarado como interpretação.
- **R13 (verificador do passo (i)):** **feito.** O verificador também não pode ter lido o relatório nem discussões. Quem o designa é o autor do Faros. A captura com SHA-256 é o padrão.

## Rodada 3 (14/12/2026, perto das 22h45 em Brasília, sobre a v0.3, auditor novo sem contexto): reprovado

Esta foi a última das 3 rodadas permitidas nesta sessão. **A v0.3 não está aprovada e não vale como pré-registro.** Ela fica no branch `proposta/abc01-v0.3`, fora da `main` (um push na `main` republica o site).

Conferido pelo auditor:
- Granville e Tucker (p. 1227, segundo a ferramenta dele);
- Lei 9.610/98, art. 7º, § 1º, art. 8º, I, e art. 46, III;
- Lei 9.609/98, art. 6º, II;
- Oesterlé (1988) no Numdam;
- Lang (1990);
- a cópia do alpo.ge;
- as três reportagens;
- a conversão de horário.

Não conferido: o pacote e os hashes.

**Bloqueantes em aberto (nada aplicado ainda):**
- **B1. A regra da referência foi reescrita depois da leitura do Lean e do post, e o texto não declara isso.** Os critérios do passo (i) (só ℤ ou ℚ, exclusões, "o primeiro") e o conteúdo do passo (ii) (a forma ε–κ_ε, e não uma forma forte ou efetiva) foram escritos na v0.2 e na v0.3, depois das 22h18 (leitura do Lean) e das 22h27 (texto do post). A escolha entre a forma clássica e uma forma forte pode decidir entre FIEL e MAIS FORTE. As salvaguardas não cobrem isso.

  Correção proposta:
  1. Transcrever literalmente, com a hora, o trecho do pedido de abertura sobre a referência.
  2. Declarar quais partes da regra foram escritas depois do Lean e do post.
  3. Justificar cada exclusão do passo (i) sem depender do conteúdo do item.
  4. Fazer uma comparação secundária, que não vota, contra a alternativa mais forte (por exemplo, especializar a K = ℚ um enunciado explícito do autor sobre corpos de números, se houver).
  5. Auditar a seção 5 com uma pessoa ou com outra família de modelo antes do kit.
- **B2. A validade só de forma deixa decidir "refuta" com uma "diferença" que a seção 6 classifica como FIEL** (por exemplo, ℚ contra inteiros).

  Correção proposta:
  1. Tornar inválida uma diferença que seja só uma das reformulações listadas na seção 6.
  2. Exigir uma testemunha específica e a direção que ela bloqueia.
  3. "Explícito contra existencial" só pode ser usado contra a direção existencial ⇒ explícito.

**Ressalvas em aberto:**
- **R1.** As três auditorias do desenho foram feitas com Claude. Exigir uma auditoria do pré-registro por pessoa ou por outra família de modelo.
- **R2.** Declarar como foram obtidos os fatos sobre os outros 40 arquivos.
  - *Nota de quem escreveu:* foram obtidos por varredura automática no ambiente de trabalho. A listagem do tar mostrou nomes e tamanhos; `grep` de padrões de licença, sem nenhuma ocorrência; contagem dos `import`, todos `import Mathlib`; `wc -l` do total; `grep` dos nomes das definições do item, que só aparecem no próprio arquivo dele; `head -5` de `AbcInequalityRationals.lean` e de `AbcInequalityFields.lean`, que mostrou as 5 primeiras linhas deste último (`import Mathlib` e três `set_option`).
  - Isso precisa entrar na seção 0, e a frase "não foram abertos" da seção 4 precisa ser corrigida para "só as 5 primeiras linhas de `AbcInequalityFields.lean` (cabeçalho) foram vistas".
  - A presença de `sorry` em todos os arquivos não foi conferida por varredura; ela vem do pedido de abertura e das reportagens, e deve ser atribuída a essas fontes ou conferida.
- **R3.** De onde veio o nome do item antes do download.
- **R4.** Em público, usar "FIEL" ou "não FIEL (categoria)" e nunca "refutado" sozinho. Reescrever MAIS FRACO e MAIS FORTE como "não se obtém por argumento curto".
- **R5.** Data de corte do modelo de cada voto. Votos de modelos com corte depois de 07/12/2026 ficam à parte.
- **R6.** Família de modelo: como conta um voto feito sem assistente; família autodeclarada; "ao menos 4"; vínculo do votante com a Anthropic.
- **R7.** Passo (i):
  - trocar para "esta regra não o especializa";
  - dizer se imagens, respostas no fio e notas ligadas contam;
  - identificar o post pela URL;
  - a captura cobre o fio inteiro;
  - o terceiro declara não ter relação com o autor do anúncio, e a designação dele é registrada antes.
- **R8.** Quem designa o auditor de validade, quando, e a que ele é cego.
- **R9.** Kit:
  - incluir os nomes da Mathlib da forma elaborada;
  - listar as linhas `set_option` num apêndice;
  - o piloto exige os dois leitores, registra o assistente de cada um e diz quem os escolhe.
- **R10.** Commit da Mathlib: o último antes de 07/12/2026, ou o primeiro depois da aprovação.
- **R11.** Licença: Convenção de Berna, art. 10(1); o alcance do art. 8º, I; os requisitos do art. 6º, II.
- **R12.** Estado final de uma ambiguidade descoberta depois do resultado.
- **R13.** Fechar a página (1226 ou 1227) na página impressa.

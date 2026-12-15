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

**Bloqueantes** (texto da rodada 3; o que foi feito está em "Correções da v0.4", abaixo):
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

**Ressalvas:**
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

### Correções da v0.4 (14/12/2026, perto das 22h50 em Brasília)

- **B1:** a seção 5 foi reorganizada.
  - 5.1 cita literalmente a regra original do pedido de abertura (22h10, antes do download e de qualquer leitura).
  - 5.2 declara quais critérios foram reescritos depois da leitura do Lean e do post, e por quem. Mostra que a regra original leva ao mesmo resultado: o anúncio não traz enunciado, e o exemplo da própria regra é Oesterlé e Masser num survey aberto. A exclusão do pacote é justificada sem olhar o conteúdo (seria circular).
  - 5.3 registra a verificação do passo (i), feita em 14/12/2026 por Leonardo, autor do Faros, que declara não ter lido nenhum arquivo do pacote. Captura: `archive.ph/4ApEK`. Resultado: sem desigualdade escrita; vale o passo (ii).
  - O requisito da v0.3 de que o verificador não tivesse lido o relatório foi retirado, com o motivo declarado.
  - A correção 5 proposta pelo auditor (auditar a seção 5 com pessoa ou outra família de modelo) não foi aplicada; fica como ressalva R1.
- **B2:**
  - a diferença concreta exige uma testemunha e a direção que ela bloqueia;
  - não vale a diferença que consista só numa reformulação FIEL;
  - "explícito contra existencial" só vale contra a direção existencial ⇒ explícito;
  - o voto cuja justificativa contradiz a categoria é anulado pelo registrador (o auditor cego de validade), por regra fixa, e publicado com o motivo.
- **Ressalvas aplicadas:**
  - R2: a varredura dos outros 40 arquivos está declarada na seção 0;
  - R3: a origem do nome do item está declarada na seção 4;
  - R4: "FIEL" ou "não FIEL (categoria)" em público, e MAIS FRACO e MAIS FORTE redefinidos por argumento curto;
  - R5: votos de modelos com data de corte declarada depois de 07/12/2026 não contam;
  - R6: voto sem assistente conta como de outra família; família autodeclarada; "ao menos 4";
  - R7, em parte: post identificado pela URL; captura; fio e notas conferidos pela auditoria do kit; declaração de relação com o autor do anúncio;
  - R8: registrador designado por lista, num desvio, antes dos votos;
  - R12: estado "sem decisão por ambiguidade".
- **Ressalvas não aplicadas** (ficam para a montagem do kit ou para um desvio): R1, R9, R10, R11 e R13.

## Exceção ao máximo de 3 rodadas (declarada)

O pedido de abertura fixou no máximo 3 rodadas. Depois da rodada 3, o autor do Faros autorizou **uma** 4ª rodada, com auditor novo, em 14/12/2026 às 22h41 em Brasília. O motivo declarado é que os bloqueantes caíram de 7 para 4 e depois para 2. Com isso, a v0.4 só vai para a `main` se a rodada 4 aprovar; se reprovar, fica no branch.

## Rodada 4 (14/12/2026, perto das 22h55 em Brasília, sobre a v0.4, auditor novo sem contexto; exceção declarada acima): reprovado

O auditor desta rodada também é um modelo Claude. **A v0.4 não está aprovada e não vale como pré-registro.** Ela fica no branch `proposta/abc01-v0.3`, fora da `main`.

Conferido pelo auditor:
- Granville e Tucker: o enunciado está na **p. 1227**; o texto extraído não traz aviso de copyright;
- Oesterlé (1988) no Numdam;
- Lei 9.610, art. 7º, § 1º, art. 8º, I, e art. 46, III ("passagens");
- Lei 9.609, art. 6º, II (exige identificar o programa e o titular);
- a cópia do alpo.ge;
- as três reportagens;
- a coerência dos horários.

Não conseguiu abrir `archive.ph/4ApEK` nem o post: o resultado do passo (i) não foi conferido por ele.

**Bloqueantes:**
- **B1. O ramo "nota do autor" da regra original não foi verificado.** A verificação olhou só o post. O relatório público de 14/12 e as "provas oficiais" não têm autor nem URL identificados. Se algum for texto do autor do anúncio com um enunciado da abc, a regra literal manda usá-lo, e as restrições que excluiriam esse caso foram escritas depois da leitura do Lean.

  Correção proposta (uma das duas):
  - (a) um terceiro que não viu o Lean identifica autor, URL e data desses textos, fixa uma data de corte para "nota do autor", aplica a regra literal e transcreve qualquer enunciado da abc do autor (com especialização para ℚ fixada sem ver o Lean, se houver); tudo isso num desvio, antes do kit;
  - (b) abandonar declaradamente o passo (i), perguntar só "diz a abc clássica?" e declarar o limite na seção 11.
- **B2. A lista fechada de reformulações FIEL deixa valer testemunhas sem efeito matemático.** Exemplos: casos finitos absorvidos pela constante; ε restrito contra ε > 0; desigualdade estrita contra não estrita; ε real contra racional. Isso puxa para "refuta". Não há regra simétrica que anule um "refuta" cuja testemunha é atravessada por um argumento curto, e o item 4 da validade exige juízo matemático do registrador.

  Correção proposta:
  - ampliar a lista de reformulações e absorções padrão antes do kit, feita por um terceiro que não viu o Lean;
  - uma regra simétrica (não vale a testemunha atravessada por argumento curto exibido por um voto publicado ou pelo registrador);
  - dois registradores independentes para os itens 4 e 5, com regra fixa para a discordância;
  - publicar a nota de correção ao lado do resultado.

**Ressalvas:**
- **R1.** MAIS FORTE conta como "refuta" e pode ser lido como juízo contra o anúncio, que fala em "strong form". Relatar fora do binário, ou dizer explicitamente que não indica erro.
- **R2.** "Definição que o autor retirou": citar a fonte (o letsdatascience fala em definição central retirada), escrever "ausente do pacote" e mostrar que o item não depende dela.
- **R3.** Identificar o relatório e as provas na montagem.
- **R4.** A hora de modificação 01:15:00 com segundos exatos pode ser o Last-Modified do servidor. Registrar Last-Modified e ETag e o navegador usado; o hash fixa a versão.
- **R5.** A sequência do quórum com a regra de família precisa ser escrita como algoritmo fechado, com exemplos.
- **R6.** Contas falsas e família autodeclarada: exigir registro verificável para o voto que cumpre a regra de família; piso de tempo ou de número de votos antes de anunciar o resultado.
- **R7.** Dizer quem opera o registrador, de que família é, e o que acontece se não houver registrador.
- **R8.** "O terceiro do passo (i)" na seção 8 não existe mais; alinhar o texto.
- **R9.** Declarar que a 4ª rodada também usou Claude; fixar um teto final (se reprovar, o estudo recomeça com pré-registro novo); exigir uma auditoria do desenho por pessoa ou por outra família antes dos votos.
- **R10.** Kit: os 2 pilotos precisam completar; definir "leigo"; extrair os nomes da Mathlib por procedimento mecânico (instâncias, `Nat.cast`, `Real.rpow`).
- **R11.** Alternativa de compilação fixada já (por exemplo, a última versão marcada da Mathlib até 07/12/2026).
- **R12.** Licença: "passagens" é o ponto fraco; nomear o titular; acrescentar 17 U.S.C. §107 (*fair use*); não afirmar a titularidade da AMS.
- **R13.** Data de corte dos modelos: "até 06/12/2026, inclusive".
- **R14.** Fixar a página: 1227.

## Declaração recebida depois da rodada 4

Leonardo, autor do Faros, em 14/12/2026 às 22h46 em Brasília: "eu sou so usuario do plano Pro ok? nao tenho nenhuma relacao com a anthropic". Isso responde à parte "relação com a Anthropic" do passo 2 da seção 12. Ficam pendentes:
- a relação pessoal ou profissional com o autor do anúncio;
- quando ele viu o post e as discussões públicas pela primeira vez.

Declarações de Leonardo em 14/12/2026 às 22h48 em Brasília, transcritas sem alteração:
- sobre relação pessoal ou profissional com o autor do anúncio: "voce realmente acha que eu tenho acesso a essas pessoas? não tenho";
- sobre quando viu o post e as discussões: "eu li quando saiu, nao lembrava de muita coisa, agora so peguei o link, copiei e colei. nao li nasa" ("nasa" = "nada", erro de digitação).

Com isso, o passo 2 da seção 12 está respondido. A suposição conservadora da seção 0 continua valendo só para o relatório de 14/12, porque o pedido de abertura cita uma frase dele.

## v0.5 (14/12/2026, perto das 23h) e a auditoria final

Decisões do autor do Faros às 22h49, aplicadas na v0.5:
- **B1, opção (b):** o passo (i) foi abandonado de forma declarada. A pergunta é "o Lean diz a abc clássica (Oesterlé–Masser, como em Granville e Tucker 2002)?", e o limite está na seção 11.
- **B2:** FIEL é implicação mútua por argumento curto, sem lista fechada, com exemplos ilustrativos (ε restrito, desigualdade estrita, casos finitos absorvidos pela constante e outros). Ficaram a regra simétrica, os dois registradores independentes (com regra fixa para a discordância) e a nota de correção publicada ao lado do resultado.
- **R9:** a rodada 4 foi a última com Claude. A auditoria final é feita por modelos de outra família (GPT, Gemini, Sabiá), conduzida pelo autor do Faros. Se ela reprovar, o estudo recomeça com um pré-registro novo.

**A v0.5 não foi auditada por nenhum agente Claude**, por decisão do autor do Faros.

### Pedido fixo para a auditoria final (o mesmo texto em cada modelo)

Cada modelo recebe só o `PREREGISTRO.md` (v0.5, no commit do branch indicado no relatório), numa conversa nova, sem memória do Faros, e este texto:

> Você é um auditor independente. Leia só o arquivo anexado (um pré-registro de um estudo de "fidelidade de enunciado" de um projeto de metaciência). Use a web apenas para conferir citações bibliográficas e fontes que o texto faz, não para procurar opiniões sobre o assunto.
>
> Tarefa: auditar o DESENHO do pré-registro, procurando falhas que deixariam o resultado enviesado, manipulável ou indefensável. Ataque, entre outras coisas:
> (1) a escolha do texto de referência depois de quem escreveu ver o enunciado formal;
> (2) o risco de o kit ser grande ou difícil demais para leitores leigos com um assistente de IA;
> (3) licença e direito de citação;
> (4) linguagem que pareça julgar a prova, a forma de divulgação ou o autor do anúncio, ou que antecipe opinião sobre a fidelidade;
> (5) ambiguidades: categorias, bordas, quórum, validade dos votos, quem confere o quê, conflito de interesse;
> (6) afirmações factuais sem sustentação.
>
> Só chame de BLOQUEANTE o que permite manipular o resultado ou o torna indefensável; o resto é RESSALVA.
>
> Formato fixo: BLOQUEANTES (problema, seção, correção); RESSALVAS; o que você conferiu e como. Penúltima linha "BLOQUEANTES: nenhum" ou a lista. Última linha exatamente "VEREDITO: aprovado" ou "VEREDITO: reprovado".

**Regra de decisão, fixada antes de rodar:**
- No mínimo 2 modelos de famílias diferentes (entre GPT, Gemini e Sabiá).
- **A v0.5 é aprovada só se todos os que rodarem derem "VEREDITO: aprovado".**
- Os relatórios (texto e link da conversa) são registrados aqui, inclusive os reprovados.
- Se algum reprovar, o estudo recomeça com um pré-registro novo.

## Auditoria final da v0.5 (14/12/2026, registrada perto das 23h10 em Brasília): REPROVADA

Feita pela regra fixada acima, antes de rodar. Cada modelo recebeu só o `PREREGISTRO.md` (v0.5, commit `914ac5f` do branch `proposta/abc01-v0.3`) e o pedido fixo, numa conversa nova, conduzida pelo autor do Faros. Os relatórios estão transcritos abaixo por inteiro, sem nenhuma alteração, como o autor do Faros os colou.

| Modelo (família) | Link da conversa | BLOQUEANTES | Ressalvas | VEREDITO |
|---|---|---|---|---|
| Sabiá (Maritaca) | https://chat.maritaca.ai/shared/qiDRM_NZaGB1FTx9 | nenhum | 11 (R1 a R11) | aprovado |
| Gemini (Google) | https://gemini.google.com/share/d/1-d0LwiVVSk2Llk5zjQgixYwBFb4SKwVJ | 5 (B1 a B5) | 11 (R1 a R11) | reprovado |

Os 5 bloqueantes do Gemini, em uma linha cada:
- **B1:** um registrador único manipula o resultado pela ordem da fila (o descarte por discordância só trava o item se o voto "decidiria");
- **B2:** assimetria pró-FIEL na validade (o item 4 só confere diferenças concretas, não argumentos curtos), e publicação e anulação sem tempo definido;
- **B3:** MAIS FORTE e MAIS FRACO somados como votos concordantes;
- **B4:** registradores e auditoria do kit sem trava de data de corte e sem exclusão de conflito, e sem dizer quem os escolhe;
- **B5:** a pergunta "Trivial" no kit da etapa 1 funciona como indução.

**Aplicação da regra:**
- Rodaram 2 modelos, de famílias diferentes (Maritaca e Google): o mínimo de 2 está cumprido.
- A v0.5 só seria aprovada se todos dessem "VEREDITO: aprovado". O Gemini deu "VEREDITO: reprovado".
- **Resultado: a v0.5 está REPROVADA.** Nenhum relatório de outro modelo mudaria isso.
- Pela regra fixada antes, **o estudo recomeça com um pré-registro novo**: `PREREGISTRO-v1.md` (v1.0). O `PREREGISTRO.md` (v0.5) fica intacto, como histórico, e não vale como pré-registro.
- O que a v1.0 faz com cada bloqueante e com cada ressalva aplicada está na seção 13 dela.

### Relatório do Sabiá (Maritaca), transcrito sem alteração

Link: https://chat.maritaca.ai/shared/qiDRM_NZaGB1FTx9

```text
# AUDITORIA DE DESENHO — ABC-01 (pré-registro v0.5)

**BLOQUEANTES**

Nenhum item atingiu o critério ("permite manipular o resultado ou torna indefensável"). Examinei a fundo os três candidatos que mais se aproximaram do limiar e explico por que ficaram como ressalva: (a) reescopo pós-exposição (§5.1/§11); (b) base de licenciamento da cópia quase integral (§7); (c) dinâmica temporal de reversão de testemunhas (§6/§8). Todos têm mitigação declarada no texto, válvula processual de segurança ("sem decisão por ambiguidade") ou direção de viés indeterminada — melhorá-los é obrigatório antes do kit, mas a ausência não abre vetor claro de manipulação nem inviabiliza a defesa pública do estudo.

**RESSALVAS**

R1 — **Escopo decidido após exposição (eixo 1).** O abandono declarado do passo (i), às 22h49, veio depois de ler o Lean (22h18) e o post (22h27), e reduz a pergunta à abc clássica — justamente onde um desencontro com o anúncio fica invisível. §0/§5.1/§11. *Correção:* caixa de escopo fixa em todo material público ("mede fidelidade à abc clássica; NÃO mede o que o autor quis dizer"); pré-registrar agora, em separado, o teste das versões "corpos de números/formas fortes" quando as provas saírem; nunca deixar manchete sugerir equivalência com o anúncio. Mitigador relevante que confirmei: o post realmente não contém formulação com quantificadores, então o abandono tem justificativa factual, não só conveniente.

R2 — **Fonte única da referência escolhida após leitura (eixo 1).** O conteúdo ε–κ_ε estava ancorado desde antes do download (exemplo literal da regra original), mas obra-fonte, página e transcrição foram decisões posteriores. §5.2. *Correção:* anexar fac-símile da p. 1227 e a transcrição ao desvio datado; usar a formulação secundária também como controle de fronteiras (não só de ruído); declarar qualquer ajuste como desvio.

R3 — **Kit grande/difícil demais para leigos com assistente (eixo 2).** Problemas: (a) o teto de 400 linhas deve estourar quando entrarem os docstrings de *todos* os nomes Mathlib usados; (b) o piloto é aprovado com apenas **1 de 2** leitores completando; (c) "leigo com assistente de IA" não está operacionalizado — pode consultar o assistente durante o voto? qual ferramenta? internet off, mas app local?; (d) n=3–5 votos dá poder estatístico mínimo. §3/§7. *Correção:* pré-registrar critério de sucesso do piloto (ideal 2/2) e quem reavalia; protocolo único de uso do assistente; glossário neutro de primeiro uso escrito pelo terceiro cego; rotular o produto como estudo exploratório de viabilidade, sem generalização populacional.

R4 — **Licença e direito de citação (eixo 3).** O kit vai colar quase o arquivo inteiro (29/51 linhas) num material distribuído, dependendo de bases que o próprio texto reconhece como discutíveis (Lei 9.610 art. 46 III; Lei 9.609 art. 6º II); o remédio previsto ("só link e hashes sob pedido") **quebra a Etapa 1**, que precisa ser autossuficiente offline — na prática, equivale a abortar o item. §7. *Correção:* buscar autorização escrita do autor ANTES de montar o kit (ele é localizável via site/X); plano B melhorado = trechos mínimos + hashes em apêndice embargado enquanto tramita; parecer de advogado; nada disso sob CC BY. Risco jurídico real, porém atenuado por contexto não comercial, atribuição completa e declaração pública — tratável, não bloqueante.

R5 — **Linguagem avaliativa (eixo 4).** Varredura achou pouco: o design já proíbe opinião no kit, regula manchete e repete limites nas §§6/7/11. Pontos finos: a repetição de "ele declara" sugere descrédito leve; resumir reportagens por seleção de frases pode transmitir juízo indireto. *Correção:* lista curta de termos vedados nos produtos finais ("correto", "frágil", "vaidoso", "prematura", etc.); revisão de §2 nessa chave; manter atribuição sempre explícita. Baixo risco.

R6 — **Reversões temporais sem regime definido (eixo 5).** A regra simétrica permite que argumento/testemunha publicado depois invalide voto anterior; não há prazo nem regra sobre o que acontece com item **já decidido** quando surge objeção válida — a cláusula de ambiguidade converte em "sem decisão", mas o momento processual fica indeterminado; também não está claro se a colheita continua após a decisão (o texto prevê publicação de votos além do quinto, mas não define encerramento). §6/§8/§10. *Correção:* congelamento — nada reabre item decidido; disputas viram aditivo datado e capítulo de limitações; explicitar continuação/parada da coleta e do cronômetro.

R7 — **Quem confere o quê / conflito (eixo 5).** "Lista registrada num desvio datado" não diz **quem** nomeia os registradores nem de que pool; dois registradores discordando dos itens 4–5 anulam voto e vaga, sem desempate nem calibração prévia. §8. *Correção:* nomeador público independente com critérios publicados; sessão de calibração com votos simulados antes da abertura; publicar taxas de discordância; opcionalmente prever terceiro revisor cego para empates (decidido e registrado agora).

R8 — **Famílias e elegibilidade autodeclaradas (eixo 5).** Modelo, família e data-limite de conhecimento vêm de autodeclaração (limitação assumida); maioria só-Claude leva estruturalmente a "sem quórum"; corte ≤06/12 muda o eleitorado disponível. §8. *Correção:* estampar esses limites junto ao resultado final; relatar estratificado como já planejado; considerar evidência leve de versão do modelo quando houver.

R9 — **Sequência, parada e poder (eixo 5).** Votos ordenados por carimbo de hora; decidir cedo vs. esperar 5 produz resultados estruturalmente diferentes; regras combinadas (quórum de família + paradas) podem frustrar o objetivo por razões exógenas. §8. *Correção:* aceitar todas as entregas dentro do prazo até o teto anunciado, sem fechar janela por conveniência; publicar fluxograma completo de decisão incluindo todos os cenários; limitar reivindicações de generalidade.

R10 — **Dependência externa não anexada (eixo 5/6).** PROTOCOLO, AUDITAR, `entries/ABC-01.yaml` e AUDITORIA-desenho.md ficam fora deste arquivo; boa parte das salvaguardas de cegueira, identidade e recibos existe "em outro commit" e não pôde ser conferida nesta auditoria — fraqueza de auditabilidade documental, não necessariamente de desenho. §10/§12. *Correção:* anexar snapshots datados com SHA-256 e pin de commit dentro do próprio pacote do pré-registro; publicar histórico de commits antes de montar o kit; garantir aos últimos auditores os mesmos artefatos que esta auditoria teve.

R11 — **Afirmações factuais (eixo 6).** Nenhuma afirmação verificada mostrou-se falsa; permanecem inconferíveis por projeto os SHAs, contagens internas (51/29; 41/7.424) e a recompilação contra a Mathlib master. Sugestões: rodar internamente a varredura de `sorry` nos 41 arquivos (hoje depende de imprensa) e anexar saída bruta (wc/sha/compilação) aos logs datados; reconferir as três reportagens imediatamente antes da publicação, pois páginas mudam.

**O QUE CONFERI E COMO**

- Granville–Tucker: abri o PDF no endereço citado ([1]) e no espelho [2]: vol. 49(10), pp. 1224–1231, com o rótulo "Oesterlé and Masser's abc-conjecture" exatamente na p. 1227 e a forma ε–κ_ε como descrito — inclusive a paginação que o texto fixa. Leitura gratuita confirmada.
- Reportagens: li as três páginas — [3] (usa "strong form ... over number fields", dá o link do pacote e informa notas de leitura redigidas por Claude e auditadas por Codex/Gemini), [4] (define a definição central retida; datas 7→8/12) e [5] (41 arquivos, 7.424 linhas, tudo `sorry`; não usa "strong form"). As caracterizações da §2 conferem, incluindo a distinção fina entre elas.
- Anúncio/arquivo: a captura [6] está no ar; o post contém só a lista temática (abc "over number fields, uniform, optimal to first order, Szpiro…"), sem desigualdade com quantificadores, e menciona "garbage" — corrobora independentemente o registro da §5.1 usado para abandonar o passo (i).
- Autor/site: cabeçalho [7] ("pt&rl, anthropic, pbc... junior fellow, harvard sof") e [8] confirmam vínculo técnico com a Anthropic — sustenta a §9.
- Leis: teor literal conferido nas páginas oficiais — [9] (arts. 46 III, 7º §1º, 8º I) e [10] (art. 6º II) — as paráfrases do pré-registro estão fiéis.
- Bibliografia residual: Oesterlé 1988 está mesmo gratuito no Numdam ([11]), coerente com a autocorreção da v0.2; localizei citação compatível com "Lang 1990, Bull. AMS 23" ("Old and new conjectured diophantine inequalities", v.23, n.1); Masser 1985 e as notas de Waldschmidt não inspecionei — lacunas já declaradas no próprio texto. Nomes `Nat.primeFactors`/`Nat.Coprime` presentes na documentação atual da Mathlib; licença Apache-2.0 consistente com evidências públicas.
- Inconferível nesta auditoria (limitação honesta): valores SHA-256, contagens de linhas do pacote e a compilação contra o commit fixado da Mathlib — exigem o ambiente/ferramenta do autor. Assumi-os de boa-fé conforme declarado.

BLOQUEANTES: nenhum

VEREDITO: aprovado

## Referências

[1] Notices - https://www.ams.org/notices/200210/fea-granville.pdf
[2] dms.umontreal.ca - https://dms.umontreal.ca/~andrew/PDF/abc.pdf
[3] ai-tldr.dev - https://ai-tldr.dev/releases/anthropic-alpoge-abc-vojta-claude-claim/
[4] LetsDataScience - https://letsdatascience.com/news/anthropics-alpoge-claims-claude-assisted-proofs-of-abc-and-v-bac5842a
[5] AI Weekly - https://aiweekly.co/alerts/anthropics-alpge-claims-claude-aided-abc-vojta-proofs
[6] archive.ph/4ApEK - https://archive.ph/4ApEK
[7] alpo.ge - https://alpo.ge/
[8] Wikipédia - https://en.wikipedia.org/wiki/Levent_Alp%C3%B6ge
[9] Lei 9.610 - https://www.planalto.gov.br/ccivil_03/leis/l9610.htm
[10] Lei 9.609 - https://www.planalto.gov.br/ccivil_03/leis/l9609.htm
[11] PDF - https://www.numdam.org/article/SB_1987-1988__30__165_0.pdf
```

### Relatório do Gemini (Google), transcrito sem alteração

Link: https://gemini.google.com/share/d/1-d0LwiVVSk2Llk5zjQgixYwBFb4SKwVJ

```text
## BLOQUEANTES

* **B1 — Um único registrador pode manipular o resultado explorando o descarte por discordância**
* **Seção:** Seção 8 ("Registradores").
* **Problema:** Nos itens 4 e 5 (juízo matemático), se os dois registradores discordam, *"o voto não conta e não ocupa vaga"*; o estudo só trava em *"sem decisão por ambiguidade"* se a discordância ocorrer em *"um voto que decidiria o item"*. Isso cria uma brecha de manipulação unilateral e dependência arbitrária da posição na fila. Um único registrador enviesado (ou sistematicamente falho) pode reprovar nos itens 4–5 todos os votos de um lado (por exemplo, `FIEL`) desde o primeiro: enquanto o placar de `FIEL` estiver em 0 ou 1, nenhum voto `FIEL` será "um voto que decidiria o item", sendo descartado sem ocupar vaga até que o lado oposto (`refuta`) acumule 3 aprovações seguidas e feche o estudo por aparente unanimidade (3×0).
* **Correção:** Remover a distinção dependente da posição do voto na fila. Toda discordância entre registradores nos itens 4–5 deve passar por um terceiro registrador independente pré-designado (desempate por maioria 2×1, mantendo os mesmos requisitos de cegueira, família e data de corte) ou, caso não haja terceiro registrador, contar como voto que pode alterar/impedir o quórum e levar o item a *"sem decisão por ambiguidade"* sempre que sua inclusão como válido pudesse alterar o desfecho.


* **B2 — Quebra da "regra simétrica" na validade (ônus assimétrico pró-`FIEL`) e indefinição temporal de publicação/anulação**
* **Seção:** Seção 6 ("Regra simétrica") e Seção 8 ("Validade, por regra fixa", "Nota de correção" e "Publicação").
* **Problema:** A Seção 6 promete simetria (*"não vale a testemunha atravessada por um argumento curto... Do mesmo modo, não vale o argumento curto que uma testemunha válida mostra estar errado"*). Contudo, a lista fechada de validade da Seção 8 aplica o crivo matemático no item 4 **apenas a "cada diferença concreta"** (exigida só em votos `refuta`), sem aplicar a checagem simétrica aos **argumentos curtos** (único requisito de votos `FIEL`). O item 5 só captura contradição interna com a categoria, e a seção de *Nota de correção* declara expressamente que a opinião dos registradores sobre se os argumentos estão certos *"fora dos itens 4 e 5, não mudam a validade"*. Assim, um voto `refuta` com testemunha falha é anulado, enquanto um voto `FIEL` com argumento curto matematicamente falso passa válido. Além disso, o texto **não define quando os votos são publicados** (se durante a coleta — o que quebraria o cegamento dos votantes seguintes — ou só ao final) nem se um argumento/testemunha trazido por um voto posterior (inclusive excedente ou após parada em 3 votos) reabre e anula retroativamente votos já validados.
* **Correção:** (1) Incluir explicitamente no item 4 da Seção 8 a verificação simétrica dos argumentos curtos (um argumento curto também cai se uma testemunha válida o refutar, sob o mesmo critério dos registradores). (2) Fixar que **nenhum voto é publicado antes do encerramento da coleta** e definir de modo fechado o universo da regra simétrica (por exemplo, validação em lote após o fechamento dos 3 ou 5 primeiros votos elegíveis, sem reabertura por votos além do quinto, ou avaliação estrita apenas contra a conferência dos registradores).


* **B3 — Categorias logicamente contraditórias (`MAIS FORTE` e `MAIS FRACO`) contam como "concordantes" para decidir o item**
* **Seção:** Seção 8 ("Voto", "Ordem e sequência" e "Categoria e manchete").
* **Problema:** O protocolo agrupa `MAIS FRACO`, `MAIS FORTE` e `OUTRO PROBLEMA` no mesmo voto `refuta` e declara o item **decidido** com 3 votos `refuta` mesmo que divirjam na categoria (publicando *"não FIEL; direção não decidida"*). Porém, `MAIS FORTE` (`Lean ⇒ referência` e `referência ⇏ Lean`) e `MAIS FRACO` (`referência ⇒ Lean` e `Lean ⇏ referência`) são afirmações matematicamente incompatíveis nas duas direções; pela própria regra simétrica da Seção 6, ao menos um dos dois votos contém erro lógico. Somar votos que se contradizem como "concordantes" para fechar a decisão em 3 votos torna o resultado indefensável e introduz viés estrutural pró-`refuta` (três hipóteses incompatíveis somam forças contra uma única categoria `FIEL`).
* **Correção:** Exigir concordância **na categoria** para decidir o item (3 votos válidos da mesma categoria nos 3 primeiros, ou ao menos 4 da mesma categoria em 5). Divergência entre `MAIS FORTE`, `MAIS FRACO` e `OUTRO PROBLEMA` deve contar como desacordo, levando à coleta até 5 votos e, sem 4 iguais na mesma categoria, ao resultado **"contestado"** (sem quórum).


* **B4 — Brecha de cegueira e de conflito de interesse nos registradores (e auditoria do kit)**
* **Seção:** Seção 7 ("Montagem e publicação") e Seção 8 ("Registradores", "Família de modelo" e "Quem vota").
* **Problema:** Embora o prazo do estudo vá até 31/03/2027 (quase quatro meses após o anúncio de 07–08/12 e o relatório de 14/12/2026), a trava de data de corte **até 06/12/2026** é exigida apenas para os modelos usados pelos *votantes*, não para os modelos usados pelos **registradores** (que têm poder de anular votos por juízo matemático) nem pela **auditoria cega do kit**. Um registrador operando em 2027 com modelo de corte posterior a 06/12/2026 pode estar contaminado pelo debate público e pelo relatório. Adicionalmente, a Seção 8 exclui *"o autor do anúncio nem seus coautores"* apenas da lista de votantes, omitindo essa exclusão para os registradores, e deixa na voz passiva quem designa os registradores (sendo que o autor do Faros já teve contato com o relatório de 14/12).
* **Correção:** Estender explicitamente a trava de data de corte **≤ 06/12/2026** (conferida pela documentação oficial do provedor) a qualquer modelo de IA usado por registradores e pela auditoria cega do kit; estender a exclusão de conflito de interesse (autor do anúncio, coautores, vínculos com a Anthropic ou com o Faros) aos registradores; e declarar quem os seleciona e por qual critério impessoal/pré-definido.


* **B5 — Risco de *priming* (indução de hipótese de falha) pela pergunta "Trivial" no kit da Etapa 1**
* **Seção:** Seção 6 ("Trivial") e Seção 7 ("Kit", item 5).
* **Problema:** O kit da Etapa 1 inclui *"as definições e a tabela da seção 6"*, o que apresenta ao leitor cego (e a seu assistente de IA), **antes ou durante o voto**, a pergunta específica *"Trivial: as hipóteses são vazias, ou a conclusão não tem conteúdo, de modo que o enunciado se decide pelas próprias definições"*. O pré-registro foi redigido depois de o autor do Faros ter contato com o relatório de 14/12 e depois de o assistente Claude ler o arquivo Lean por inteiro (Seção 0), e — ao contrário da definição de `FIEL` ou de campos do `PROTOCOLO` — o texto não comprova que a pergunta "Trivial" já existisse como campo fixo em estudos anteriores do Faros. Inserir no instrumento cego uma pergunta que descreve um defeito específico de formalização funciona como pista direcionada (*leading question*) para LLMs e leitores leigos buscarem vacuidade/trivialidade, contaminando a leitura cega.
* **Correção:** Retirar a pergunta "Trivial" da Etapa 1 (deixando que eventuais alegações de vacuidade surjam espontaneamente nas justificativas dos votos ou só sejam perguntadas em tela posterior ao registro definitivo do voto principal), ou comprovar por citação literal de commit anterior a 07/12/2026 que se trata de campo idêntico e obrigatório em todos os kits do Faros — ainda assim apresentando-o preferencialmente após o travamento do voto.





---

## RESSALVAS

* **R1 — Escolha da referência após leitura do Lean e abandono do passo (i) (Seções 1, 4, 5 e 11):** Não chega a ser bloqueante porque a forma $\varepsilon\text{–}\kappa_\varepsilon$ de Oesterlé–Masser já figurava como exemplo na regra original (antes do download), a regra de `FIEL` admite qualquer equivalente por argumento curto e o recorte da pergunta (abc clássica, não a intenção do autor) é declarado com clareza. Contudo, como o item foi escolhido após contato com o relatório de 14/12 e o passo (i) foi abandonado após a leitura do Lean, o estudo fica estritamente limitado à comparação com a abc clássica — o relatório final precisará manter esse aviso em destaque equivalente ao do veredito para evitar leitura enviesada contra o anúncio.
* **R2 — Afirmação prematura de conferência na transcrição (Seções 0, 7 e 12):** A Seção 7 afirma *"menos de 50 palavras, conferido na transcrição"*, mas a Seção 0 diz que quem escreveu viu apenas um resumo sem fórmula de Granville–Tucker e a Seção 12 agenda a conferência da página impressa e a montagem do kit para etapas posteriores. Reescrever no futuro ("a ser conferido na transcrição").
* **R3 — Dificuldade do kit, teto de linhas e fragilidade do teste-piloto (Seção 7):**
* O teto de 400 linhas soma apenas Lean + Mathlib + forma elaborada, deixando fora referência, tabela da Seção 6 e nota de notação; além disso, `#print` com `set_option pp.coercions true` tende a gerar saídas verbosas em Lean 4, aumentando a carga cognitiva para leigos.
* No teste-piloto (2 leitores leigos, máx. 2 h), não há definição de "leitor leigo", não se exige cegueira ao relatório de 14/12 nem data de corte dos modelos usados pelos pilotos, e o gatilho de revisão só dispara se **ambos** falharem (aceitando 50% de falha sem ajuste). Também não está definido quem decide a "reavaliação de viabilidade" nem que ela exija auditoria cega (como exige a Seção 3 em caso de falha de compilação).


* **R4 — Supressão de linhas `set_option` no código colado (Seção 7):** Colar o arquivo *"sem as linhas de `set_option`"* pode omitir diretivas que afetam a elaboração/semântica em Lean 4 (como `autoImplicit` ou `relaxedAutoImplicit`), criando discrepância aparente entre o código fonte e a forma elaborada (`#print`). Recomenda-se manter todas as `set_option` ou só suprimir opções estritamente de linter/recursos após verificação pela auditoria cega do kit.
* **R5 — Contradição interna sobre direitos autorais da AMS (Seções 5.2 e 7):** A Seção 5.2 afirma que *"O kit dá a referência sem afirmar quem é o titular dos direitos"*, enquanto a Seção 7 declara *"e direitos da AMS"*. Uniformizar os dois trechos.
* **R6 — Inconsistência na contagem de linhas do arquivo e pontos de licença/retirada (Seções 3 e 7):**
* A Seção 7 diz que o trecho colado representa *"29 das 51 linhas"*, mas a Seção 3 informa que o arquivo tem **29 linhas não vazias** (as outras 22 são linhas em branco) e apenas **9 linhas de código de definição**. Além de a conta (29 não vazias vs. 9 de definição vs. exclusão de `set_option`) não fechar — sem explicar o que são as outras ~20 linhas não vazias —, dizer "29 das 51 linhas" subestima que se trata de quase 100% do conteúdo efetivo daquele arquivo individual (ainda que fração mínima das 7.424 linhas do pacote).
* A justificativa legal (Lei 9.610/1998 e Lei 9.609/1998) cobre apenas a jurisdição brasileira, sem considerar eventual jurisdição de hospedagem/EUA (ex.: *fair use* / DMCA). A cláusula de retirada a pedido do autor deve deixar explícito que também remove a **forma elaborada** (`#print`), por ser derivada do código do autor. Para os trechos da Mathlib sob Apache-2.0, convém especificar a inclusão de link/cópia da licença e preservação dos cabeçalhos de copyright/NOTICE originais (seção 4 da licença).


* **R7 — Linguagem residual (`refuta` para `MAIS FORTE` e exemplo da nota de notação) (Seções 7 e 8):** O texto é, no geral, muito disciplinado quanto a não julgar a prova, o autor ou a divulgação. Ainda assim, classificar `MAIS FORTE` internamente sob o rótulo `refuta` nos votos e registros publicados pode gerar ruído interpretativo fora da manchete. Na Seção 7, o exemplo *"como se lê uma definição recursiva"* na descrição da nota de notação exige cuidado na auditoria cega do kit para não destacar indevidamente uma definição específica do arquivo.
* **R8 — Regra de aprovação indefinida na auditoria final do desenho e erro de numeração (Seção 12):** O item 1 lista *"modelos de outra família que não Claude (GPT, Gemini, Sabiá)"* e afirma *"Se ela reprovar, o estudo recomeça"*, mas não define quantos modelos exatamente participam, quais versões/modelos exatos entram nem a regra de decisão (se 1 reprovação já reprova ou se vale maioria). Também há um salto na numeração dos passos (pula de 2 para 4).
* **R9 — Bordas de quórum, elegibilidade de modelos e risco de captura por ordem de chegada (Seção 8):**
* Se os 3 primeiros votos válidos forem `confirma` (todos Claude) e o 4º for `confirma` (outra família), a frase *"Com 4 votos, nada se decide"* bloqueia a decisão mesmo com o resultado matematicamente assegurado em 5 votos, podendo produzir "sem quórum" artificial até o prazo.
* Falta explicitar que votos de modelos com data de corte > 06/12/2026 *não ocupam vaga*, ressalvar expressamente votos *sem assistente* da regra de data de corte de modelos e vincular "data de corte declarada" à documentação oficial do provedor (não à autodeclaração do modelo/usuário).
* Um quórum de apenas 3 votos por ordem de chegada com cegueira, identidade e família autodeclaradas fica exposto a coordenação rápida (*brigading*) em tema de alta visibilidade; uma janela mínima de coleta com seleção/amostragem ou requisito de qualificação mínima dos registradores reduziria esse risco.


* **R10 — Dependência de documentos externos não anexados (Seções 7, 8 e 10):** Critérios relevantes de cegueira, recibo e prevenção de contas múltiplas estão apenas remetidos ao `PROTOCOLO` e ao `AUDITAR` (commit `b852da9`), impedindo conferência completa apenas por este arquivo.
* **R11 — Afirmação factual sem sustentação direta sobre o conteúdo do anúncio (Seção 11 vs. Seção 2):** A Seção 11 afirma categoricamente que *"O anúncio fala em resultados sobre corpos de números e em formas fortes"*, mas a Seção 2 declara que quem escreveu não abriu o post nem a captura arquivada, não usa o texto colado como fonte e leu apenas trechos de busca nos quais as reportagens divergem quanto a "strong form" (e a que cita fala no singular, *"a strong form"*).



---

## O que você conferiu e como

* **Análise interna do pré-registro (`PREREGISTRO (1).md`):** Leitura integral de todas as seções (0 a 13), com verificação de coerência lógica das regras de validade e quórum (simulação de casos de borda com registradores e categorias divergentes), checagem aritmética da contagem de linhas (51 / 29 / 9), conferência de conversões de fuso horário BRT/UTC (22h15 BRT = 01h15 UTC; 22h35m47s BRT = 01h35m47s UTC; 21h48 UTC = 18h48 BRT — todos consistentes) e verificação matemática da equivalência por argumento curto entre a forma $\varepsilon\text{–}\kappa_\varepsilon$ e a forma secundária de finitas exceções (válida, tomando $\varepsilon/2$ numa direção e o máximo sobre o conjunto finito na outra).


* **Conferência na web (restrita exclusivamente a citações bibliográficas, legislação e licenças, sem buscar opiniões, discussões ou páginas sobre o pacote de Alpöge):**
* **Granville & Tucker (2002):** Conferido nos resultados indexados do PDF oficial/pré-print (*Notices of the AMS* 49(10), nov. 2002, p. 1224–1231; URL `ams.org/notices/200210/fea-granville.pdf`). Confirmado que o enunciado rotulado *"Oesterlé and Masser's abc-conjecture"* está na **p. 1227**, tem menos de 50 palavras e usa a forma $c \le \kappa_\varepsilon (\prod_{p\vert{}abc} p)^{1+\varepsilon}$ para inteiros positivos coprimos $a+b=c$, sem o termo "radical".
* **Oesterlé (1988):** Conferido em referências indexadas (SMF/Numdam): J. Oesterlé, *"Nouvelles approches du 'théorème' de Fermat"*, Séminaire Bourbaki 1987/88, exposé n° 694, *Astérisque* 161–162 (1988), p. 165–186, em francês, disponível no Numdam. Confere.
* **Lang (1990):** Conferido em referências indexadas: S. Lang, *"Old and New Conjectures in Diophantine Inequalities"*, *Bull. Amer. Math. Soc.* 23 (1990), p. 37–75 (disponível online na AMS). Confere.
* **Legislação brasileira (Planalto):** Conferidos os dispositivos citados na Seção 7 — Lei 9.610/1998, art. 7º, § 1º (programas de computador em legislação específica), art. 8º, I (conceitos matemáticos como tais fora da proteção autoral) e art. 46, III (citação para estudo, crítica ou polêmica na medida justificada, com autor e origem); e Lei 9.609/1998, art. 6º, II (citação parcial de programa para fins didáticos, com identificação do programa e do titular). Todos correspondem ao texto legal vigente.
* **Licença da Mathlib:** Conferida no repositório oficial `leanprover-community/mathlib4` no GitHub — confirmada licença **Apache-2.0**.



BLOQUEANTES: B1 (veto unilateral por discordância entre registradores), B2 (assimetria na validade pró-FIEL e indefinição temporal de publicação/anulação), B3 (agregação de categorias contraditórias como votos concordantes), B4 (falta de trava de data de corte e de exclusão de conflito nos registradores/auditoria do kit), B5 (priming pela pergunta "Trivial" no kit da Etapa 1)
VEREDITO: reprovado
```

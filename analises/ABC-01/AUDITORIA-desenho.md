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

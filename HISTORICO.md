# Histórico do git reescrito em 01/12/2026

Em 01/12/2026 o histórico deste repositório foi reescrito (`git filter-repo` + force push), antes da divulgação. Nenhum resultado, voto ou texto da versão atual mudou: a árvore da `main` é idêntica à de antes (tree `2ac6387d`).

## O que saiu dos commits antigos

- `analises/MAN-01/piloto/TF_05_Adjusted.csv` e `analises/TETO-01/reexecucao/dados_retrospectivo.csv`: dados de terceiros sem licença que permita hospedar. Já tinham saído da `main` na revisão geral; seguem descritos por link e SHA-256 nas entradas (o da MAN-01, retirada em 02/12/2026, no commit `c64cdb6`; ver [RETIRADAS.md](RETIRADAS.md)).
- Detalhes pessoais de um auditor externo e os provedores de e-mail do autor, em quatro arquivos (`AUDITORES.md`, `entries/TETO-01.yaml`, `analises/TETO-01/AU1/LEIA.md`, `analises/TETO-01/LEIA-ME_auditoria.md`). Nas versões antigas, o texto foi trocado pela redação que já estava na `main`.

## O que não mudou

Os 30 primeiros commits, até `80f4bbf` (28–30/11/2026), mantêm o hash e a assinatura; entre eles o pré-registro da RAM-06 T2 (`af7517d`) e a mudança de protocolo `89eebb2`.

## Hashes que mudaram

Os 37 commits a partir de `169c07a` ganharam hash novo. Os textos do repositório, os kits já entregues e os registros de auditoria continuam citando os hashes antigos, porque foi isso que os auditores receberam; use a tabela para achar o commit equivalente. O conteúdo de cada commit novo é o do antigo com as remoções acima; os blobs dos arquivos não afetados (por exemplo o `.lean` da TETO-01, blob `1231ee2`) são os mesmos. As execuções antigas do GitHub Actions continuam apontando para os hashes antigos.

| Data (BRT) | Hash antigo | Hash novo | Assunto |
|---|---|---|---|
| 30/11 11:15 | `169c07a151` | `b09feefc55` | MAN-01: pré-registro do piloto com muda digitalizada de R. mangle |
| 30/11 11:17 | `1d890a1480` | `b9430ff411` | MAN-01: piloto com muda digitalizada (inconclusivo, beco sem saída B1) e busca complementar |
| 30/11 11:18 | `99ff7e167f` | `c8724956a2` | Novo estado 'pausada'; MAN-01 pausada à espera de medida em campo |
| 30/11 17:26 | `c361fc6a4e` | `06de9a8455` | RAM-07: pré-registro v0.2 (após revisão de desenho cega) |
| 30/11 17:29 | `cb41aa29ea` | `a9d09fccfb` | RAM-07: código (métricas, nulos Besag-Clifford, agregação) e workflow |
| 30/11 20:35 | `dcf60dfe2b` | `851262772d` | RAM-07: nulos e agregação (Actions) |
| 30/11 17:37 | `397f30fed6` | `61ed9d189e` | RAM-07 T1: as 6 métricas pré-registradas caem fora dos 1000 nulos (V0, aguardando auditoria externa) |
| 30/11 17:41 | `f522992d94` | `ca766f31f9` | RAM-07: tabela dos nulos (nulos_T1.csv) para auditoria externa |
| 30/11 18:17 | `9dc6002ec0` | `4f1cc84ad6` | README em inglês, START-HERE com tarefas abertas, README atualizado |
| 30/11 18:17 | `eb059269c6` | `90cb813cf9` | README.en: redação calibrada para RAM-06 (não refutado, não idêntico) |
| 30/11 18:36 | `a4821f6591` | `79c4a65d0c` | Títulos e perguntas em inglês nas entradas (campo en) e CATALOG.en.md gerado automaticamente |
| 30/11 21:13 | `2f9b0f7571` | `4243e1bfdf` | TETO-01: nova entrada (teto de acerto em faixas), vinda do Projeto Celsius; ids de 3 ou 4 letras; workflow de reexecução |
| 01/12 00:14 | `61a34fb989` | `761862aad5` | TETO-01: reexecução do script retrospectivo (Actions) |
| 30/11 21:15 | `2fd03dbd52` | `d2cd59ad24` | TETO-01: reexecução no GitHub reproduz dados e resultados do autor byte a byte |
| 30/11 21:23 | `33830399cd` | `cb718c3fb0` | TETO-01: LEIA-ME de auditoria e ficha atualizada (distinção entre pré-registro retrospectivo e prospectivo) |
| 30/11 21:26 | `15064fb1b4` | `52102eaf78` | TETO-01: planilha só com as abas de resultados; original v13 fica com o autor (hash registrado) |
| 30/11 21:35 | `4bc4c33393` | `37426add29` | TETO-01: formalização em Lean (lema central, faixa Δ, forma geral) + workflow |
| 30/11 21:37 | `e68a32d02f` | `9af62ee605` | TETO-01 Lean: mensurabilidade via união enumerável; nomes atualizados |
| 30/11 21:40 | `c1e27a99cd` | `aa86eeac12` | TETO-01 Lean: fixa toolchain v4.37.0-rc1 e o commit do Mathlib verificado |
| 30/11 21:47 | `be764c9cb5` | `7e12df96ad` | wip: TETO-01 Lean qualquer faixa + prob Δ |
| 30/11 21:55 | `3c05c7a72a` | `d4ada2644e` | TETO-01 Lean: qualquer faixa (deslocamento inteiro) e versão em probabilidade da largura Δ |
| 30/11 21:50 | `930e887772` | `d9988fe1e6` | wip: forma geral Δ em qualquer faixa |
| 30/11 21:58 | `3f1aacd952` | `9a5c38cf13` | TETO-01: FICHA e YAML citam o Lean (A1 coberta em parte; A2–A4 não cobertas; todas em V0) |
| 01/12 17:50 | `79aefc748b` | `a06288dd32` | validate.py: V3 exige Lean ou replicação na própria afirmação |
| 01/12 17:50 | `305dc13997` | `4b905c9743` | TETO-01: kit de auditoria da A1 (leitura dos enunciados em Lean) |
| 01/12 17:57 | `90d096d456` | `c2b5d5c724` | TETO-01: FICHA e YAML sem exagero sobre o Lean; kit atualizado |
| 01/12 18:25 | `8275321539` | `927746b3c4` | TETO-01: registra AU1 (André Mendes, Gemini), leitura do Lean da A1, com ressalvas |
| 01/12 18:37 | `4eff6fc0ae` | `5174787bb8` | TETO-01 AU1: conta, modelo e ausência do autor informados |
| 01/12 21:22 | `d34cc69e02` | `607f6de14d` | TETO-01: separa a parte formal da A1 na A5; AU1 vota na A5 |
| 01/12 21:29 | `97c54df78e` | `99ceabbe63` | PROTOCOLO: regra para afirmações provadas em Lean; validador e testes |
| 01/12 22:05 | `0c61aafc6e` | `2682c4fca0` | Revisão geral (1): cegueira definida, RAM-06/RAM-11 voltam a abertas, A5 sem voto da AU1, TETO-01 corrigida, dados de terceiros |
| 01/12 22:06 | `da10841919` | `9104d29502` | Revisão geral (2): RAM-07 com contas corretas e deriva declarada; fontes e evidências do catálogo |
| 01/12 22:08 | `8a48099a1d` | `c439c537b1` | Revisão geral (3): README pt/en, AUDITAR, START-HERE e CONTRIBUINDO atualizados; LICENSE |
| 01/12 22:08 | `09eabd71ca` | `7faffaca07` | Revisão geral (4): relatório da auditoria legada público; detalhes de FAR-01 e MAN-01 |
| 01/12 22:18 | `ed7148a988` | `ac12f30d48` | Revisão geral (5): correções do auditor cego do diff |
| 01/12 22:50 | `7928cf7536` | `01796c9808` | TETO-01: kit de auditoria da A5 (leitura do Lean que vota na A5) |
| 01/12 22:52 | `f2a1767cda` | `f67832b84e` | AUDITAR: aponta o kit da A5 |

A correspondência completa (40 caracteres) está em `HISTORICO-mapa.tsv`.

## Mudança de endereço (02/12/2026)

O repositório passou de `zuimleo/faros` para `farosscience/faros` (transferência pelo GitHub, que redireciona os endereços antigos). Os links foram trocados em todos os arquivos, exceto em cinco que são registros congelados, cujo conteúdo (e, nos kits, o SHA-256) não deve mudar:

- `analises/RAM-11/estabilizacao/PREREGISTRO.md` (pré-registro da T3) e a cópia `analises/RAM-11/kit-auditoria-T3/RAM11-T3-6-PREREGISTRO-T3-integral.md` (antes `RAM11-T3-1-PREREGISTRO-T3.md`; renomeada sem mudar o conteúdo em 02/12/2026, quando passou para a etapa 2 do kit);
- `analises/RAM-11/estabilizacao/RESULTADO.md` e a cópia `analises/RAM-11/kit-auditoria-T3/RAM11-T3-5-RESULTADO-T3.md` (idênticas byte a byte, como o kit afirma);
- `analises/TETO-01/kit-auditoria-A1/TETO01-3-FICHA-verificacao-formal.md` (kit já entregue a auditores).

Neles, `github.com/zuimleo/faros/...` continua levando ao mesmo lugar pelo redirecionamento.

## Kit da T3 refeito (02/12/2026)

O kit `analises/RAM-11/kit-auditoria-T3/` entregava na etapa 1 os pré-registros integrais, que citam números do autor: Ω e R_b do grafo real, o número de arestas, e resultados da T1, da T2 e da RAM-07. O Texto 1 dizia que o auditor só veria os números do autor depois, o que não era verdade. Nenhuma auditoria da T3 tinha sido feita com a versão anterior (0 votos), então o kit foi refeito:

- **Etapa 1:** `RAM11-T3-1-PREREGISTRO-T3-etapa1.md` e `RAM11-T3-2-PREREGISTRO-T1-etapa1.md`, gerados por `gerar_etapa1.py` a partir dos integrais. Cada trecho retirado está listado no script e marcado no texto como [RETIRADO: ...]; nada do método foi retirado. O script falha se algum trecho não aparecer exatamente uma vez e confere que nenhum dos números proibidos sobrou.
- **Etapa 2:** os integrais, renomeados para `RAM11-T3-6-PREREGISTRO-T3-integral.md` e `RAM11-T3-7-PREREGISTRO-T1-integral.md`, sem mudar o conteúdo (continuam idênticos byte a byte a `estabilizacao/PREREGISTRO.md` e a `../PREREGISTRO.md`, com os links antigos). O Texto 2 pede ao agente que confira que a diferença é só a dos trechos marcados.
- Textos 1 e 2, `ROTEIRO.md`, `SHA256SUMS`, `AUDITAR.md` e `site/kits.yaml` atualizados. Nas versões da etapa 1, os dois links do Actions apontam para `farosscience/faros`. Os registros congelados (`estabilizacao/PREREGISTRO.md`, `RESULTADO.md` e as cópias no kit) não mudaram.
- O `texto_votado` das auditorias da A4 passa a ser o commit desta versão do kit. Os resultados e a afirmação A4 não mudaram.


## RESULTADO da RAM-06 com nota de estado e regra entre RAM-06 e RAM-11 (02/12/2026)

- **Ensaio do autor (não vota):** em 02/12/2026 o autor rodou o kit da RAM-06 no ChatGPT gratuito (GPT-6), num iPhone com Safari, do começo ao fim, com os anexos aceitos. Não é auditoria, não entra em `AUDITORES.md` nem conta como voto. O ensaio mostrou o problema abaixo.
- **`analises/RAM-06/RESULTADO.md`** (o arquivo da etapa 2 do kit) ainda falava em "três auditorias externas cegas", "V2" e pergunta "resolvida", o que contradizia o estado desde a revisão geral de 01/12/2026 (aberta; A4 em V1, 2 de 3; AU5 não é cega). Ganhou no topo uma nota datada com o estado atual e as limitações (sensibilidade à ordem topológica, leituras A e B com 0% e 95% dos nulos abaixo do Ω real, ponteiro para a RAM-11; poder não estimado; "resolvida" = pelo critério pré-registrado). O texto antigo ficou, com os trechos superados marcados [SUPERADO]. O texto votado da A4 e os Textos 1 e 2 do kit não mudaram. Os votos AU3 e AU4 foram dados sobre a versão anterior do arquivo (o histórico do git a guarda).
- **Regra entre RAM-06 e RAM-11:** quem já fez a RAM-06 pode auditar a RAM-11 (T3) e o voto conta, declarando isso na entrega; quem fez a RAM-11 primeiro não vota na RAM-06. Escrita no `AUDITAR.md`, nos `ROTEIRO.md`, no `START-HERE.md` e no site. Enquanto o formulário não tiver uma pergunta própria, a declaração vai no primeiro campo, junto com o link.
- **ROTEIROs da A5 da TETO-01 e da T3 da RAM-11:** "de preferência chat temporário" trocado por "conversa nova, não temporária"; entrega pelo formulário do site, issue só como alternativa. Os `ROTEIRO.md` não estão no `SHA256SUMS`; os arquivos e textos entregues ao agente não mudaram.
- **Pergunta própria no formulário (02/12/2026, tarde):** os formulários pt e en ganharam a pergunta obrigatória "Antes desta auditoria, você já tinha feito outra auditoria do Faros sobre a RAM-06 ou a RAM-11?". O primeiro campo passou a aceitar só o link. Tirado dos textos o aviso provisório de escrever a declaração no primeiro campo; os arquivos `auditoria.py` e `resultados.json` que não ficarem na conversa compartilhada vão por issue. Nada que vai para o agente mudou (`sha256sum -c` OK).

## Memória desligada para a auditoria ser cega (02/12/2026)

- A leitura AU2 da A5 da TETO-01 (Pedro Lenhaioli, Claude Opus 5.5, veredito confirma) rodou com a memória e a personalização ligadas, e o auditor acha que havia contexto do Faros de auditorias anteriores na mesma conta. Fica registrada (`cega: false`) e não vota; a A5 continua em V0, sem nenhum voto. Transcrição em `analises/TETO-01/AU2/`.
- O PROTOCOLO (condição 1 de "cega", agente sem contexto) passa a explicitar que isso inclui memória e histórico de chats desligados, fora de Projetos e sem instruções personalizadas sobre o Faros. Desde 02/12/2026 isso é perguntado na entrega; ligado ou não declarado = não cega. Auditorias anteriores não foram perguntadas e ficam como estão; uma delas é revista se se souber que rodou com contexto.
- `AUDITAR.md`, os `ROTEIRO.md` dos kits (T3 da RAM-11 e A5 da TETO-01; no da A1, fora de uso, só o aviso do topo) e o site (regras e textos de entrega) explicam como desligar sem apagar conversas: no Claude, "Gerar memória a partir dos chats" e "Buscar e consultar chats"; no ChatGPT, "Memória" e "Consultar histórico de chats". A conversa continua normal (não temporária), para ter o link, e as opções são religadas depois. Os `ROTEIRO.md` não estão nos `SHA256SUMS`; nada do que vai para o agente mudou.

## Memória: só para quem já falou do Faros com o assistente (03/12/2026)

- A regra de 02/12 (memória e histórico desligados para todos) foi trocada: desligar só é exigido quando aquela conta já tinha conversado sobre o Faros com aquele assistente (por exemplo, numa auditoria anterior). Na primeira conversa sobre o Faros não há o que vazar. Continua valendo para todos: fora de Projetos e sem instruções personalizadas sobre o Faros. Motivo: o mesmo vazamento fica coberto com um passo a menos para quem é novo, e a condição é declarada como as outras (conta própria, não abriu o repositório).
- Os formulários pt e en ganharam duas perguntas obrigatórias (9 e 10): se já tinha conversado sobre o Faros com o assistente nesta conta e, se sim, se a memória e o histórico de chats estavam desligados (Não se aplica / Sim, estavam desligados / Não, estavam ligados). Conversa anterior com memória ligada, ou sem resposta: não cega.
- A AU2 da TETO-01 continua não cega pela regra nova (já havia contexto do Faros na conta, com memória ligada).
- Conta como "conversar sobre o Faros" qualquer auditoria anterior do Faros ou ter falado do projeto ou do autor. AUDITAR ("Como uma entrega é registrada", item 5) diz como ler as perguntas 9 e 10 juntas e o que fazer com respostas contraditórias. "Não fale do Faros antes" passa a ser "nesta conversa, antes de colar o Texto 1".
- Texto mudado em PROTOCOLO.md, AUDITAR.md, ROTEIROs da T3 e da A5 (e aviso da A1) e site. Nada do que vai para o agente mudou.


## Kit da RAM-07 (03/12/2026)

A RAM-07 ganhou o kit de auditoria da A1, em `analises/RAM-07/kit-auditoria-A1/`, no formato dos kits da RAM-11 T3 e da TETO-01 A5 (ROTEIRO, arquivos numerados, Textos 1 e 2, SHA256SUMS), e o cartão no site com o botão "Começar" (antes: "Kit ainda não pronto").

- **Etapa 1, sem números do autor:** `RAM07-A1-1-PREREGISTRO-etapa1.md`, gerado por `gerar_etapa1.py` a partir do pré-registro integral, com o número de nós e de arestas retirado e marcado [RETIRADO: ...]; o script confere que nenhum resultado sobrou. O agente calcula M1 a M6 no real, refaz a cadeia até x\* e 2 nulos sorteados por ele (`SystemRandom`).
- **Detalhe que não está no pré-registro:** a lista de x\* é ordenada antes de cada nulo (`sorted(x)` em `rodar.py`). O Texto 1 declara isso para que as cadeias possam bater, e o Texto 2 pede que o auditor avalie.
- **Etapa 2:** cópias byte a byte de `nulos_T1.csv`, `resultados.json`, `RESULTADO.md` e `PREREGISTRO.md`. O Texto 2 pede o teste refeito do zero, a deriva entre 5 e 10 × m e o que ela faz com o tamanho do efeito, e a distância entre o texto da pergunta e a análise.
- **Ensaio** (agente sem contexto, operado pelo autor, não vota): etapa 1 em cerca de 21 min com execuções de até ~110 s; real, x\* e os nulos 345 e 613 idênticos ao autor (M6 do real diferiu só no último dígito de ponto flutuante). Ver `ENSAIO.md` no kit.
- O `texto_votado` das auditorias da A1 é o commit em que este kit entrou.

## Kit da RAM-07: correções do ensaio (03/12/2026)

Com a RAM-07 ainda em 0 votos, os achados do ensaio cego foram corrigidos antes de qualquer auditoria externa:

- **A1** (entries/RAM-07.yaml): passou a citar M6 (assortatividade mais negativa), que também passa, e diz que as comparações valem contra este nulo e que M3 é confirmatória informada. A nota de estado registra a mudança.
- **RESULTADO.md:** nota datada no topo e marcas [CORRIGIDO], sem apagar o texto original: "pelo menos 9 desvios-padrão" (M6 fica a 8,99), "quatro vezes mais" laços (4,4) e a falta de M6.
- **PREREGISTRO.md:** seção "Desvios registrados", com o D1: a lista de x\* é ordenada antes de cada nulo (estava só em `rodar.py`).
- **Kit:** arquivos 1, 5 e 6, Textos 1 e 2, ROTEIRO, ENSAIO e SHA256SUMS refeitos. O Texto 2 pede que o auditor confira as correções, em vez de achar erros já corrigidos. A primeira versão do kit (`4607f92`) não teve auditoria; o `texto_votado` da A1 passa a ser o commit desta versão.
- Nenhum número nem a resposta mudaram.

## TETO-01: caso gaussiano em Lean (03/12/2026)

O caso gaussiano da A1 foi formalizado no mesmo `analises/TETO-01/lean/Faros/Teto01.lean`
(teorema novo, sem mudar os 13 anteriores): `acerto_gaussiano_faixa_real` dá a medida
produto do acerto, como número real, igual a `Pstar (σ/Δ) (β/Δ)` para erro `gaussianReal β σ²`,
`σ > 0`, em qualquer faixa `[nΔ, nΔ+Δ)`; passa pela forma intermediária `forma_geral_Δ_fatias`,
válida para qualquer lei. Sem `sorry`, `#print axioms` para cada teorema novo, só axiomas
padrão; iterado no branch `teto01-gauss` e levado à main só na versão verde. O que fica fora
está na FICHA ("Caso gaussiano") e na evidência da A1. Auditor cego (agente sem contexto):
aprovado com ressalvas, todas corrigidas antes do commit. Nenhum nível mudou. O kit da A5 e o
`enunciado_formal` (3c05c7a) não mudaram.

## TETO-01: afirmação A6 e kit de leitura (03/12/2026)

A parte formal do caso gaussiano ganhou afirmação própria, a A6, no molde da A5: o texto diz o
que `acerto_gaussiano_faixa_real` e `acerto_gaussiano_faixa` enunciam (Δ > 0, n inteiro, β real,
σ > 0, posição uniforme na faixa fixa, erro normal, medida produto, acerto por piso) e nada além;
a lista do que fica fora está na evidência. `enunciado_formal` fixado em 53971a4, o commit da
execução verde 47034296473. Kit de leitura em `analises/TETO-01/kit-auditoria-A6/` (ROTEIRO,
arquivos 1 e 2, Textos 1 e 2, SHA256SUMS); a evidência só entra no Texto 2. No site, a A6 entra
na lista de auditorias abertas, sem destaque. Nenhuma leitura foi feita antes da A6 existir. Em V0, 0 votos.

## RAM-10 pausada; A2 auditada (03/12/2026)

A RAM-10 passou a **pausada** (a parte medida; não descartada). Na forma escrita, a pergunta é em grande parte respondida pela literatura (afirmação A2, V0). A versão reformulada, com o c de Tokunaga do HydroRIVERS contra árvores de percolação invasiva sobre ruído no mesmo contorno, não teve pré-registro aprovado: as versões 0.1, 0.2 e 0.3 foram reprovadas por três auditorias cegas. O bloqueante da terceira é que o piso de área não está ligado ao número de bacias que existe de fato. A conta de precisão (DP de c ≈ 0,40 entre redes reais, cerca de 80 bacias válidas, semi-largura ≈ 0,13) mostra que "equivalente", a previsão, só sairia com diferença real menor que cerca de 0,07.

- A tentativa T2 virou o beco sem saída B1, com o que seria preciso para retomar (contagem de candidatas e etapa 0 antes de qualquer topologia; precisão com o n real; ressalvas da terceira auditoria; nova auditoria cega).
- `analises/RAM-10/proposta-T2/`: a v0.3 do pré-registro (marcada como proposta não aprovada) e os relatórios das três auditorias (rodadas 1 e 2 só em resumo; a 3 na íntegra). Nenhum dado de rio foi baixado.
- A2 e `LITERATURA.md` passaram por auditoria cega das fontes (inclusive Kirchner 1993, Li et al. 2026 e Morris e Roberts 2025): aprovadas com ressalvas de texto, aplicadas. A A2 ficou mais estreita ("uma bacia isolada"; objeções a Kirchner citadas; números de Zanardo com o escopo certo; transferência para o HydroRIVERS não estabelecida). Corrigida uma atribuição errada a Costa-Cabral e Burges 1997. Os números de Kirchner 1993 continuam sem segundo leitor. Relatório em `analises/RAM-10/AUDITORIA-A2.md`.
- O branch `proposta/ram10-v0.3` fica como estava.

## TETO-01: primeira leitura cega da A5 (04/12/2026)

A AU3 da TETO-01 (Clara Garcia, GPT-6.2 segundo o próprio agente, kit da A5, `texto_votado` 01796c9) é a primeira leitura cega da A5: **confirma** na etapa 1, mantido na etapa 2. A conta já tinha conversado sobre o Faros, e a memória e o histórico de chats estavam desligados (perguntas 9 e 10), por isso conta como cega. Link conferido no navegador em 04/12/2026 (`analises/TETO-01/AU3/CONFERENCIA.md`). Com a compilação verde no Actions, a A5 sobe a **V1** (PROTOCOLO, "Afirmações provadas em Lean"); faltam 2 leituras cegas para o quórum. Ressalvas: uma leve e interpretativa no texto da A5 ("modelo da independência", lido como a construção produto; não muda o veredito); as demais são sobre os comentários do `.lean` e sugestões para a lista do que fica fora.

## TETO-01: reserva do enunciado_formal da A5 (07/12/2026)

O `enunciado_formal` da A5 (V1, um voto cego) aponta para `3c05c7a`, que ficou fora da `main` com a reescrita de 01/12/2026 e pode ser apagado pela coleta de lixo do GitHub. Nada do que foi votado mudou: o texto da A5, o link e o voto da AU3 continuam iguais. Conferido em 07/12/2026: o `Teto01.lean` tem o mesmo blob (`1231ee27`) em `3c05c7a`, em `d4ada26` (na `main`) e na cópia do kit da A5; a pasta `analises/TETO-01/lean` é a mesma árvore em `3c05c7a`, `d4ada26` e `8300dd2`. A evidência da A5 ganhou a cópia de reserva em `d4ada26` e a execução verde em `8300dd2` (46792659095), porque o `d4ada26` não tem execução própria. Uma tag em `3c05c7a` não é recomendada: esse commit ainda contém os dois arquivos de dados de terceiros que a reescrita tirou. Se `3c05c7a` sumir, o caminho previsto é rodar o Lean em `d4ada26` e passar o `enunciado_formal` para lá, com o mesmo blob.

## RAM-08 pausada antes do pré-registro (07/12/2026)

A RAM-08 (lemas contra arquivos no Mathlib) passou a **pausada**, antes de baixar qualquer dado. A revisão da literatura (`analises/RAM-08/LITERATURA.md`) não achou quem tenha calculado ordem de Strahler ou razão de bifurcação do Mathlib em nenhum dos dois níveis; os dois grafos no mesmo commit já existem publicados (Li et al. 2026, commit 534cf0b), mas o grafo de módulos do conjunto de dados não bate com o do artigo. A conta de viabilidade (`analises/RAM-08/VIABILIDADE.md`) mostrou que o critério escrito tende a dar "sim" pelo desenho do teste e pelo tamanho dos grafos, não pela estrutura: o ramo "um fora e o outro dentro" compara significâncias de testes com poder muito diferente, e a resolução da diferença de escores z depende do número de nulos e da construção do nulo.

- Tentativa T1 (literatura e viabilidade) e beco sem saída B1, com o que seria preciso para retomar (definir as arestas do grafo de declarações e a "espessura" de um lema; emendar o critério para uma estimativa com margem; réplicas com muitas raízes; nulo fixado; conferir os dados; nova auditoria cega).
- Auditoria cega dos dois arquivos (agente sem contexto, fontes abertas por ele, contas refeitas): aprovada com ressalvas, sem bloqueantes; ressalvas aplicadas. Relatório em `analises/RAM-08/AUDITORIA.md`.
- As fontes foram lidas por resumo da ferramenta de leitura (dois leitores), nenhuma no texto integral.

## TETO-01: enunciado_formal da A5 passa para d4ada26 (07/12/2026)

O Lean rodou no próprio `d4ada26` (execução #14, https://github.com/farosscience/faros/actions/runs/47906672986, disparada à mão numa ref que aponta para ele): verde, 13/13 `#print axioms` só com `propext`, `Classical.choice` e `Quot.sound`. Com a compilação no mesmo commit, o `enunciado_formal` da A5 e o da entrada saíram de `3c05c7a` [SUPERADO] e passaram para `d4ada26`, na `main`. O arquivo é o mesmo (blob `1231ee27`), então o texto da A5, o `texto_votado` e o voto da AU3 não mudam. Os trechos dos logs das execuções 47906672986, 46549155094 e 46792659095 estão em `analises/TETO-01/execucoes-lean/`. Com isso, nenhuma evidência viva depende mais de `3c05c7a`. O commit ainda contém os dados de terceiros que a reescrita tirou, e o pedido para removê-lo fica com o ticket #5087421 do GitHub Support, aberto pelo autor na conta zuimleo depois da reescrita (número declarado pelo autor; o ticket não é público).

## Triagem de viabilidade das perguntas RAM-01 a RAM-05 e RAM-09 (07/12/2026)

`analises/TRIAGEM-RAM.md`: para cada pergunta, as unidades independentes de verdade, se a literatura já responde e o desfecho provável do critério como está escrito; sem baixar dados, sem pré-registro e sem mudar o estado de nenhuma entrada. Classificação: RAM-01 e RAM-02 viáveis com emenda (as duas precisam de uma regra, fixada antes, para escolher ou validar o protocolo de medida, porque o método move α em ~2 unidades); RAM-03 viável com emenda (tamanho com margem, não só diferença); RAM-04 com muro parecido (colinearidade dos preditores); RAM-05 no mesmo muro (uma unidade de exposição por lado); RAM-09 viável como está. Recomendação: RAM-01 junto com a RAM-02, depois de uma etapa 0 barata (contagem por espécie, Treegraph no texto integral, raio sem correção no zip). Auditoria cega: aprovada com ressalvas, sem bloqueantes; aplicadas.

## LTS-01: pré-registro (07/12/2026)

Pergunta nova, **LTS-01**: numa amostra sorteada dos problemas que o Left to Solve conta como problemas em aberto resolvidos com enunciado conferido, em quantos o enunciado em Lean diz o que a conjectura original pedia? População restrita, por metadados, a conjecturas da OEIS com enunciado Lean de até 600 caracteres no commit `b4fa886` de lefttosolve2/open-math-agents (2.345 problemas; hash da lista no pré-registro). O pré-registro (`analises/LTS-01/PREREGISTRO.md`) foi escrito antes de qualquer sorteio e sem abrir nenhum enunciado; a v0.1 foi reprovada por uma auditoria cega de desenho e corrigida; a v0.2 foi aprovada com ressalvas por uma segunda, aplicadas na v0.3 (`AUDITORIA-desenho.md`). O sorteio (n = 10) depende da rodada 6727646 do drand (14/12/2026, 15h00 UTC) e de uma emenda do protocolo com um tipo de leitura próprio para fidelidade de enunciados. Nenhuma afirmação ainda.

## RAM-01/02: etapa 0 (07/12/2026)

`analises/RAM-01/ETAPA0.md`: só a checagem de viabilidade de `analises/TRIAGEM-RAM.md`; sem α, sem pré-registro e sem mudar o estado das entradas. Dados lidos pelo Actions (`ram01-etapa0.yml`, disparo manual; o contêiner não alcança o Zenodo). (1) Árvores por espécie nas 835 da área de estudo: bordo-sicômoro 541, freixo 85, aveleira 67, carvalho 37, pilriteiro 26 (perto do limite), bordo-campestre 2 (sem intervalo), sem espécie 77 (fora). (2) Treegraph lido pela tese da primeira autora (o artigo não abriu): Wytham entra (554 árvores); mede razão de áreas e o expoente do raio do WBE, só com pai > 10 cm; as 8 árvores medidas à mão são de Milton Keynes e as medições não foram achadas publicadas. (3) Zip de 39,5 GB: 8.762 QSMs (876 árvores, ~10 repetições cada), formato TreeQSM 2.0, sem raio antes da correção, mas com os pontos guardados. Conclusão **(b)**: sem referência externa para Wytham; critério interno defensável com ressalva (concordância entre TreeQSM, raio reajustado dos pontos e Treegraph, só onde concordam, com as nuvens simuladas de Wytham da tese como complemento para o viés comum). Auditor cego: aprovado com ressalvas, nenhuma bloqueante; aplicadas.

## LTS-01: leitura_fidelidade no protocolo (07/12/2026)

Antes do sorteio, como pede o pré-registro (seção 8 e seção 11, item 3), o PROTOCOLO ganhou a seção "Leituras de fidelidade": afirmação com o campo `fidelidade` (Lean lido fixado num SHA completo, fonte original por link, trecho e versão, prazo), tipo `leitura_fidelidade` (etapa 1 só com o Lean e a entrada original; etapa 1b "já resolvido antes" depois do voto; revisão de fora e prova só na etapa 2), um voto não sobe nível (V0 até o quórum, V2 só com quórum, sem V1 nem V3), quórum 3 de 3 ou 4 de 5, até 5 votos, um por leitor, `sem_quorum` depois do prazo (31/03/2027 para a LTS-01, fixado no validador), item refutado sem beco sem saída, pergunta só aberta ou resolvida, com relatório agregado. Schema, `validate.py` e testes (`test_validate.py`) acompanham. Modelo de kit sem item real em `analises/LTS-01/kit-modelo/`; ensaio com item inventado e estimativa em `analises/LTS-01/ENSAIO-E-ESTIMATIVA.md`. Auditoria cega contra o pré-registro: aprovado com ressalvas, aplicadas, e aprovado na segunda rodada (`analises/LTS-01/AUDITORIA-emenda.md`). Nada do pré-registro mudou.

## LTS-01: workflow do sorteio (07/12/2026)

Antes da rodada, como pede o pré-registro (seção 5 e seção 11, item 4): `.github/workflows/lts01-sorteio.yml` (só manual, só na main, sem entradas) e `analises/LTS-01/sorteio-ferramentas/`. O script busca a rodada 6727646 da cadeia padrão em quatro relays, recusa rodar antes de 14/12/2026 15h00 UTC, verifica a assinatura BLS com duas implementações publicadas (py_ecc e o cliente oficial drand-client, as duas também recusando a assinatura com um bit trocado), chama o `sortear.py` pré-registrado sem alteração (SHA-256 conferido), confere população 2.345 e o hash da lista e grava em `analises/LTS-01/sorteio/` as respostas brutas, a verificação, a saída e os hashes. A alternativa quicknet não está implementada (exige desvio datado). Testes com a rodada 1000 e uma lista inventada (`lts01-sorteio-teste.yml`). **SHA-256 de `sorteio_drand.py` fixado antes da rodada: `587924e9f8e180eacb058eca9a9f7a8fc12dec432e14fe5e49e95e75c9a978bc`.** Auditor cego: aprovado com ressalvas, sem bloqueantes; ressalvas aplicadas (LEIA-ME da pasta). O sorteio não rodou.

## RAM-01: a tese do Treegraph responde? (07/12/2026)

`analises/RAM-01/LITERATURA-TESE.md`: tabelas 5.2 e 5.3 da tese de W. Yang (UCL Discovery 10204226) extraídas pelo Actions (`ram01-tese.yml`, disparo manual; execução 47950408353). Wytham, pai > 10 cm, Treegraph: razão de áreas mediana (α = 2 fixo) 1,27 freixo, 1,26 carvalho, 1,25 aveleira, 1,16 bordo-sicômoro, 1,14 pilriteiro, 0,76 bordo-campestre (2 árvores). A tese não estima α, não dá n por espécie e não diz como o "IC 95%" é calculado (pela largura, provavelmente a dispersão dos nós). Resposta à RAM-01: **em parte, e pequena**; não proposta como "respondida pela literatura"; estado da entrada não mudou. Razão > 1 em α = 2 quer dizer α > 2 no nó: indício independente contra a A2 (α ≈ 2). Auditor cego: aprovado com ressalvas, uma bloqueante (o sentido da relação estava invertido); todas aplicadas.

## RAM-01/02: a tese do Treegraph entra como fonte (07/12/2026)

A tese de W. Yang (UCL, 2024) entrou como fonte da RAM-01 e da RAM-02, com nota datada: cobre o teste de α = 2 por espécie em Wytham, só com pai > 10 cm e raios do Treegraph (medianas da razão de áreas acima de 1 nos grupos com mais árvores, se a mediana for sobre os nós, o que a tese não diz, pelo menos metade dos nós com α > 2 ou sem solução); não estima α, não dá n por espécie nem o método do "IC 95%", não faz bootstrap por árvore, não fixa janela, o Treegraph não foi validado em Wytham e o conjunto de árvores é outro (554 contra 835). Na RAM-02 a tese é só contexto: não varia a janela. Estado e níveis sem mudança. Decisão do autor: sem pré-registro da RAM-01/02 por ora; retomar só com critério que acrescente algo (galhos finos, ou α estimado com validação do método). Ver `analises/RAM-01/LITERATURA-TESE.md`, seção 6.

## Entrada nova do site: entender, querer, conseguir (08/12/2026)

- **Página inicial:** faixa no topo inspirada na capa (o facho atravessando a grade de pontos, SVG em linha), logo do farol no cabeçalho de todas as páginas e favicon (de `marca/`), preto e branco, contraste alto no claro e no escuro, nada carregado de fora. Logo abaixo, "Faros em 1 minuto" (pt/en), sem dizer que os auditores não se conhecem. Depois, o destaque da LTS-01: antes do sorteio, a chamada; com `analises/LTS-01/sorteio/sorteio.txt` publicado, "sorteados, kits em preparação"; com kits `LTS-01-A<n>` no `site/kits.yaml`, a lista dos itens com "x de 3 juízes". O `site.yml` republica o site depois do workflow do sorteio (`workflow_run`, só leitura).
- **Kits de leitura (TETO-01 A5 e A6; e os da LTS-01, quando existirem):** botão "Copiar tudo" = um aviso + o Texto 1 sem mudança + os arquivos da etapa 1 colados (A5 ~23 mil caracteres, A6 ~35 mil). Nada da etapa 1b nem da 2. Os arquivos continuam disponíveis para quem preferir anexar. Suporte a uma etapa 1b (modelo da LTS-01). RAM-06, RAM-07 e RAM-11 aparecem como "opção avançada".
- **Conversa preenchida por endereço** (`chatgpt.com/?q=`, `claude.ai/new?q=`): testada no navegador do app, **não confiável** (HTTP 414 com o tamanho da A6 nos dois; no ChatGPT a mensagem é enviada sozinha). Não entrou no site. Registro em `site/TESTE-CONVERSA-PREENCHIDA.md`.
- **Declarações na conversa:** o gerador acrescenta `site/perguntas-finais.txt` no fim do texto da etapa 2 de todo kit, depois do formato de resposta (portanto depois do voto, nos kits em que o voto é a etapa 1 ou a 2). As respostas ficam na conversa compartilhada. Regra de registro em AUDITAR.md, "Como uma entrega é registrada", item 6. O formulário passa a ter um campo só (o link) quando o autor tirar as outras perguntas.
- **Ensaio** (agentes sem contexto, não vota) em `site/ENSAIO-ENTRADA-2026-12-08.md`. **Auditor cego:** aprovado com ressalvas; 4 bloqueantes de texto corrigidos antes do push (chamada da LTS-01 sem dizer que o estudo confere se os problemas foram resolvidos; frase das perguntas finais que podia ser lida como "não corrija a etapa 1"; "é um campo só" antes de o formulário mudar; item 6 sem afrouxar a regra de 03/12). Nada mudou no pré-registro da LTS-01 nem na emenda c0820ed.
- Testes novos: `scripts/test_site_kits.py` (roda no validar.yml).

## Página inicial para quem usa IA mas não é cientista (08/12/2026, tarde)

- **Motivo:** num teste real, uma pessoa leiga que usa IA todo dia leu o "Faros em 1 minuto" e travou no destaque da LTS-01 e nas regras, sem perceber que quem faz a leitura é a IA dela.
- **Página inicial:** logo depois do "Faros em 1 minuto", o bloco "Como participar (sem saber matemática)" (pt/en): 4 passos no fluxo real do kit ("Copiar tudo"; colar numa conversa nova; "A etapa 1 terminou", Texto 2 e as perguntas do fim; compartilhar e colar o link no formulário), tempo "talvez 10 a 20 minutos (estimativa a partir de um ensaio feito com agentes; não medido com pessoas)" e botão "Começar" para o kit da TETO-01 A5 (`participar` no `site/kits.yaml`; se fechar, o primeiro kit de leitura aberto). Destaque da LTS-01 em linguagem simples ("um site onde agentes de IA resolvem problemas de matemática"; "a pergunta que a IA provou é mesmo a pergunta original?"; "uma pergunta trocada não quer dizer que a resolução anunciada esteja errada"), termos técnicos num bloco fechado. Critério escrito antes e contagem de votos num bloco fechado "Como funciona por dentro". O aviso do piloto (auditores convidados que conhecem o autor) continua visível.
- **Página dos kits de leitura:** "Antes de começar" visível (conversa nova e normal, conta própria, fora de Projetos e sem instruções sobre o Faros; memória desligada se a conta já falou do Faros; condição extra do kit, como "já fez a A5"; não falar do Faros antes de colar, não abrir o repositório, busca na web e execução de código desligadas); as regras completas, o que conta como voto e a sugestão de família de modelos ficam em "Como funciona por dentro", fechado. As regras não mudaram; os textos colados e o texto2.txt são os mesmos.
- **Ensaio** (agente sem contexto, agindo como leigo que usa IA mas não sabe o que é Lean; não vota): entendeu que não precisa entender a matemática e descreveu os passos certos; travou em "sobe", "becos sem saída", "crédito" (soa como pagamento), "estão saindo de lá" e no tempo contraditório entre página inicial e kit; corrigidos. Restam, anotados: títulos dos cartões com jargão (vêm das entradas), "votos cegos" sem explicação no cartão, três botões "Começar" seguidos, não saber quando a resposta terminou além da linha VEREDITO, achar o menu da memória.
- **Auditor cego:** rodada 1 reprovado com 3 bloqueantes, todos corrigidos: (1) a condição extra da A6 ("já fez a A5") e a definição ampla de "já conversou sobre o Faros" tinham ido para o bloco fechado; (2) "não fale do Faros antes de colar" e "busca/execução desligadas" não estavam visíveis; (3) "uns 15 minutos, quase todo esperando a IA" sem base (o ensaio de 08/12 é só de agentes e a maior parte do tempo é humana). Ressalvas aplicadas: "a pergunta conferida por eles"; ressalva sobre a resolução visível; "memória" nas perguntas do passo 3; piloto visível; aviso en dos textos em português.
- **Rodada 2 do auditor cego:** aprovado com ressalvas, sem bloqueantes. Ressalva para depois: os kits da LTS-01 têm etapa 1b com busca livre, e "Antes de começar" manda desligar a busca; antes de publicá-los, trocar por "desligue até a etapa 1 terminar".

## Conferência indireta do Texto 1 (08/12/2026)

No app Claude, o texto longo do "Copiar tudo" vira anexo, e anexos não aparecem na conversa compartilhada: na primeira entrega pelo fluxo novo (TETO-01, kit da A5, recebida em 08/12/2026) o Texto 1 não pode ser lido no link. O AUDITAR.md ganhou o item 7 de "Como uma entrega é registrada": nesse caso, a conferência do Texto 1 pode ser indireta, com três condições (Texto 2 e perguntas do fim idênticos ao kit; resposta da etapa 1 com a estrutura do Texto 1 e citações do .lean que batem com o `texto_votado`; declaração escrita da pessoa de que colou o "Copiar tudo" sem alteração e nada mais) e uma limitação declarada (não detecta um Texto 1 alterado que mantenha formato e .lean, nem algo acrescentado que não apareça no link). A regra entra neste commit, antes do commit que registra a entrega; o autor declara que a decidiu sem conhecer o voto dela (quem conferiu o link foi o assistente que faz os registros, instruído a não dizer o veredito antes do registro), o que o repositório não prova. O texto foi redigido pelo assistente de IA que faz os registros, que conhecia o voto, a partir das três condições do autor; isso está dito no próprio item. Revisado por auditores cegos em quatro rodadas: as três primeiras reprovadas por bloqueantes de texto, todos aplicados (de onde vem a declaração da condição 3 e o que ela cobre; anterioridade só pela ordem dos commits, com o resto dito como declaração, inclusive quem redigiu; limitação explícita; escopo só no Claude, com o Texto 1 não visível, sem anexos extras nem outras mensagens com conteúdo oculto; regra de fim pelo horário da conversa); a quarta aprovada com ressalvas, aplicadas. Os itens 2 e 3 ganharam uma frase cada: o item 2 escreve a prática de comparar os Textos visíveis com o kit (desconsiderando formatação), e o item 3 diz que um Texto 1 ilegível no link conta como não mostrar as duas etapas, salvo no item 7. Sugestões não aplicadas aqui, porque mudam o kit ou o fluxo: pedir, nas perguntas do fim, que a IA transcreva a primeira e a última frase da primeira mensagem; dividir o "Copiar tudo" para o Texto 1 ficar visível.

## Ensaio do kit da A5 no Sabiá, da Maritaca AI (09/12/2026)

- **Ensaio do autor (não vota):** em 09/12/2026 o autor rodou o kit da A5 da TETO-01 no Sabiá (chat.maritaca.ai; modelo declarado pela IA: S5), pelo "Copiar tudo" e depois o Texto 2 do site. Não é auditoria, não entra em `AUDITORES.md` nem conta como voto. Registro, link e conferência em `analises/TETO-01/ensaios/ENSAIO-A5-maritaca-2026-12-09.md` (o veredito não é repetido no repositório nem no site).
- **O que mostrou:** as duas etapas na ordem e o Texto 2 idêntico ao do site; o Texto 1 colado virou anexo ("mensagem_1.txt") e não aparece no link, como no Claude. A correção do fluxo do "Copiar tudo" precisa cobrir também o Sabiá.
- **Site:** o Sabiá entrou na lista de assistentes dos kits de leitura (A5 e A6, "Como participar" e "Participe agora, sem baixar nada"), com a nota de que foi testado em ensaio pelo autor só no kit da A5 e de que, por enquanto, uma entrega feita nele ainda não conta (o Texto 1 colado não aparece no link, e o item 7 do AUDITAR vale só para o Claude). Os kits que rodam código não mencionam o Sabiá: não foi testado neles. Auditor cego: rodada 1 reprovada (o site convidava a usar um caminho cuja entrega hoje não conta; "nos kits de leitura", no plural, exagerava), corrigida; rodada 2 aprovada com ressalvas, sem bloqueantes. Nenhum texto colado pelo auditor mudou (`arquivos/` do site gerado idêntico).

## Recibo do "Copiar tudo" (09/12/2026)

- **Problema:** o texto do "Copiar tudo" vira anexo oculto no link compartilhado. Isso foi visto no Claude (entrega do Tiago, 08/12) e no Sabiá (ensaio de 09/12). No teste de 09/12, com conta logada, aconteceu também no ChatGPT ("Markdown colado.md"). Assim o Texto 1 e o .lean não podem ser lidos no link.
- **Correção:** o Texto 1 e os arquivos dos kits não mudaram. Mudou só o aviso que o site põe antes do Texto 1: a IA deve começar a resposta com um bloco RECIBO. Ele traz o código do kit (`FAROS-<kit>-` + 8 dígitos do SHA-256 do Texto 1 e dos arquivos colados), o código de fim (6 dígitos seguintes, que só aparecem na última linha colada), o número de linhas do .lean e, para 3 âncoras citadas no aviso, a linha não vazia seguinte. Valores esperados: `python scripts/gerar_site.py --recibo <kit>`. Regra de conferência para qualquer assistente: AUDITAR, item 8 (o que basta, o que não basta, limitação). O item 7 continua valendo para entregas no Claude sem RECIBO, feitas antes da publicação deste commit no site. As linhas eram pedidas por número na primeira versão. Viraram âncoras depois do ensaio com agente: contar linhas num chat é frágil.
- **Teste** (`analises/TETO-01/ensaios/TESTE-RECIBO-2026-12-09.md`, não vota): Claude, ChatGPT e Sabiá, com conta logada e colagem manual. O colado ficou oculto no link nos três, e o RECIBO saiu correto nos três, com a versão anterior das âncoras (que ainda incluía cabeçalhos). As âncoras publicadas não foram testadas de novo; o mecanismo é o mesmo.
- **Site:** "só compartilhe depois de responder às perguntas da IA" nos passos e no fim do texto da última etapa (`site/perguntas-finais.txt`). Saiu a ressalva de que uma entrega no Sabiá ainda não conta. O texto do tamanho do colado explica o RECIBO. Nos kits com etapa 1b (LTS-01), o pedido para desligar busca e execução de código vale "até a etapa 1 terminar".
- **Kit-modelo da LTS-01:** ROTEIRO e LEIA-ME com a busca desligada até a etapa 1 terminar (a pessoa cola a entrada inteira da OEIS quando a IA pedir), o RECIBO e "só compartilhe depois de responder".
- Testes novos em `scripts/test_site_kits.py`: código, código de fim só na última linha, âncoras e respostas únicas, aviso sem as respostas, Texto 1 sem mudança.
- **Auditor cego:** a rodada 1 foi **reprovada**, com 3 bloqueantes, todos corrigidos. (A) A limitação do item 8 prometia demais: o código é só repetido do aviso, e o arquivo da afirmação não é conferido. (B) O corte do item 7 dependia desta entrada no HISTORICO. (C) O site dizia que o Sabiá escreve o recibo antes do teste dele, que depois foi feito e deu certo, com a versão anterior das âncoras. Ressalvas aplicadas: âncoras sem cabeçalhos nem `#print`; colado à parte pedido pelo kit (entrada da OEIS na LTS-01) anotado em vez de reprovar; as duas versões das perguntas do fim valem; entregas antigas no ChatGPT e no Sabiá continuam no item 3; a entrada da OEIS é colada sempre; testes de que o código muda com o texto e de que as âncoras não são comentários. Ressalva não aplicada: uma pergunta de declaração "colou sem alterar?". Ela mudaria o bloco DECLARAÇÕES; a limitação está escrita no item 8.
- **Corte do item 7:** vale o horário da execução "Site" deste commit. Publicado pela execução 48334467639 (commit 0b13fc5), concluída em **09/12/2026, 15:18:15 UTC** (12:18 em Brasília); o "Validar" foi a execução 48334467804. O site no ar foi conferido no navegador do app: o "Copiar tudo" da A5 tem o código, as âncoras e a linha de fim, e o aviso do Sabiá saiu. Uma conversa no Claude sem RECIBO e com a primeira mensagem antes desse horário cabe no item 7; depois dele, vale o item 3.


## Versões em inglês dos kits de leitura (09/12/2026)

- **PROTOCOLO, seção nova "Traduções dos textos de um kit":** a versão em inglês dos textos que vão para a IA (Textos 1, 1b e 2, arquivo da afirmação, aviso do "Copiar tudo", perguntas finais) é um texto votado próprio, ligado ao original por um `TRADUCAO.md` com os SHA-256 dos dois lados; só entra depois da tradução de volta por agente sem contexto e da comparação por auditor cego; votos em pt e en contam para a mesma afirmação, e ninguém vota duas vezes trocando de língua. O `.lean` não é traduzido. AUDITAR, item 9: como registrar uma entrega em inglês (VERDICT, RECEIPT, DECLARATIONS).
- **Traduzidos:** kits da A5 e da A6 da TETO-01 (Texto 1, Texto 2, afirmação com notação e glossário, ROTEIRO.en.md) e kit-modelo da LTS-01 (Textos 1, 1b e 2); `site/perguntas-finais.en.txt`. Recibo próprio da versão em inglês: `python scripts/gerar_site.py --recibo <kit> en` (A5: FAROS-TETO-01-A5-EN-3fdd2651, fim 248bf0; A6: FAROS-TETO-01-A6-EN-6c005faf, fim 858626). Os recibos em português não mudaram (A5 FAROS-TETO-01-A5-686f6948).
- **Site:** em `/en/`, os kits de leitura mostram e copiam os textos em inglês (`arquivos/<kit>/en/`); os modelos dos auditores aparecem em inglês; o aviso "só em português" ficou só junto dos kits avançados (RAM-06, RAM-11, RAM-07), que não foram traduzidos. Páginas em português dos kits ganharam só a frase contra votar de novo na outra língua.
- **Página inicial:** "Perguntas resolvidas até hoje: 0 de 14" virou a linha de andamento (pt e en): perguntas com auditoria aberta, votos cegos válidos registrados (quantos em afirmações sem kit aberto e a data do mais recente) e a frase de que nenhuma pergunta está resolvida enquanto o critério escrito antes não for cumprido por inteiro. Tudo calculado dos YAML.
- **Checagem:** tradução de volta sem contexto (só escolhas de palavra); auditor cego rodada 1 **reprovado** (3 bloqueantes: notação da A5 mais estreita que o original; aviso "só em português" junto da A5/A6 em inglês; contagem de votos sem explicação), rodada 2 **aprovado com ressalvas** com 2 condições (brecha na regra do defeito achado depois; pacote do auditor desatualizado), cumpridas. Detalhes em `analises/TETO-01/kit-auditoria-A5/TRADUCAO.md` (e A6, kit-modelo).
- Testes novos em `scripts/test_site_kits.py` (Copiar tudo en, recibo EN, nada em português fora do `.lean`, perguntas finais em inglês, SHA-256 do TRADUCAO.md).

## PAP-01: pré-registro e workflow do sorteio (09/12/2026)

Pergunta nova, **PAP-01**: numa amostra sorteada dos teoremas públicos do PaperLib (biblioteca Lean 4 de google-deepmind/formal-papers, commit `91adefe`) com "theorem" no título do docstring e que as anotações do próprio PaperLib dão como `exactMatch` de um resultado provado numa obra anterior a 1980, em quantos o enunciado em Lean diz o que o teorema clássico diz? População de 7.345 por metadados do catálogo não oficial JosiahPark/paper-lib-entire-catalog (commit `34060a3`), sem abrir nenhum título nem enunciado; mede a taxa de erro do rótulo `exactMatch` (mais da metade dos candidatos fica fora por ser `closeMatch` e afins, declarado como viés). n = 10 e 40 de reserva; rodada **6721886** do drand (12/12/2026, 15h00 UTC) com assinatura BLS verificada no Actions; regra objetiva para escolher o enunciado clássico; `leitura_fidelidade`, quórum 3 de 3 ou 4 de 5, prazo 30/06/2027 (fixado no validador). O rascunho v0.1 (branch `proposta/pap01-v0.1`, bc40d8f) tinha dois testes falhando, corrigidos. Auditoria cega em duas rodadas (`analises/PAP-01/AUDITORIA-desenho.md`): aprovado com ressalvas, 3 + 2 bloqueantes de texto, todos aplicados antes deste commit. PROTOCOLO, "Leituras de fidelidade": o pré-registro da PAP-01 prevalece para a PAP-01, como o da LTS-01. Workflow de testes `pap01-sorteio-teste.yml`.

**SHA-256 fixados antes da rodada** (também na seção 12 do pré-registro): `sortear.py` `af4875b6deba523c8011d6d2c12737bf50735563772120bf996250640db64f4b`; `sorteio_drand.py` `897fce1fc9957e421e58207a8a404edd3dcd6ff1f5e0096520dc1fa6b256b558`; `pap01-sorteio.yml` `1e8589cb416033db5688a0fd52062828710a3a1dc6a36521d1d0e80d21904f69`. O carimbo é a execução do Actions deste commit na main, que tem de ser criada antes de 10/12/2026, 15h00 UTC. O sorteio não rodou.

## LTS-01: gerador dos kits (09/12/2026)

Antes do sorteio: `analises/LTS-01/kits-ferramentas/gerar_kits.py`, workflow manual `lts01-kits.yml` ("LTS-01 kits (gerador)"), testes em `lts01-kits-teste.yml`. Recusa se `analises/LTS-01/sorteio/` não existir e refaz a verificação do sorteio antes de escrever qualquer coisa (SHA256SUMS completo, `sorteio_drand.py` = `587924e9…`, assinatura BLS das respostas arquivadas por py_ecc e drand-client com controle negativo, `sortear.py` reproduzindo o `sorteio.txt` byte a byte). Itens ativos = os 10 primeiros da ordem menos os descartados; quem entra é sempre o próximo da ordem (além do 50º, a mesma conta). Descarte automático só por `.lean` ausente ou prova ausente no commit fixado (lidos nas árvores, sem rede); descarte à mão só pelos outros motivos da seção 5, só de item ativo, nunca de item com leitura, e só de acréscimo (`substituicoes-registro.json`). Gera os kits em `analises/LTS-01/kits/LTS-01-A<n>/`, o `ITENS.md`, as afirmações de fidelidade e `site/kits-lts01.yaml` (lido pelo `gerar_site.py`; o destaque da LTS-01 mostra os itens com "x de 3 pessoas" e "kit em preparação"). Linha da OEIS, data de corte, sentido, pull request e auditoria cega de cada kit ficam em `analises/LTS-01/montagem.yaml`; o kit só abre com um relatório que cite o código de auditoria dele (muda com qualquer mudança no kit) e `VEREDITO: aprovado`. O recibo do "Copiar tudo" passou a aceitar arquivo sem linha-âncora (enunciados curtos); os kits existentes não mudaram (site gerado idêntico). Testes com o sorteio falso do teste do sorteio (rodada 1000, lista de mentira), num diretório temporário; o "Copiar tudo" e a página de cada kit sem nada da etapa 2. Auditor cego: rodada 1 reprovada (3 bloqueantes: falha de rede virava descarte; descarte podia ser retirado sem rastro; qualquer .md valia como auditoria do kit), corrigidos; rodada 2 reprovada (1 bloqueante: numa cadeia de substituições a primeira não era julgada), corrigida, com as ressalvas baratas (linha de veredito exata e única; o site refaz a conferência da auditoria; ids de kit repetidos; descarte à mão só antes de qualquer leitura; registro conferido contra o histórico do git); rodada 3 reprovada (3 bloqueantes: o site confiava no SHA256SUMS do kit e não conferia a cadeia; um registro de substituições forjado à mão deixava descartar depois de uma leitura), corrigidos com testes; rodada 4: o site aprovado; 1 bloqueante (um merge escondia do `git log` o commit da primeira leitura), corrigido com `--full-history` e interseção dos registros dos pais, com teste. Ressalvas não aplicadas: campos de texto do `kits-lts01.yaml` (requisito, subtítulo) fora do código de auditoria; quicknet não aceita (como no sorteio); apagar leituras de `entries/` desliga a trava (ação de administrador, visível no git); no site, "{n} pessoas (até 5, por divergência)" revela a divergência ao 4º leitor antes da etapa 1 (anterior a este trabalho).

## TETO-01: segunda leitura cega da A5 (09/12/2026)

A AU4 da TETO-01 (ManoGe, GPT-6.2 declarado, kit da A5 em português pelo "Copiar tudo", `texto_votado` 01796c9) é a segunda leitura cega da A5: **confirma** na etapa 1, mantido na etapa 2. Link conferido no navegador em 09/12/2026 (`analises/TETO-01/AU4/CONFERENCIA.md`): o colado aparece no link, e a primeira e a segunda mensagens são idênticas ao "Copiar tudo" e ao `texto2.txt` gerados pelo site, desconsiderando formatação e espaços (AUDITAR, item 2); o RECIBO bate e fica só anotado (item 8). As perguntas do fim ficaram sem resposta na conversa (o link termina nelas), por isso valem as do formulário (item 6): a conta não tinha conversado sobre o Faros (Não + Não se aplica = cega, item 5). Com 2 de 3 votos cegos, os dois confirmando, a A5 **continua em V1**: V2 exige quórum. Falta 1 leitura cega. Ressalvas iguais às da AU3: o rótulo "modelo da independência" pede no máximo ressalva interpretativa; os comentários do `.lean` exageram ("probabilidade", "E[…]", "comprimento").

## TETO-01: primeira leitura cega da A6, com a versão em inglês (10/12/2026)

A AU5 da TETO-01 (Clara Garcia, GPT-6.2 declarado, kit da A6 **em inglês** pelo "Copiar tudo", `texto_votado` bc263ad) é a primeira leitura cega da A6 e o primeiro voto feito com uma versão traduzida: **confirma** ("in full") na etapa 1, mantido na etapa 2. Link conferido no navegador em 10/12/2026 (`analises/TETO-01/AU5/CONFERENCIA.md`): o colado virou o anexo oculto "Texto colado(6).txt", e a conferência é pelo bloco RECEIPT (AUDITAR, itens 8 e 9), que bate com `--recibo TETO-01-A6 en`; o Texto 2 e as perguntas do fim em inglês são idênticos aos do site. Declarações na conversa: 5 = yes e 6 = off (cega). A resposta literal à pergunta 4 ("A6") contradizia o registro; pelo item 6, o autor perguntou a ela por WhatsApp se aquela tinha sido a primeira vez que ela abriu o kit, e ela respondeu "sim" (pergunta sugestiva, feita pelo autor; anotado). Com a compilação no Actions e esse voto, a **A6 sobe a V1**; faltam 2 leituras cegas para o quórum. Observações da AU5 sobre comentários do `.lean` anotadas na evidência da A6 (o de `gauss_Ico` omite a ≤ c); o `.lean` não mudou.

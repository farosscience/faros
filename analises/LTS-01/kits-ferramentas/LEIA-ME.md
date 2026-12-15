# LTS-01: gerador dos kits

Escrito em 09/12/2026, **antes do sorteio**. Nenhum item real foi aberto: os testes usam o sorteio falso do
teste do sorteio (rodada 1000 do drand, lista de mentira `oeis-A9…`). Cumpre a seção 11, item 5, do
pré-registro (preencher o kit-modelo por item) sem tirar dele o que exige pessoa: identificar a linha da
entrada da OEIS (seção 6) e a auditoria cega de cada kit.

## O que roda

Workflow `.github/workflows/lts01-kits.yml` ("LTS-01 kits (gerador)"): só manual, só na main, sem entradas.

1. Recusa se `analises/LTS-01/sorteio/` não existir.
2. Roda os testes do gerador.
3. Baixa o `open-math-agents` em `b4fa886` (clone parcial: os três arquivos de metadados, e depois só o `.lean`,
   as provas e o `NOTICE` dos itens) e, para itens `OeisA`, o `formal-conjectures` em `9097e2f` (se não der,
   esses itens ficam pendentes; nunca são descartados por isso).
4. `gerar_kits.py` **confere o sorteio de novo** e para sem escrever nada se algo falhar: SHA256SUMS de todos os
   arquivos da pasta (e nenhum a mais), o `sorteio_drand.py` com o SHA-256 registrado antes da rodada
   (`587924e9…`), `GITHUB_REF=refs/heads/main` no `verificacao.txt`, a assinatura BLS refeita a partir das
   respostas brutas arquivadas com `py_ecc` e com o `drand-client` oficial (e as duas recusando a assinatura com
   1 bit trocado), randomness = SHA-256(assinatura), e o `sortear.py` pré-registrado rodado de novo dando o
   `sorteio.txt` idêntico, byte a byte.
5. Itens ativos: os 10 primeiros da ordem do sorteio, menos os descartados; cada descarte puxa o próximo da
   ordem (reserva; além do 50º, a mesma conta, SHA-256(semente + id), sobre a população do próprio `sortear.py`).
6. Gera, para cada item ativo, `analises/LTS-01/kits/LTS-01-A<n>/` (ROTEIRO, Textos 1, 1b e 2 preenchidos a partir
   do `kit-modelo/`, cópia do `.lean` com cabeçalho de atribuição, NOTICE, SHA256SUMS), `kits/ITENS.md` (itens,
   posições, pendências, todas as substituições com o motivo), as afirmações de fidelidade em
   `entries/LTS-01.yaml` e `site/kits-lts01.yaml`, que o `gerar_site.py` junta ao `site/kits.yaml`.
7. Valida as entradas, refaz o catálogo, gera o site e faz o commit na main; o site é republicado logo depois
   (`workflow_run` no `site.yml`).

## Onde não há escolha

- **Quais itens:** não há campo para escolher. Descarte automático só pelas duas falhas objetivas que o gerador
  confere sozinho (seção 5): o `.lean` do item não existe no commit fixado; não há prova do item em `proofs/` no
  commit fixado. A existência é lida nas árvores do commit (sem rede); um arquivo que existe e não pode ser lido
  é recusa, nunca descarte. Se menos de 90% da população tiver prova pela convenção de nomes (`proofs/<id>/…` ou
  `<id>.lean`), o gerador recusa, porque o descarte `sem_prova` deixaria de ser objetivo. Descarte à mão só pelas
  outras (`oeis_nao_abre`, `conjectura_nao_unica`, e `lean_ausente_fc` só para itens OeisA), em
  `montagem.yaml`, com justificativa e data, **só de um item ativo naquele momento** (não dá para descartar um
  item da reserva antes da vez dele) e **nunca de item que já tem leitura**. Quem entra é sempre o próximo da
  ordem. "Achar difícil" não é motivo e o gerador não aceita outro. Toda substituição fica no `ITENS.md` e em
  `analises/LTS-01/substituicoes-registro.json`, **só de acréscimo**: se uma substituição registrada sumir ou mudar
  de ordem (por exemplo, retirar um descarte depois de ver quem entrou), o gerador recusa. O kit de quem entrou só
  abre se a auditoria cega dele citar o id que saiu (seção 5). O que sobra é o que sempre sobra: quem monta vê o item antes de
  declarar uma falha à mão; por isso a auditoria cega, e por isso o relatório lista os 10 ids sorteados.
- **Ids das afirmações:** os 10 do sorteio são A1–A10, na ordem; quem entra por substituição recebe A11, A12…
  Nenhum id é reutilizado.
- **Afirmação com leitura não muda:** se o texto ou a fidelidade de uma afirmação com auditoria registrada
  mudariam, o gerador recusa.

## Nada da etapa 2 antes dela

O "Copiar tudo" do site é: aviso + RECIBO + Texto 1 + a cópia do `.lean`. O Texto 1, o ROTEIRO e o `.lean`
colado não podem conter nada do que só vai no Texto 2 (página do problema, registro da revisão, `routine`,
links da prova e do pull request, sentido do resultado, pontos de outra leitura): o gerador recusa se aparecer.
Se o próprio `.lean` (de terceiros) mencionar o Left to Solve ou uma revisão, o item ganha um aviso para a
auditoria cega do kit julgar. O Texto 2 só chega ao site como `texto2.txt`, carregado depois da etapa 1; os
kits não têm arquivo para baixar na etapa 2. A busca e a execução de código ficam desligadas até a etapa 1
terminar (kits com `etapa1b`; o ROTEIRO pede para colar a entrada inteira da OEIS logo depois do texto).

## montagem.yaml (só depois do sorteio)

Quem monta os kits cria `analises/LTS-01/montagem.yaml`:

```yaml
itens:
  oeis-A……:                          # id do Left to Solve, como no sorteio.txt
    linha: "comentário de <autor>, <data>, que começa por <primeiras palavras>"   # seção 6
    data_corte: "AAAA-MM-DD"          # data do pull request da prova
    auditoria_kit: analises/LTS-01/kits-auditoria/<arquivo>.md   # relatório da auditoria cega aprovada
    sentido: "prova"                  # ou "refutação" (Texto 2)
    link_pr: "https://github.com/lefttosolve2/open-math-agents/pull/…"   # Texto 2
    # opcionais, só para o Texto 2: link_pagina_lts, pontos_refuta
    # só para OeisA, se o gerador não achar sozinho: lean_formal_conjectures: FormalConjectures/OEIS/<n>.lean
    # desvio D1 (14/12/2026): trecho da OEIS colado no kit
    trecho_oeis: analises/LTS-01/oeis-trechos/oeis-A…….txt   # linhas no formato interno da OEIS, sem alteração
    autores_oeis: "…"                 # autores da entrada, como aparecem na OEIS
    versao_oeis: "AAAA-MM-DD"         # data da versão da entrada em vigor na data de corte (não depois dela)
descartes:                            # na ordem em que foram decididos
  - id: oeis-A……
    motivo: conjectura_nao_unica      # ou oeis_nao_abre
    justificativa: "…"
    data: "AAAA-MM-DD"
```

O trecho (`oeis-trechos/<id>.txt`) tem uma linha da OEIS por linha, todas da própria entrada (`%N A…… …`,
`%C A…… …`), com exatamente uma `%N`; o gerador recusa linha de outra entrada, fora desse formato, ou qualquer
menção ao Left to Solve, e escreve no kit `LTS-01-A<n>-OEIS-A…….txt` com o cabeçalho de atribuição. Esse arquivo
entra no SHA256SUMS, no código de auditoria e no "Copiar tudo" (depois do Texto 1, antes do `.lean`). Sem
trecho, autores e versão, o kit fica "em preparação".

Sem `linha` e `data_corte`, o item aparece no destaque da LTS-01 como "kit em preparação" e não tem afirmação;
com elas, a afirmação é criada (V0, prazo 31/03/2027). O kit só ganha "Começar" com `sentido`, `link_pr` e um
relatório em `analises/LTS-01/kits-auditoria/` que tenha uma seção `## LTS-01-A<n>` com o **código de auditoria**
do kit (SHA-256 da lista de hashes de todos os arquivos do kit, escrito no `ITENS.md`), a linha
`VEREDITO: aprovado` (exata e única na seção) e, se o item entrou por substituição, todos os ids que saíram na
cadeia até ele (X saiu, entrou Y; Y saiu, entrou Z: a seção de Z cita X e Y). O `gerar_site.py` refaz essa conta
sozinho, sem confiar no `SHA256SUMS`: recalcula os hashes dos arquivos, exige que todos os arquivos do kit
estejam em `analises/LTS-01/kits/<id>/`, lê a cadeia em `SUBSTITUICOES.txt` (que está no código de auditoria) e
exige uma única seção `## <id>` nos relatórios; sem isso o site não é gerado, mesmo que alguém tire o `sem_kit`
à mão. Descarte à mão só antes de qualquer leitura registrada na LTS-01 (seção 5): depois da primeira leitura, só
valem os descartes que já estavam no registro do commit anterior a ela; e o registro não pode encolher em
relação a nenhuma versão dele no histórico do git. O que fica fora do alcance de qualquer gerador (por exemplo,
apagar uma leitura de `entries/LTS-01.yaml`) fica visível no histórico do git. Qualquer mudança no kit depois da
auditoria (a linha, a data, o Texto 2, os pontos de outra leitura) muda o código e o kit volta a "em preparação".

**Formato fixo desde 13/12/2026 (tarde)**, depois de um auditor cego da porta achar relatórios que reprovavam e passavam: a seção aprovada termina com a linha `VEREDITO: aprovado` (sem recuo, última linha não vazia, nada depois); tem exatamente uma linha `- BLOQUEANTES: nenhum` (ou `BLOQUEANTES: nenhum.`) e nenhuma outra menção a bloqueante; não tem bloco de código (```) nem caractere invisível ou letra cirílica. A porta também recusa conclusões com qualificador (`Parecer final:`), "inaceitável", "não posso aprovar", "não está pronto", "não procede", "rejeição", "fails", "condicionado", e não aceita "falha (x)" numa linha com negação que cite o item que saiu. Os ataques estão nos testes do gerador (`test_gerar_kits.py`, "auditor cego, 13/12").


## Passo a passo do dia 14/12/2026

1. Depois de **15h00 UTC (12h00 em Brasília)**: Actions → "LTS-01 sorteio (drand 6727646)" → Run workflow (main),
   ou `gh workflow run lts01-sorteio.yml -R farosscience/faros --ref main`. Se recusar por relay fora do ar,
   tentar de novo mais tarde.
2. Conferir o arquivo (LEIA-ME de `sorteio-ferramentas/`, "Conferência depois do sorteio").
3. Actions → "LTS-01 kits (gerador)" → Run workflow (main), ou
   `gh workflow run lts01-kits.yml -R farosscience/faros --ref main`. Resultado: o site mostra os 10 itens com
   "kit em preparação" (sem contagem de leituras por item, para não revelar divergência); `analises/LTS-01/kits/ITENS.md` diz o que falta em cada um.
4. Numa conversa nova com Claude: preencher `montagem.yaml` (linha e data de corte de cada item; descartes só
   pelas falhas objetivas), rodar o gerador, fazer a auditoria cega de cada kit (identificação da conjectura,
   substituições, etapa 1 sem vazamento, atribuição do `.lean`, texto do "Copiar tudo"), anotar `auditoria_kit`
   e rodar o gerador de novo. Os kits aprovados ganham "Começar".

## Testes

`teste/test_gerar_kits.py` (workflow `lts01-kits-teste.yml` e antes de cada geração real). Confere: recusa sem
sorteio, com `sorteio.txt` trocado (com e sem SHA256SUMS refeito), com a assinatura arquivada adulterada, com
outro `sorteio_drand.py`, fora da main e com arquivo a mais; os itens ativos e as substituições automáticas;
descarte à mão de item ativo (entra o 13º como A13); recusa de descarte de item da reserva, com motivo que não é
falha objetiva, sem justificativa, de item com leitura, de campo para escolher itens e de mudança em afirmação
com leitura; reserva além do 50º; idempotência; o site (destaque com os 10 itens, sem contagem por item, kits em
preparação sem "Começar"); e, para cada kit, que o "Copiar tudo" tem o RECIBO e o `.lean` com atribuição e
nenhuma das marcas da etapa 2, que a página do kit também não, e que elas estão no `texto2.txt`.

## Mudanças de 09/12/2026 (noite), com o gerador da PAP-01

- As partes comuns (verificação do sorteio, reserva, escolha dos ativos, registro só de acréscimo, porta da
  auditoria, código do kit) passaram para `scripts/kits_comum.py`; o comportamento e os testes da LTS-01 são os
  mesmos, salvo o que segue.
- O kit inteiro como o site o lê (cartão, requisito, subtítulo, regras extras, arquivos) vai para `CARTAO.json` na
  pasta do kit, e por isso entra no código de auditoria; o site recusa se o YAML gerado divergir dele.
- `pontos_refuta` sai do Texto 2 do kit: vai para `analises/LTS-01/pontos-refuta/<kit>.txt`, fora do código, e o
  site o acrescenta só ao texto da etapa 2 (acrescentar não fecha o kit nem revela o refuta).
- O site não mostra mais "x de 3 pessoas" por item, nem total de leituras, nem quem leu qual item, enquanto a
  pergunta está aberta (o 4º leitor saberia da divergência antes da etapa 1).

# LTS-01: ferramentas do sorteio

Escrito em 07/12/2026, antes do sorteio. Cumpre a seção 5 e o item 4 da seção 11 do pré-registro (PREREGISTRO.md v0.3). O `sortear.py` pré-registrado (SHA-256 `6deac09f…1976`) não foi alterado: estas ferramentas só o chamam.

## O que roda

Workflow `.github/workflows/lts01-sorteio.yml`, só manual (`workflow_dispatch`), só na main, sem parâmetros. Passos:

1. instala `py_ecc` 8.0.0 (com hashes) e o cliente oficial `drand-client` 1.4.2 (pelo `package-lock.json`);
2. roda os testes (rodada 1000 e lista de mentira); se falharem, para;
3. baixa do `lefttosolve2/open-math-agents`, commit `b4fa886`, só os três arquivos de metadados; o `sortear.py` confere os SHA-256 deles;
4. roda `sorteio_drand.py`, que:
   - confere o SHA-256 do `sortear.py`;
   - recusa rodar antes de 14/12/2026 15h00 UTC (gênese 1595431050 + 6.727.645 × 30 s) e recusa se `analises/LTS-01/sorteio/` já existir;
   - busca `/info` e a rodada 6727646 da cadeia padrão (`8990e7a9…b2ce`) em quatro relays (api.drand.sh, api2, api3, drand.cloudflare.com); exige chave pública, chain hash, período, gênese e esquema iguais aos fixados e a mesma rodada em todos os que responderem;
   - verifica a assinatura BLS com duas implementações publicadas: `py_ecc` (G2Basic, mensagem SHA-256(assinatura anterior ‖ rodada em 8 bytes)) e o `drand-client` oficial (`verificar_oficial.mjs`, pela função pública `fetchBeacon` lendo os arquivos já baixados); as duas também têm de recusar a mesma assinatura com um bit trocado;
   - randomness = SHA-256(assinatura), conferido contra o campo da resposta;
   - roda `python3 -I sortear.py sortear <checkout> <randomness>`; o `sortear.py` faz semente = SHA-256(`1608ed72…9239` + randomness), ordem = SHA-256(semente + id), 10 de amostra e 40 de reserva;
   - confere população 2.345, SHA-256 da lista `cdcde5c7…639a`, a semente impressa e o formato da saída;
   - só então grava em `analises/LTS-01/sorteio/`: respostas brutas de cada relay, `verificacao.txt`, `sorteio.txt` (saída integral do `sortear.py`) e `SHA256SUMS` (inclui `sortear.py`, `sorteio_drand.py` e os três arquivos do open-math-agents);
5. mostra no log tudo o que foi arquivado e faz o commit na main.

## Conferência depois do sorteio (para a auditoria cega do kit e para quem quiser)

A garantia de fato não é o workflow: é que qualquer pessoa pode recalcular tudo a partir de dados públicos.

1. `SHA256SUMS` da pasta `sorteio/` confere com os arquivos; a linha `../sorteio-ferramentas/sorteio_drand.py` é igual ao SHA-256 registrado no HISTORICO antes da rodada; `verificacao.txt` traz `GITHUB_REF=refs/heads/main` e o `GITHUB_SHA` da execução.
2. Verificar a assinatura BLS a partir dos JSON brutos arquivados, com qualquer implementação (por exemplo `drand get public` do cliente oficial, ou buscando de novo a rodada 6727646 em qualquer relay: ela é pública para sempre).
3. randomness = SHA-256(assinatura); rodar `python3 -I ../sortear.py sortear <checkout do open-math-agents em b4fa886> <randomness>` fora do Actions e comparar com `sorteio.txt`.

**Reserva além do 50º** (seção 5 do pré-registro: segue-se a mesma ordem): não se muda o `RESERVA` do `sortear.py`, porque isso mudaria o hash pré-registrado. A continuação é a mesma conta, feita à parte e conferível: ordenar a população por SHA-256(semente + id), com a semente impressa em `sorteio.txt`, e pegar as posições 51 em diante.

## Onde não há escolha

- O modo real recusa fora do GitHub Actions e fora da main (`GITHUB_ACTIONS`, `GITHUB_REF`), além da condição do próprio workflow. As actions do workflow estão fixadas pelo SHA do commit.
- Rodada, cadeia, chave, semente, relays, n, reserva e script estão escritos em `sorteio_drand.py`; o workflow não tem entradas.
- O resultado depende só da rodada pública e da lista fixada por hash: repetir a execução dá a mesma amostra. Depois do primeiro arquivo, a pasta existe e o script recusa.
- **A alternativa quicknet** (rodada 34819012, só se a cadeia padrão deixar de existir) **não está implementada**, de propósito: ter as duas no mesmo script abriria escolher entre duas aleatoriedades. Usá-la exige desvio datado no pré-registro e mudança neste script com auditoria cega, antes de buscar qualquer rodada. Relay fora do ar não é motivo: basta um responder, ou tentar de novo depois.
- Substituições de itens (seção 5 do pré-registro) não são feitas aqui: são decididas na montagem do kit, com auditoria cega.

## Testes

`teste/test_sorteio.py` (roda no workflow `lts01-sorteio-teste.yml` a cada mudança e antes do sorteio). Rodada 1000 da cadeia padrão: dados reais do mainnet tirados dos testes do `drand-client` (commit `a9c24d4`); o modo `--ao-vivo` busca a mesma rodada nos relays e compara. Lista de mentira em `teste/checkout-falso/` (ids inventados `oeis-A9…`, inclusive casos que devem sair: flagged, outra fonte, variante, 601 caracteres, sem Lean). O `sortear.py` é copiado com os três SHA-256 trocados pelos do checkout falso.

Confere: duas execuções iguais e iguais a `teste/esperado_sorteio.txt`; ordem recalculada à parte; arquivos arquivados e SHA256SUMS; recusa de assinatura com 1 bit trocado, assinatura de outra rodada, verificador (py_ecc ou drand-client) que aceita tudo, randomness errado no passo 5, hex em maiúsculas, esquema, período ou gênese diferentes, assinatura anterior trocada, randomness errado, rodada errada, chave ou chain hash diferentes, relays que discordam, nenhum relay, resposta que não é JSON, verificador que aceita tudo, 1 s antes da hora, lista ou população diferentes, `sortear.py` alterado, pasta já existente, checkout ausente; e que a configuração real hoje recusa por ser antes da hora. Nada gravado em nenhuma recusa. O modo real fora do Actions/main também recusa.

## Auditoria

Auditor cego (agente sem contexto, contra o pré-registro, com testes próprios), 07/12/2026: **aprovado com ressalvas, sem bloqueantes**. Conferiu a chave pública pela rodada 1000 com implementação própria, a mensagem do esquema encadeado e o DST, os hashes das dependências no PyPI e no npm, e não achou caminho para escolher a amostra. Ressalvas aplicadas: trava de Actions/main no script; actions fixadas por SHA; conferência independente e reserva além do 50º neste LEIA-ME; testes novos (verificador oficial que aceita tudo, passo 5, maiúsculas, esquema, período, gênese); SHA-256 do `sorteio_drand.py` registrado antes da rodada (HISTORICO). Também lembrou: o repositório tem de estar público (está) e a emenda da seção 11, item 3, auditada antes (commit c0820ed, AUDITORIA-emenda.md).

Rodar à mão: `pip install --require-hashes --only-binary=:all: -r requirements.txt && npm ci && python3 -I teste/test_sorteio.py`.

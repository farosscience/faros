# PAP-01: ferramentas do sorteio

Escrito em 09/12/2026, antes do sorteio. Cumpre a seção 5 do pré-registro (`../PREREGISTRO.md`). Cópia adaptada das ferramentas da LTS-01 (`analises/LTS-01/sorteio-ferramentas/`, auditadas às cegas em 07/12/2026). O `sortear.py` pré-registrado (SHA-256 `af4875b6…4f4b`) não é alterado: estas ferramentas só o chamam.

## O que roda

Workflow `.github/workflows/pap01-sorteio.yml`, só manual (`workflow_dispatch`), só na main, sem parâmetros. Passos:

1. instala `py_ecc` 8.0.0 (com hashes) e o cliente oficial `drand-client` 1.4.2 (pelo `package-lock.json`);
2. roda os testes (rodada 1000 e catálogo falso); se falharem, para;
3. baixa de `JosiahPark/paper-lib-entire-catalog`, commit `34060a3`, só os 120 arquivos de metadados (`fields/<Campo>/data/{named_results.csv.gz, results.jsonl.gz, works.csv, megatheorems.csv}` dos 30 campos); o `sortear.py` confere o SHA-256 do manifesto deles;
4. roda `sorteio_drand.py`, que:
   - confere o SHA-256 do `sortear.py`;
   - recusa rodar antes de 12/12/2026 15h00 UTC (gênese 1595431050 + 6.721.885 × 30 s), fora do Actions ou fora da main, e se `analises/PAP-01/sorteio/` já existir;
   - busca `/info` e a rodada 6721886 da cadeia padrão (`8990e7a9…b2ce`) em quatro relays (api.drand.sh, api2, api3, drand.cloudflare.com); exige chave pública, chain hash, período, gênese e esquema iguais aos fixados e a mesma rodada em todos os que responderem;
   - verifica a assinatura BLS com duas implementações publicadas: `py_ecc` (G2Basic, mensagem SHA-256(assinatura anterior ‖ rodada em 8 bytes)) e o `drand-client` oficial (`verificar_oficial.mjs`); as duas também têm de recusar a mesma assinatura com um bit trocado;
   - randomness = SHA-256(assinatura), conferido contra o campo da resposta;
   - roda `python3 -I sortear.py sortear <checkout> <randomness>`; o `sortear.py` faz semente = SHA-256(`bb1b8fe6…6487` + randomness), ordem = SHA-256(semente + id), 10 de amostra e 40 de reserva;
   - confere população 7.345, SHA-256 da lista `75ea1359…fbcf`, a semente impressa e o formato da saída;
   - só então grava em `analises/PAP-01/sorteio/`: respostas brutas de cada relay, `verificacao.txt`, `sorteio.txt` (saída integral do `sortear.py`: só ids `módulo::declaração`, nenhum título nem enunciado) e `SHA256SUMS` (inclui `sortear.py`, `sorteio_drand.py` e os 120 arquivos do catálogo);
5. mostra no log tudo o que foi arquivado e faz o commit na main.

## Conferência depois do sorteio

A garantia de fato não é o workflow: é que qualquer pessoa pode recalcular tudo a partir de dados públicos.

1. `SHA256SUMS` da pasta `sorteio/` confere com os arquivos; a linha `../sorteio-ferramentas/sorteio_drand.py` é igual ao SHA-256 fixado antes da rodada na seção 12 do pré-registro (e no HISTORICO); `verificacao.txt` traz `GITHUB_REF=refs/heads/main` e o `GITHUB_SHA` da execução.
2. Verificar a assinatura BLS a partir dos JSON brutos arquivados, com qualquer implementação (ou buscando de novo a rodada 6721886 em qualquer relay: ela é pública para sempre).
3. randomness = SHA-256(assinatura); rodar `python3 -I ../sortear.py sortear <checkout do catálogo em 34060a3> <randomness>` fora do Actions e comparar com `sorteio.txt`.

**Reserva além do 50º** (seção 5 do pré-registro: segue-se a mesma ordem): não se muda o `RESERVA` do `sortear.py`, porque isso mudaria o hash pré-registrado. A continuação é a mesma conta, feita à parte e conferível: ordenar a população por SHA-256(semente + id), com a semente impressa em `sorteio.txt`, e pegar as posições 51 em diante.

## Onde não há escolha

- O modo real recusa fora do GitHub Actions e fora da main (`GITHUB_ACTIONS`, `GITHUB_REF`), além da condição do próprio workflow. As actions do workflow estão fixadas pelo SHA do commit.
- Rodada, cadeia, chave, semente, relays, n, reserva e script estão escritos em `sorteio_drand.py`; o workflow não tem entradas.
- O resultado depende só da rodada pública e da lista fixada por hash: repetir a execução dá a mesma amostra. Depois do primeiro arquivo, a pasta existe e o script recusa.
- **Quicknet não está implementada**, de propósito: ter duas cadeias no mesmo script abriria escolher entre duas aleatoriedades. Usá-la exige desvio datado no pré-registro e mudança neste script com auditoria cega, antes de buscar qualquer rodada. Relay fora do ar não é motivo: basta um responder, ou tentar de novo depois.
- Substituições de itens (seção 5 do pré-registro) não são feitas aqui: são decididas na montagem do kit, com auditoria cega.
- Não conflita com o sorteio da LTS-01: rodada, pasta, concorrência e workflow próprios.

## Testes

`teste/test_sorteio.py` (roda no workflow `pap01-sorteio-teste.yml` a cada mudança na main e antes do sorteio). Rodada 1000 da cadeia padrão: dados reais do mainnet tirados dos testes do `drand-client` (commit `a9c24d4`); o modo `--ao-vivo` busca a mesma rodada nos relays e compara. Catálogo falso de 30 campos gerado pelo teste (declarações inventadas `PaperLib.Falso<c>…`), com casos que cada critério da população tem de tirar (sem "theorem" no título, `closeMatch`, tipo `definition`, obra de 1995, papel `states`, obra ausente do `works.csv`, dependente de megateorema e vizinho de módulo, módulo com megateorema). O `sortear.py` é copiado com o SHA-256 do manifesto trocado pelo do catálogo falso.

Confere: duas execuções iguais e iguais a `teste/esperado_sorteio.txt`; ordem recalculada à parte; arquivos arquivados e `SHA256SUMS` (arquivos da pasta, os 120 do catálogo, `sortear.py` e `sorteio_drand.py`); recusa de assinatura com 1 bit trocado, de outra rodada, assinatura anterior trocada, verificador (py_ecc ou drand-client) que aceita tudo, randomness errado, hex em maiúsculas, esquema, período, gênese, chave ou chain hash diferentes, relays que discordam, nenhum relay, resposta que não é JSON, 1 s antes da hora, lista ou população diferentes, `sortear.py` alterado, pasta já existente, checkout ausente; que a configuração real hoje recusa por ser antes da hora; e que os valores fixados aparecem no pré-registro. Nada gravado em nenhuma recusa. O modo real fora do Actions/main também recusa.

Conferido à parte em 09/12/2026 (fora do Actions, num checkout do catálogo em 34060a3): `sortear.py contar` dá população 7.345 e o hash da lista pré-registrado.

Rodar à mão: `pip install --require-hashes --only-binary=:all: -r requirements.txt && npm ci && python3 -I teste/test_sorteio.py`.

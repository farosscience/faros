# PAP-01: auditoria cega do pré-registro e do workflow do sorteio

Auditor: agente sem contexto (não sabia quem fez nem como), com acesso ao repositório, às fontes primárias (formal-papers em 91adefe, catálogo em 34060a3) e aos metadados do catálogo, com a regra de não abrir nem imprimir títulos, nomes de declarações ou enunciados de itens da população. Não fez commit nem rodou o sorteio real. Não vota.

## Rodada 1 (09/12/2026, ~20h19 UTC, sobre a v0.1 com os testes corrigidos)

**Veredito: aprovado com ressalvas, com 3 bloqueantes** (de texto) a corrigir antes do commit carimbado.

Prazo conferido: 1595431050 + (6721886 − 1) × 30 = 1797087600 = 12/12/2026 15:00:00 UTC; menos 48 h = 10/12/2026 15h00 UTC.

### Bloqueantes
- **B1. A população é "o que o PaperLib diz que é exato", e isso não estava na pergunta** (seção 1). Entre os candidatos que passam pelos outros critérios, 7.682 têm só `closeMatch`, contra 7.411 só `exactMatch` e 15 com os dois; mais 233 `relatedMatch`, 33 `broadMatch`, 23 `narrowMatch`. O que se mede é a taxa de erro do rótulo `exactMatch`, o que quase certamente puxa a taxa de não fiéis para baixo. Correção: reescrever a seção 1; dar os números e a direção do viés na seção 4; ajustar as seções 9 e 10. → **Aplicada na v0.2.**
- **B2. A regra de escolha da versão do teorema deixava o montador escolher** (seções 5c e 10). Em 3.301 de 7.428 pares (44%) o registro cita 2 ou mais obras `proves` anteriores a 1980; o recurso ao "livro-texto da área" era livre. Correção: ordem objetiva (obra mais antiga, desempate pela lista; primeiro enunciado numerado com o nome; enunciado principal antes de corolário; regra do recurso fixada; o kit registra todas as candidatas e a auditoria cega vê a lista). → **Aplicada na v0.2** (seção 5, "Regra da fonte").
- **B3. O SHA-256 do `sorteio_drand.py` não estava fixado antes da rodada.** A rodada está escrita só nele; depois de 12/12, trocar `RODADA` por outra rodada já pública e rodar o workflow escolheria a amostra. O LEIA-ME dizia que o registro existia, mas não existia. Correção: registrar os SHA-256 finais do `sorteio_drand.py` e do `pap01-sorteio.yml` no commit carimbado. → **Aplicada na v0.2** (seção 12, e teste que confere os dois hashes no pré-registro).

### Ressalvas
- **R1. Fonte e direitos autorais.** 10.261 de 11.861 citações a obras anteriores a 1980 da população são artigos de periódico de 1930–1979, em geral pagos: o leitor não abre a fonte. O PROTOCOLO diz "citada e não copiada"; declarar a divergência; a auditoria do kit confere a transcrição contra a obra; o limite de ~150 palavras com a falha (d) favorece enunciados curtos (viés); base legal (Lei 9.610, art. 46, III; fair use); citações fora da CC BY 4.0; notação antiga vale como parte do enunciado. → **Aplicada** (seções 3 e 5).
- **R2. Áreas.** Análise 16%, Combinatória 12%, Condensed 0; amostra aleatória simples é não viesada; com n = 10 estratificar não muda nada; dizer explicitamente que não há conclusão por área. → **Aplicada** (seções 4 e 10).
- **R3. Catálogo de terceiro.** Se 34060a3 sumir antes de 12/12, não há sorteio; sugerido espelho (Software Heritage) e regra de recurso pelo hash do manifesto. O `--filter=blob:none` funciona (refeito em /tmp: 120 arquivos em ~45 s, `contar` = 7.345 e o hash certo). → **Regra de recurso aplicada** (seção 11); o espelho fica como pendência.
- **R4. Carimbo.** O Actions roda no commit da ponta do push; tudo (pré-registro final, scripts, testes, entrada) tem de entrar no mesmo commit. → **Aplicada** (commit único, squash).
- **R5. Seção 8.** Contestada conta como sem quórum; escolher entre `nao_sei` e omitir; o PROTOCOLO só cita o commit do `formal` da LTS-01 na lista do que o validador não confere. → **Aplicadas as duas primeiras**; a do PROTOCOLO fica para quando houver afirmações (o pré-registro já diz que vale ele, para a PAP-01).
- **R6. Testes.** Cobrem o que o LEIA-ME promete; faltava um teste com arquivo do catálogo alterado. → **Aplicada.**
- **R7. Critério do título.** `\btheorem\b` não pega "theorems". → **Declarada** (seção 4).

### O que o auditor conferiu
Pré-registro, `sortear.py`, os dois workflows (diff contra os da LTS-01), `sorteio_drand.py`, LEIA-ME, entrada, PROTOCOLO, schema e `validate.py`; SHA-256 do `sortear.py`; `contar` em dois checkouts (7.345, `75ea1359…fbcf`); `test_sorteio.py` (51 ok); Clopper-Pearson recalculado com scipy; estatísticas de relação, número de obras, tipo e década com script próprio, sem abrir títulos. Caminhos para escolher a amostra: repetir ou rodar fora da main, bloqueado; trocar a lista, bloqueado; trocar a rodada, aberto até B3 (agora fechado).

## Rodada 2 (09/12/2026, ~20h40 UTC, sobre a v0.2)

**Veredito: aprovado com ressalvas.** B1 e B3 resolvidos (os três SHA-256 da seção 12 conferidos; nenhum caminho restante para escolher a amostra além das substituições, que a auditoria do kit julga).

- **Bloqueante 1 (B2 em parte):** "o nome do teorema" sem definição e "não puder ser obtida" dependendo de quem procura. Na população, a obra escolhida pelo passo 1 é artigo de periódico em 6.575 de 7.345 itens, e nesses artigos o resultado costuma ser só "Theorem 1": ao pé da letra, quase tudo cairia na falha (c); com folga, quem monta o kit escolheria já tendo visto o Lean. 50 obras escolhidas não têm DOI nem link. Texto proposto: nome = título sem "theorem" e numeração; ordem (i) localização dada pela nota da anotação, (ii) enunciado numerado com o nome literal, (iii) identificação por quem vê só o nome e a obra, refeita pela auditoria cega, divergência = obra não serve; "não obtida" só com tentativas registradas, anulada se o auditor conseguir; edição registrada. → **Aplicado** (passos 0–5).
- **Bloqueante 2:** a seção 8 contradizia o schema (`formal` tem de terminar em `.lean`; `original` tem de ser https). → **Aplicado** (linha no `trecho`; `original` = DOI/link, ou o `works.csv` do catálogo fixado).
- Ressalvas aplicadas: `type = book` no recurso (só 1.269 itens têm livro anterior a 1980 no módulo); desempate entre registros (238 empates de ano, 19 itens com mais de um registro `exactMatch`); obra sem ano (1 item); falha (e) para obra que o auditor do kit não consegue; título e critério da entrada com "exactMatch"; unidade das contagens da seção 4 (linhas antes de deduplicar); "ou com outro workflow"; respaldo no PROTOCOLO para a precedência do pré-registro da PAP-01 (frase acrescentada na seção "Leituras de fidelidade").

Não houve terceira rodada (limite de tempo da sessão). A primeira auditoria cega de kit confere a aplicação da regra da fonte.

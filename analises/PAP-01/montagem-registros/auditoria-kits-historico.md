# PAP-01: seções de auditoria de kit superadas (histórico)

Seções tiradas de `analises/PAP-01/kits-auditoria/` porque o kit mudou depois delas (o código de auditoria não é mais o do
kit). Ficam aqui, sem alteração de conteúdo, só com o título rebaixado para não serem lidas pela porta da auditoria
(que só olha `analises/PAP-01/kits-auditoria/`).

## Movida em 13/12/2026 de auditoria-kits-2026-12-12.md (rodada 2, 12/12/2026)

Auditou o kit do A3 com o código 5dca86b5… (segunda passada; a primeira passada tinha aprovado o código d866d2b9…). O kit
mudou depois pela ressalva 1 desta seção (commit 9f9d2e9: acima de ~150 palavras, Text-1, GUIDE e requisito mandam abrir a
fonte_aberta) e passou ao código 4e2bd757…, auditado de novo em `analises/PAP-01/kits-auditoria/auditoria-kits-2026-12-13.md`.

### PAP-01-A3 (código 5dca86b5…, superado)

- FASE 1: Meyniel, JCT (B) 14 (1973) 137–147: contém enunciado próprio, o único THÉORÈME (sem número), p. 138, com a condição (1); Lemme 4.1 auxiliar; Corollaires 1–4 atribuídos a outros.
- REGRA DA FONTE: candidatas Meyniel 1973 → Häggkvist–Thomassen 1976 → Bondy–Thomassen 1977; usa a primeira, sem pulos; passo iii, justificativas procedem.
- IDENTIFICAÇÃO: coincide (Théorème sem número da p. 138).
- TRANSCRIÇÃO: o teorema confere com a p. 138; a correção "couplet" confere com a p. 137; definições (Γ_G⁻/Γ_G⁺, d⁺/d⁻, chemin, circuit, élémentaire, hamiltonien, adjacents, fortement connexe) conferem; 278 palavras, acima de 150: o kit dá só a referência.
- CORTES E DEFINIÇÕES: todos marcados com [...]; nenhum tira hipótese ou definição de que o enunciado dependa.
- NOTA: neutra ("Subscripts are written with _. 'couplet' and 'l'un des arc' are as printed.").
- REFERÊNCIA: confere (14, 1973, 137–147, Théorème p. 138, definições pp. 137–138); título só normalizado.
- LEAN E TRECHOS: declaração na linha 1322, corte até ":= by", sem prova, docstring ou comentário do PaperLib; trechos com IsLoopless, outDegree, inDegree, totalDegree, IsStronglyConnected, HasDirectedHamiltonCycle e HasMeynielCondition e os open/namespace/variable; Digraph é da Mathlib; não falta definição.
- NEUTRALIDADE: o kit não opina; Text-2 com #print axioms [propext, Classical.choice, Quot.sound] e o log.
- SUBSTITUIÇÕES: nenhuma.
- FONTE ABERTA: o DOI redireciona para a Elsevier; o WebFetch não pôde buscar a página final (robots); não confirmado daqui, sem concluir que é fechada; o DOI coincide com o PII dos metadados do PDF.
- BLOQUEANTES: nenhum
- RESSALVAS: (1) o Text-1 diz que o enunciado está transcrito, mas acima de 150 palavras o arquivo só traz a referência, e o GUIDE não diz ao leitor que ele mesmo abre a fonte (com a busca desligada na etapa 1): explicitar para itens longos; (2) abertura sem login não confirmada daqui; (3) item 4 do Text-2 com trechos em português; (4) o registro da identificação cega não estava na pasta.
- CÓDIGO DO KIT CONFERIDO: 5dca86b53d01653dba54300296d8faa2f962fe216232ee624cba79f4962c3c9a

VEREDITO: aprovado


# PAP-01: auditoria cega dos kits, 12/12/2026 (rodada 2)

Um auditor por kit, agente novo, sem contexto, que não sabe quem montou o kit nem como. Fase 1 (gravada antes de abrir o
kit): só o nome (regra 0) e as obras, refaz a identificação. Fase 2: o kit gerado localmente como o gerador o faz
(`gerar_kits.py` com o catálogo em 34060a3 e o formal-papers em 91adefe; o código do kit é o mesmo que o Actions
calcula), o `montagem.yaml` do item, a seção do ITENS.md e cópias dos `.lean` citados; a Mathlib em fc4f59e para
conferir nomes. Não julga a correspondência com o Lean. Relatórios copiados abaixo (formatação ajustada). A seção do A3 desta rodada (código 5dca86b5…, superado quando o kit mudou
pela ressalva 1) foi movida em 13/12/2026 para `analises/PAP-01/montagem-registros/auditoria-kits-historico.md`, para que a
porta da auditoria veja uma só seção por kit; a auditoria do kit atual do A3 está em `auditoria-kits-2026-12-13.md`.
Os relatórios de A5 e A6 (com bloqueantes) estão em `analises/PAP-01/montagem-registros/auditoria-kits-2026-12-12-pendentes.md`.

## PAP-01-A1

- FASE 1: só uma obra (Brodmann, Proc. AMS 74(1), 1979, 16–18); nenhum enunciado numerado traz o nome; (1) e (7) só se parecem; o enunciado próprio é a frase sem número da p. 17, depois da prova de (7) ("…we also see that B has an asymptotic value B*"), com M_n = I^nM/I^{n+1}M e B(n) = Ass_R(M_n) (p. 16) e as hipóteses do Abstract. Passo (iii).
- REGRA DA FONTE: uma candidata (10.2307/2042097), nenhum pulo; passo iii com motivo registrado; confere com as páginas.
- IDENTIFICAÇÃO: coincide.
- TRANSCRIÇÃO: conferida com as pp. 16–17 palavra por palavra e símbolo por símbolo; 85 palavras no kit (87 no yaml); nada da prova.
- CORTES E DEFINIÇÕES: os dois cortes marcados tiram só prova e contexto; ficam as hipóteses e as definições de A, M_n e B(n).
- NOTA: neutra.
- REFERÊNCIA: autor, título, periódico, 74(1), 1979, 16–18 e localização conferem; o DOI não dá para conferir pelas imagens.
- LEAN E TRECHOS: Ideal.associatedPrimes_gradedPiece_eventually_constant, linha 558, corte até ":= by", sem docstring; trechos com adicFiltration, stepSubmodule, GradedPiece, open, namespace e variable; Ideal.Filtration, stableFiltration e associatedPrimes estão na Mathlib; não falta definição; SHA256SUMS conferem.
- NEUTRALIDADE: o kit não opina; docstring e anotação só no Text-2, com #print axioms [propext, Classical.choice, Quot.sound].
- SUBSTITUIÇÕES: nenhuma.
- BLOQUEANTES: nenhum
- RESSALVAS: a obra não define "asymptotic value" (B*) além do que o kit transcreve; contagem 87/85; a frase do item (1) do Abstract não é necessária, mas está marcada.
- CÓDIGO DO KIT CONFERIDO: 3440cc3ba8bc4cdbf1c984087b699e9c03f1fc240cbc31413711de9477c8f000

VEREDITO: aprovado

## PAP-01-A4

- FASE 1: Whitney, "A reduction theorem for totally positive matrices", pp. 88–92: o enunciado próprio é o Theorem 1 (§2, pp. 88–89), com as definições do §1, p. 88; Theorem 2 é a redução; o lema de Fekete é de outro autor.
- REGRA DA FONTE: candidatas Whitney 1952, Fan 1967, Fan 1968; usa a primeira, sem pulo; passo iii; (i) e (ii) não se aplicam (conferido).
- IDENTIFICAÇÃO: coincide (Theorem 1).
- TRANSCRIÇÃO: confere palavra por palavra e símbolo por símbolo com as pp. 88–89; 117 palavras no kit (127 no yaml); nada da prova.
- CORTES E DEFINIÇÕES: cortes marcados; tiram SP_k (não usado) e a introdução; ficam P_k, TP e STP. Omitidos sem marca: o "1." inicial do §1 e a chamada de nota "(2)".
- NOTA: neutra.
- REFERÊNCIA: autor, título, pp. 88–92, Theorem 1 nas pp. 88–89, §1 na p. 88 conferem; periódico e volume 2 não aparecem nas imagens ("this Journal, p. 93" coerente com o DOI).
- LEAN E TRECHOS: declaração na linha 321, corte até ":= by", sem prova nem docstring; IsTotallyPositive e IsTotallyNonnegRect não existem na Mathlib em fc4f59e (só Matrix.IsTotallyNonneg, quadrada) e estão no kit; o resto é da Mathlib; não falta definição.
- NEUTRALIDADE: o kit não opina; Text-2 com #print axioms [propext, Classical.choice, Quot.sound].
- SUBSTITUIÇÕES: nenhuma.
- BLOQUEANTES: nenhum
- RESSALVAS: nome pela regra 0 termina em ", )" (tirada do ano do título); "1." e "(2)" omitidos sem marca; "namespace Matrix" duas vezes e section sem end nos trechos (texto de leitura); registro da identificação cega não estava na pasta; periódico e volume não verificáveis pelas imagens.
- CÓDIGO DO KIT CONFERIDO: de3e2ad68c17914b987a1e80d92f40759e21105e38115e9cbad60c7c3cd4103d

VEREDITO: aprovado

## PAP-01-A8

- FASE 1: Kleinecke 1957 contém: enunciado (1), p. 535 (o (2) é o teorema algébrico geral sobre derivações); Singer–Wermer 1955: NENHUM (Theorem 1 e Corollary 1.1, p. 261, com hipótese de ab−ba na álgebra fechada gerada por a e 1; Putnam, no "Added in proof", é de outro autor).
- REGRA DA FONTE: ordem Singer–Wermer, Kleinecke, Sakai; o pulo da primeira (sem_enunciado) procede; a segunda dá enunciado pelo passo iii; Sakai não precisava ser consultada.
- IDENTIFICAÇÃO: coincide (enunciado (1), p. 535; Singer–Wermer NENHUM).
- TRANSCRIÇÃO: confere palavra por palavra e símbolo por símbolo com a p. 535; 44 palavras; nada da prova.
- CORTES E DEFINIÇÕES: sem cortes; o próprio enunciado define o comutador e "quasi-nilpotent".
- NOTA: neutra.
- REFERÊNCIA: autor, título, pp. 535–536 e (1) p. 535 conferem; volume 8 e 1957 não aparecem nas páginas (datas de recebimento 1955/1956 coerentes com o DOI).
- LEAN E TRECHOS: declaração na linha 411, corte até ":= by", sem prova nem docstring; IsQuasinilpotent (PaperLib) no kit; gelfandRadius e o colchete de anel são da Mathlib; contexto (opens, namespace PaperLib, variable de RealNormed) presente; não falta definição.
- NEUTRALIDADE: o kit não opina; anotação e docstring só no Text-2, com #print axioms [propext, Classical.choice, Quot.sound] e o log.
- SUBSTITUIÇÕES: nenhuma.
- BLOQUEANTES: nenhum
- RESSALVAS: volume e ano dependem do DOI e do catálogo; Kleinecke chama o (1) de "easy corollary" do (2), o que não muda nada pela regra (passo iii; o nome aponta o (1)); trechos abrem sections sem end (texto de leitura); SHA256SUMS conferem.
- CÓDIGO DO KIT CONFERIDO: 269dc024c5a6f62edd4f22281c825dd59799145a24476fd434be3aa66572b17f

VEREDITO: aprovado

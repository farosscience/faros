# PAP-01: itens e kits (gerado por kits-ferramentas/gerar_kits.py; não editar à mão)

Sorteio: analises/PAP-01/sorteio/ (semente 5814ac05991d6adf31944cd0151b4190fc1f8d2d17a096bafc153bfcf6cd2b13), conferido de novo nesta execução:

- SHA256SUMS do sorteio confere (sorteio_drand.py = o registrado antes da rodada)
- BLS da rodada 6721886 verificada de novo (py_ecc e drand-client; controle negativo recusado)
- sortear.py reproduz o sorteio.txt (semente 5814ac05991d6adf31944cd0151b4190fc1f8d2d17a096bafc153bfcf6cd2b13)

## Itens ativos

| Afirmação | Item (módulo::declaração) | Posição | Kit no site | Pendências |
|---|---|---|---|---|
| A1 | PaperLib.RingTheory.Filtration.BrodmannStability::associatedPrimes_gradedPiece_eventually_constant | 1 | pronto | — |
| A3 | PaperLib.Combinatorics.Digraph.MeynielExt::hasDirectedHamiltonCycle_of_isStronglyConnected_hasMeynielCondition | 3 | pronto | — |
| A4 | PaperLib.Analysis.TotalPositivity.Density::IsTotallyNonnegRect.exists_seq_isTotallyPositive_tendsto | 4 | pronto | — |
| A6 | PaperLib.RingTheory.DifferenceRing.RittRaudenbush::exists_finset_perfectClosure_eq | 6 | pronto | — |
| A8 | PaperLib.Analysis.CStarAlgebra.KleineckeShirokov::isQuasinilpotent_lie_of_lie_lie_eq_zero | 8 | pronto | — |
| A9 | PaperLib.NumberTheory.NormalNumber.BorelWallChampernowne.BorelWallChampernowne::pillai_isBorelNormalBase_iff | 9 | pronto | — |
| A12 | PaperLib.RingTheory.Noncommutative.VRing::ideal_jacobson_eq_self | 12 | em preparação | trechos_extra (contexto e definições do PaperLib que o enunciado usa e não estão na Mathlib; lista vazia se não houver) em montagem.yaml; obra (regra da fonte): a devida é 10.5948/9781614440086; enunciado_classico e referencia (autor, título, ano, número do enunciado ou página); passo (i, ii ou iii) da regra da fonte, passo 2; auditoria cega do kit (montagem.yaml, auditoria_kit; o relatório cita PAP-01-A12 e o código 3fb91d2045a21f121d1a8c4d67c832b66c10bfd8c60a31a7bf9df0619580b684) |
| A13 | PaperLib.NumberTheory.ArithmeticFunction.ErdosKac::tendsto_erdosKac_cardDistinctFactors | 13 | pronto | — |
| A17 | PaperLib.ModelTheory.Saturation.GoodUltraproduct::exists_actualization_of_consistent_locallyFinite | 17 | em preparação | trechos_extra (contexto e definições do PaperLib que o enunciado usa e não estão na Mathlib; lista vazia se não houver) em montagem.yaml; obra (regra da fonte): a devida é modeltheory1966; enunciado_classico e referencia (autor, título, ano, número do enunciado ou página); passo (i, ii ou iii) da regra da fonte, passo 2; auditoria cega do kit (montagem.yaml, auditoria_kit; o relatório cita PAP-01-A17 e o código c469f67b55feadc4ff7c4df67fe59a9ab3815ba455e5627d37980ddf111ad75d) |
| A18 | PaperLib.NumberTheory.NormalNumber.WallWeylChampernowneCope.WallBorelChampernowne::borelTheorem_aeReal_absolutelyNormalAllBases | 18 | pronto | — |

## Por item: nome (passo 0), obras candidatas da regra da fonte e código de auditoria

### PAP-01-A1: PaperLib.RingTheory.Filtration.BrodmannStability::associatedPrimes_gradedPiece_eventually_constant

- Declaração achada pelo gerador: PaperLib/RingTheory/Filtration/BrodmannStability.lean, linha 558 (a auditoria confere que é a declaração certa).
- Título no catálogo: "Brodmann's theorem for associated graded pieces"; nome pela regra 0: "Brodmann's for associated graded pieces" (a auditoria confere).
- Arquivo: PaperLib/RingTheory/Filtration/BrodmannStability.lean, linha 558 do catálogo; campo RingTheory.
- Código de auditoria do kit: 5c354f5d15135ac3ce524b021bb5740053bbdfd1f567bd570184c99a67ef247d
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.2307/2042097` (passo 1): Brodmann, M.; Asymptotic stability of Ass(M/I^n M); Proceedings of the American Mathematical Society; 1979; article-journal; doi:10.2307/2042097; https://doi.org/10.2307/2042097

### PAP-01-A3: PaperLib.Combinatorics.Digraph.MeynielExt::hasDirectedHamiltonCycle_of_isStronglyConnected_hasMeynielCondition

- Declaração achada pelo gerador: PaperLib/Combinatorics/Digraph/MeynielExt.lean, linha 1322 (a auditoria confere que é a declaração certa).
- Título no catálogo: "Meyniel's Theorem"; nome pela regra 0: "Meyniel's" (a auditoria confere).
- Arquivo: PaperLib/Combinatorics/Digraph/MeynielExt.lean, linha 1322 do catálogo; campo Combinatorics.
- Código de auditoria do kit: 17c5cf98d9b92c6bc1a5816c51c02662abb49d6cf393cf61052c807846bc8593
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.1016/0095-8956(73)90057-9` (passo 1): Meyniel, M; Une condition suffisante d'existence d'un circuit hamiltonien dans un graphe oriente; Journal of Combinatorial Theory, Series B; 1973; article-journal; doi:10.1016/0095-8956(73)90057-9; https://doi.org/10.1016/0095-8956(73)90057-9
  2. `10.1016/0095-8956(76)90063-0` (passo 1): Häggkvist, Roland; Thomassen, Carsten; On pancyclic digraphs; Journal of Combinatorial Theory, Series B; 1976; article-journal; doi:10.1016/0095-8956(76)90063-0; https://doi.org/10.1016/0095-8956(76)90063-0
  3. `10.1016/0012-365x(77)90034-6` (passo 1): Bondy, J.A.; Thomassen, C.; A short proof of Meyniel's theorem; Discrete Mathematics; 1977; article-journal; doi:10.1016/0012-365x(77)90034-6; https://doi.org/10.1016/0012-365x(77)90034-6

### PAP-01-A4: PaperLib.Analysis.TotalPositivity.Density::IsTotallyNonnegRect.exists_seq_isTotallyPositive_tendsto

- Declaração achada pelo gerador: PaperLib/Analysis/TotalPositivity/Density.lean, linha 321 (a auditoria confere que é a declaração certa).
- Título no catálogo: "Whitney's density theorem (sequential rectangular form, 1952)"; nome pela regra 0: "Whitney's density (sequential rectangular form)" (a auditoria confere).
- Arquivo: PaperLib/Analysis/TotalPositivity/Density.lean, linha 321 do catálogo; campo Analysis.
- Código de auditoria do kit: d03001e9e1858482413841914aef41e1ff2feb124ada16e3cc468808759149fe
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.1007/bf02786969` (passo 1): Whitney, A. M.; A reduction theorem for totally positive matrices; Journal d'Analyse Mathématique; 1952; journal-article; doi:10.1007/bf02786969; https://doi.org/10.1007/bf02786969
  2. `subadditivefunctionsonadistributivelatticeandanextensionofszszsinequality1967` (passo 1): Fan, Ky; Subadditive functions on a distributive lattice and an extension of Szász's inequality; Journal of Mathematical Analysis and Applications; 1967; article-journal; https://doi.org/10.1016/0022-247x(67)90056-x
  3. `aninequalityforsubadditivefunctionsonadistributivelatticewithapplicationtodeterminantalinequalities1968` (passo 1): Fan, Ky; An inequality for subadditive functions on a distributive lattice, with application to determinantal inequalities; Linear Algebra and its Applications; 1968; article-journal; https://doi.org/10.1016/0024-3795(68)90045-1

### PAP-01-A6: PaperLib.RingTheory.DifferenceRing.RittRaudenbush::exists_finset_perfectClosure_eq

- Declaração achada pelo gerador: PaperLib/RingTheory/DifferenceRing/RittRaudenbush.lean, linha 1137 (a auditoria confere que é a declaração certa).
- Título no catálogo: 'Ritt–Raudenbush Basis Theorem'; nome pela regra 0: 'Ritt–Raudenbush Basis' (a auditoria confere).
- Arquivo: PaperLib/RingTheory/DifferenceRing/RittRaudenbush.lean, linha 1137 do catálogo; campo RingTheory.
- Código de auditoria do kit: 7ed24e70e01cfaedb3278a72b5b4159faaeefd27bf7a63c829e3c2bf08afee32
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.1090/s0002-9947-1939-0000605-4` (passo 1): Ritt, J. F.; Raudenbush, H. W., Jr.; Ideal Theory and Algebraic Difference Equations; Transactions of the American Mathematical Society; 1939; article-journal; doi:10.1090/s0002-9947-1939-0000605-4; https://doi.org/10.1090/s0002-9947-1939-0000605-4

### PAP-01-A8: PaperLib.Analysis.CStarAlgebra.KleineckeShirokov::isQuasinilpotent_lie_of_lie_lie_eq_zero

- Declaração achada pelo gerador: PaperLib/Analysis/CStarAlgebra/KleineckeShirokov.lean, linha 411 (a auditoria confere que é a declaração certa).
- Título no catálogo: 'Kleinecke–Shirokov theorem for inner commutators'; nome pela regra 0: 'Kleinecke–Shirokov for inner commutators' (a auditoria confere).
- Arquivo: PaperLib/Analysis/CStarAlgebra/KleineckeShirokov.lean, linha 411 do catálogo; campo Analysis.
- Código de auditoria do kit: b6422ce48363cd9db255f956868caf90906798a3ca9db0dc414d74cb47aef395
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.1007/bf01362370` (passo 1): Singer, Isadore M.; Wermer, John; Derivations on commutative normed algebras; Mathematische Annalen; 1955; article-journal; doi:10.1007/bf01362370; https://doi.org/10.1007/bf01362370
  2. `10.1090/s0002-9939-1957-0087914-4` (passo 1): Kleinecke, David C.; On Operator Commutators; Proceedings of the American Mathematical Society; 1957; article-journal; doi:10.1090/s0002-9939-1957-0087914-4; https://doi.org/10.1090/s0002-9939-1957-0087914-4
  3. `10.2748/tmj/1178244484` (passo 1): Sakai, Shôichirô; On a conjecture of Kaplansky; Tohoku Mathematical Journal; 1960; article-journal; doi:10.2748/tmj/1178244484; https://doi.org/10.2748/tmj/1178244484

### PAP-01-A9: PaperLib.NumberTheory.NormalNumber.BorelWallChampernowne.BorelWallChampernowne::pillai_isBorelNormalBase_iff

- Declaração achada pelo gerador: PaperLib/NumberTheory/NormalNumber/BorelWallChampernowne/BorelWallChampernowne.lean, linha 927 (a auditoria confere que é a declaração certa).
- Título no catálogo: "Pillai's Theorem"; nome pela regra 0: "Pillai's" (a auditoria confere).
- Arquivo: PaperLib/NumberTheory/NormalNumber/BorelWallChampernowne/BorelWallChampernowne.lean, linha 927 do catálogo; campo NumberTheory.
- Código de auditoria do kit: 435fd7a337c93360a7524654fca8a121662b269269d57e991677a6115a36e2f2
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.1007/bf03019651` (passo 1): Borel, Émile; Les probabilités dénombrables et leurs applications arithmétiques; Rendiconti del Circolo Matematico di Palermo; 1909; article-journal; doi:10.1007/bf03019651; https://doi.org/10.1007/bf03019651
  2. `10.1007/bf01475864` (passo 1): Weyl, Hermann; Über die Gleichverteilung von Zahlen mod. Eins; Mathematische Annalen; 1916; article-journal; doi:10.1007/bf01475864; https://doi.org/10.1007/bf01475864
  3. `10.1007/bf03173913` (passo 1): Pillai, S. S.; On normal numbers; Proceedings of the Indian Academy of Sciences - Section A; 1940; article-journal; doi:10.1007/bf03173913; https://doi.org/10.1007/bf03173913
  4. `10.2140/pjm.1951.1.103` (passo 1): Niven, Ivan; Zuckerman, H.; On the definition of normal numbers; Pacific Journal of Mathematics; 1951; article-journal; doi:10.2140/pjm.1951.1.103; https://doi.org/10.2140/pjm.1951.1.103
  5. `10.2140/pjm.1952.2.23` (passo 1): Maxfield, John; A short proof of Pillai’s theorem on normal numbers; Pacific Journal of Mathematics; 1952; article-journal; doi:10.2140/pjm.1952.2.23; https://doi.org/10.2140/pjm.1952.2.23

### PAP-01-A12: PaperLib.RingTheory.Noncommutative.VRing::ideal_jacobson_eq_self

- Declaração achada pelo gerador: PaperLib/RingTheory/Noncommutative/VRing.lean, linha 159 (a auditoria confere que é a declaração certa).
- Título no catálogo: 'Michler–Villamayor intersection theorem'; nome pela regra 0: 'Michler–Villamayor intersection' (a auditoria confere).
- Arquivo: PaperLib/RingTheory/Noncommutative/VRing.lean, linha 159 do catálogo; campo RingTheory.
- Código de auditoria do kit: 3fb91d2045a21f121d1a8c4d67c832b66c10bfd8c60a31a7bf9df0619580b684
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.5948/9781614440086` (passo 1): McCoy, Neal H.; Rings and Ideals; Mathematical Association of America; 1948; book; doi:10.5948/9781614440086; https://doi.org/10.5948/9781614440086
  2. `10.1016/0021-8693(73)90088-4` (passo 1): Michler, Gerhard O.; Villamayor, Orlando E.; On rings whose simple modules are injective; Journal of Algebra; 1973; article-journal; doi:10.1016/0021-8693(73)90088-4; https://doi.org/10.1016/0021-8693(73)90088-4
  3. `vonneumannregularrings1979` (passo 1): Goodearl, Ken R.; Von Neumann Regular Rings; Pitman; 1979; book; https://openalex.org/W1603686988

### PAP-01-A13: PaperLib.NumberTheory.ArithmeticFunction.ErdosKac::tendsto_erdosKac_cardDistinctFactors

- Declaração achada pelo gerador: PaperLib/NumberTheory/ArithmeticFunction/ErdosKac.lean, linha 165 (a auditoria confere que é a declaração certa).
- Título no catálogo: 'Classical Erdős–Kac central limit theorem'; nome pela regra 0: 'Classical Erdős–Kac central limit' (a auditoria confere).
- Arquivo: PaperLib/NumberTheory/ArithmeticFunction/ErdosKac.lean, linha 165 do catálogo; campo NumberTheory.
- Código de auditoria do kit: a8e2f36bef0e961db59492b377c5605a6a74a87062f92af42cc9008395cb0e58
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.2307/2371483` (passo 1): Erdős, P.; Kac, M.; The Gaussian Law of Errors in the Theory of Additive Number Theoretic Functions; American Journal of Mathematics; 1940; article-journal; doi:10.2307/2371483; https://doi.org/10.2307/2371483
  2. `10.4064/aa-4-1-71-84` (passo 1): Rényi, A.; Turán, P.; On a theorem of Erdős-Kac; Acta Arithmetica; 1958; article-journal; doi:10.4064/aa-4-1-71-84; https://doi.org/10.4064/aa-4-1-71-84
  3. `10.1090/mmono/011` (passo 1): Kubilius, J.; Probabilistic Methods in the Theory of Numbers; American Mathematical Society; 1964; book; doi:10.1090/mmono/011; https://doi.org/10.1090/mmono/011

### PAP-01-A17: PaperLib.ModelTheory.Saturation.GoodUltraproduct::exists_actualization_of_consistent_locallyFinite

- Declaração achada pelo gerador: PaperLib/ModelTheory/Saturation/GoodUltraproduct.lean, linha 330 (a auditoria confere que é a declaração certa).
- Título no catálogo: 'Actualization Theorem'; nome pela regra 0: 'Actualization' (a auditoria confere).
- Arquivo: PaperLib/ModelTheory/Saturation/GoodUltraproduct.lean, linha 330 do catálogo; campo ModelTheory.
- Código de auditoria do kit: c469f67b55feadc4ff7c4df67fe59a9ab3815ba455e5627d37980ddf111ad75d
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.2307/1970549` (passo 1): Keisler, H. Jerome; Good Ideals in Fields of Sets; Annals of Mathematics; 1964; article-journal; doi:10.2307/1970549; https://doi.org/10.2307/1970549
  2. `modeltheory1966` (passo 1): Chang, Chen Chung; Keisler, H. Jerome; Model Theory; 1966; book; https://openalex.org/W2799061192

### PAP-01-A18: PaperLib.NumberTheory.NormalNumber.WallWeylChampernowneCope.WallBorelChampernowne::borelTheorem_aeReal_absolutelyNormalAllBases

- Declaração achada pelo gerador: PaperLib/NumberTheory/NormalNumber/WallWeylChampernowneCope/WallBorelChampernowne.lean, linha 1323 (a auditoria confere que é a declaração certa).
- Título no catálogo: "Émile Borel's normal number theorem (1909)"; nome pela regra 0: "Émile Borel's normal number" (a auditoria confere).
- Arquivo: PaperLib/NumberTheory/NormalNumber/WallWeylChampernowneCope/WallBorelChampernowne.lean, linha 1323 do catálogo; campo NumberTheory.
- Código de auditoria do kit: af88620db9815daf09bc7fdb7a85b0cb267712b6cf34c1fc1f1ef5c9e851bb6e
- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):
  1. `10.1007/bf03019651` (passo 1): Borel, Émile; Les probabilités dénombrables et leurs applications arithmétiques; Rendiconti del Circolo Matematico di Palermo; 1909; article-journal; doi:10.1007/bf03019651; https://doi.org/10.1007/bf03019651
  2. `10.1007/bf01475864` (passo 1): Weyl, Hermann; Über die Gleichverteilung von Zahlen mod. Eins; Mathematische Annalen; 1916; article-journal; doi:10.1007/bf01475864; https://doi.org/10.1007/bf01475864
  3. `10.1112/jlms/s1-8.4.254` (passo 1): Champernowne, David G.; The Construction of Decimals Normal in the Scale of Ten; Journal of the London Mathematical Society; 1933; article-journal; doi:10.1112/jlms/s1-8.4.254; https://doi.org/10.1112/jlms/s1-8.4.254
  4. `10.1007/bf03170534` (passo 1): Pillai, S. S.; On normal numbers; Proceedings of the Indian Academy of Sciences - Section A; 1939; article-journal; doi:10.1007/bf03170534; https://doi.org/10.1007/bf03170534
  5. `10.2140/pjm.1960.10.661` (passo 1): Schmidt, Wolfgang; On normal numbers; Pacific Journal of Mathematics; 1960; article-journal; doi:10.2140/pjm.1960.10.661; https://doi.org/10.2140/pjm.1960.10.661

## Campos que o pré-registro deixa para quem monta (montagem.yaml) e que a auditoria cega do kit confere

- `passo` e a escolha do enunciado dentro da obra (passo 2: i, ii ou iii), `identificacao_cega` no passo iii;
- `enunciado_classico` (transcrição), `referencia`, `edicao` (se não for a do `year`), `nota_notacao` (opcional);
- `obras_puladas` (obra, motivo `sem_enunciado` ou `nao_obtida`, registro das tentativas);
- `trechos_extra` (contexto e definições do PaperLib usados pelo enunciado; o gerador copia sem comentários);
- `axiomas` (#print axioms no commit 91adefe, com o link do log) e `original` (DOI ou link da obra; sem ele, o works.csv);
- `pontos_refuta` (etapa 2, depois de um refuta válido) e `auditoria_kit`.

## Limite de ~150 palavras (seção 3)

O pré-registro diz "~150 palavras" sem fixar a borda nem a regra de contagem. Contagem usada pelo gerador desde 09/12/2026: sequências separadas por espaço em branco no `enunciado_classico` (fórmulas e números contam como as palavras em que o espaço as divide); acima de 150, o kit dá só a referência e pede `fonte_aberta`. Nenhum item sai por isso sem decisão explícita registrada. Itens com transcrição entre 120 e 180 palavras (perto da borda) ficam declarados aqui:

- PAP-01-A4: 129 palavras (até 150: transcrito no kit; perto da borda, declarado)
- PAP-01-A9: 132 palavras (até 150: transcrito no kit; perto da borda, declarado)
- PAP-01-A18: 149 palavras (até 150: transcrito no kit; perto da borda, declarado)

## Substituições (seção 5; a auditoria cega do kit julga cada uma)

- A2 PaperLib.LinearAlgebra.Matrix.MagicMatrix::IsNatMagic.exists_eq_sum_permMatrix saiu: (c) nenhuma fonte dá um enunciado identificável pela regra da fonte: Falha (c): a única obra candidata (Sinkhorn e Knopp 1967; o recurso do passo 4 não tem livro anterior a 1980 no módulo) não dá enunciado identificável pelo nome 'Integer Birkhoff–von Neumann' (passos i, ii e iii; identificação cega NENHUM). Decidido antes de qualquer leitura; a auditoria cega do kit que entra no lugar julga a substituição. Registro: analises/PAP-01/montagem-registros/A2-identificacao-cega.md (2026-12-12) [motivo `sem_enunciado`]. Entrou PaperLib.Computability.TuringDegree.DeltaTwo::turingReducible_iterate_jump_iff_exists_iterConverges (posição 11 da ordem), como A11.
- A7 PaperLib.NumberTheory.ContinuedFractions.DiophantineConvergents.LegendreHurwitz::levy_ae_tendsto_log_convergent_den saiu: (c) nenhuma fonte dá um enunciado identificável pela regra da fonte: Falha (c): as duas obras candidatas (Hurwitz 1891 e Good 1941; o recurso do passo 4 não tem livro anterior a 1980 no módulo, segundo o gerador) não dão enunciado identificável pelo nome 'Khinchin–Lévy (logarithmic form)' (passos i, ii e iii; identificação cega NENHUM nas duas). Decidido antes de qualquer leitura (entries/PAP-01.yaml sem leituras); a auditoria cega do kit que entra no lugar julga a substituição. Registro: analises/PAP-01/montagem-registros/identificacao-cega-2026-12-12.md (2026-12-12) [motivo `sem_enunciado`]. Entrou PaperLib.RingTheory.Noncommutative.VRing::ideal_jacobson_eq_self (posição 12 da ordem), como A12.
- A10 PaperLib.GroupTheory.Solvable.ResiduallySolvable::isResiduallyFiniteSolvable_of_normal_finiteIndex saiu: (c) nenhuma fonte dá um enunciado identificável pela regra da fonte: Falha (c): a única obra candidata (Gruenberg 1957) não dá enunciado identificável pelo nome 'Finite-index solvable-quotient extension': a identificação cega da montagem (Lemma 1.5, com ressalva) e a refeita pela auditoria cega do kit (NENHUM) divergem, e pelo passo 2 (iii) a obra não serve; não há recurso do passo 4. Decidido antes de qualquer leitura; a auditoria cega do kit que entra no lugar julga a substituição. Registro: analises/PAP-01/montagem-registros/identificacao-cega-2026-12-12.md (2026-12-12) [motivo `sem_enunciado`]. Entrou PaperLib.NumberTheory.ArithmeticFunction.ErdosKac::tendsto_erdosKac_cardDistinctFactors (posição 13 da ordem), como A13.
- A5 PaperLib.Combinatorics.SimpleGraph.LineGraphIsomorphism::iso_of_lineGraph_iso saiu: (d) o enunciado clássico não pode ser dado ao leitor por nenhuma fonte citável: Falha (d), decisão do autor em 12/12/2026 pelo pré-registro: com as definições de N, §1 (graph e connected, de que o Theorem 1 depende), a transcrição passa de ~150 palavras, e não há fonte aberta da p. 150 do Amer. J. Math. 1932 (a obra N está aberta na AMS, mas não traz o Theorem 1). Decidido antes de qualquer leitura (entries/PAP-01.yaml sem leituras); a auditoria cega do kit que entra no lugar julga a substituição. Registro: analises/PAP-01/montagem-registros/auditoria-kits-2026-12-12-pendentes.md (A5) e identificacao-cega-2026-12-12-rodada3.md#a5-falha-d (2026-12-12) [motivo `sem_fonte_citavel`]. Entrou PaperLib.Analysis.OrthogonalPolynomials.MultipleOrthogonal.SimultaneousQuadrature::simultaneousQuad_exact_borges_odd_snd (posição 14 da ordem), como A14.
- A11 PaperLib.Computability.TuringDegree.DeltaTwo::turingReducible_iterate_jump_iff_exists_iterConverges saiu: (c) nenhuma fonte dá um enunciado identificável pela regra da fonte: Falha (c): as duas obras candidatas (Shoenfield 1959 e Gold 1965; a terceira obra da anotação é de 1989, fora do corte, e o recurso do passo 4 não tem livro anterior a 1980 no módulo, segundo o gerador) não dão enunciado identificável pelo nome 'Iterated Shoenfield Limit for sets' (passos i, ii e iii; identificação cega NENHUM nas duas, com as obras inteiras). Decidido antes de qualquer leitura (entries/PAP-01.yaml sem leituras); a auditoria cega do kit que entra no lugar julga a substituição. Registro: analises/PAP-01/montagem-registros/identificacao-cega-2026-12-12-rodada3.md#a11-gold (2026-12-12) [motivo `sem_enunciado`]. Entrou PaperLib.Analysis.Polynomial.GraceSzego::exists_isRoot_eq_neg_mul_of_binomial_szegoComposition (posição 15 da ordem), como A15.
- A14 PaperLib.Analysis.OrthogonalPolynomials.MultipleOrthogonal.SimultaneousQuadrature::simultaneousQuad_exact_borges_odd_snd saiu: (c) nenhuma fonte dá um enunciado identificável pela regra da fonte: Falha (c): a única obra candidata (Golub e Welsch 1969; o recurso do passo 4 não tem livro anterior a 1980 no módulo, segundo o gerador) não dá enunciado identificável pelo nome 'Odd-node Borges for `μ 1` (`2m + 1` nodes, multi-index `(m + 1, m)`)' (passos i, ii e iii; identificação cega NENHUM, também com o nome como a regra 0 do gerador o deixou, sem os números). Decidido antes de qualquer leitura (entries/PAP-01.yaml sem leituras); a auditoria cega do kit que entra no lugar julga a substituição. Registro: analises/PAP-01/montagem-registros/identificacao-cega-2026-12-13-rodada4.md#a14-golub-welsch (2026-12-13) [motivo `sem_enunciado`]. Entrou PaperLib.Statistics.GraphicalModel.ChordalJunctionTreeLaurit.ChordalGraphicalModel::gaussianGraphical_precisionZero_iff_condIndep (posição 16 da ordem), como A16.
- A15 PaperLib.Analysis.Polynomial.GraceSzego::exists_isRoot_eq_neg_mul_of_binomial_szegoComposition saiu: (c) nenhuma fonte dá um enunciado identificável pela regra da fonte: Falha (c): a única obra candidata (A. Cohn 1922; o recurso do passo 4 não tem livro anterior a 1980 no módulo, segundo o gerador) não dá enunciado identificável pelo nome "Szegő's Composition (Binomial-Sum Form)" (passos i, ii e iii; identificação cega NENHUM; o Satz IV, p. 141, é só o caso do círculo unitário e é atribuído a Grace). Decidido antes de qualquer leitura (entries/PAP-01.yaml sem leituras); a auditoria cega do kit que entra no lugar julga a substituição. Registro: analises/PAP-01/montagem-registros/identificacao-cega-2026-12-13-rodada4.md#a15-cohn (2026-12-13) [motivo `sem_enunciado`]. Entrou PaperLib.ModelTheory.Saturation.GoodUltraproduct::exists_actualization_of_consistent_locallyFinite (posição 17 da ordem), como A17.
- A16 PaperLib.Statistics.GraphicalModel.ChordalJunctionTreeLaurit.ChordalGraphicalModel::gaussianGraphical_precisionZero_iff_condIndep saiu: (c) nenhuma fonte dá um enunciado identificável pela regra da fonte: Falha (c): as duas obras candidatas (Dempster 1972 e Gavril 1974; o recurso do passo 4 não tem livro anterior a 1980 no módulo, segundo o gerador) não dão enunciado identificável pelo nome "Dempster's Gaussian precision-zero and graphical Markov equivalence" (passos i, ii e iii; identificação cega NENHUM nas duas, com as obras inteiras). Decidido antes de qualquer leitura (entries/PAP-01.yaml sem leituras); a auditoria cega do kit que entra no lugar julga a substituição. Registro: analises/PAP-01/montagem-registros/identificacao-cega-2026-12-13-rodada5.md#a16-gavril (2026-12-13) [motivo `sem_enunciado`]. Entrou PaperLib.NumberTheory.NormalNumber.WallWeylChampernowneCope.WallBorelChampernowne::borelTheorem_aeReal_absolutelyNormalAllBases (posição 18 da ordem), como A18.

Ids sorteados (amostra, na ordem): PaperLib.RingTheory.Filtration.BrodmannStability::associatedPrimes_gradedPiece_eventually_constant, PaperLib.LinearAlgebra.Matrix.MagicMatrix::IsNatMagic.exists_eq_sum_permMatrix, PaperLib.Combinatorics.Digraph.MeynielExt::hasDirectedHamiltonCycle_of_isStronglyConnected_hasMeynielCondition, PaperLib.Analysis.TotalPositivity.Density::IsTotallyNonnegRect.exists_seq_isTotallyPositive_tendsto, PaperLib.Combinatorics.SimpleGraph.LineGraphIsomorphism::iso_of_lineGraph_iso, PaperLib.RingTheory.DifferenceRing.RittRaudenbush::exists_finset_perfectClosure_eq, PaperLib.NumberTheory.ContinuedFractions.DiophantineConvergents.LegendreHurwitz::levy_ae_tendsto_log_convergent_den, PaperLib.Analysis.CStarAlgebra.KleineckeShirokov::isQuasinilpotent_lie_of_lie_lie_eq_zero, PaperLib.NumberTheory.NormalNumber.BorelWallChampernowne.BorelWallChampernowne::pillai_isBorelNormalBase_iff, PaperLib.GroupTheory.Solvable.ResiduallySolvable::isResiduallyFiniteSolvable_of_normal_finiteIndex.

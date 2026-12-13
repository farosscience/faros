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

## Movida em 13/12/2026 (rodada 5) de auditoria-kits-2026-12-12.md

Auditou o kit do A1 com o código 3440cc3b…. O kit mudou depois pelas ressalvas das rodadas 2 a 4 (rodada 5, 13/12/2026) e foi auditado de novo em `analises/PAP-01/kits-auditoria/auditoria-kits-2026-12-13-rodada5.md`.

### PAP-01-A1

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

## Movida em 13/12/2026 (rodada 5) de auditoria-kits-2026-12-12.md

Auditou o kit do A4 com o código de3e2ad6…. O kit mudou depois pelas ressalvas das rodadas 2 a 4 (rodada 5, 13/12/2026) e foi auditado de novo em `analises/PAP-01/kits-auditoria/auditoria-kits-2026-12-13-rodada5.md`.

### PAP-01-A4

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

## Movida em 13/12/2026 (rodada 5) de auditoria-kits-2026-12-12.md

Auditou o kit do A8 com o código 269dc024…. O kit mudou depois pelas ressalvas das rodadas 2 a 4 (rodada 5, 13/12/2026) e foi auditado de novo em `analises/PAP-01/kits-auditoria/auditoria-kits-2026-12-13-rodada5.md`.

### PAP-01-A8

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

## Movida em 13/12/2026 (rodada 5) de auditoria-kits-2026-12-13.md

Auditou o kit do A3 com o código 4e2bd757…. O kit mudou depois pelas ressalvas das rodadas 2 a 4 (rodada 5, 13/12/2026) e foi auditado de novo em `analises/PAP-01/kits-auditoria/auditoria-kits-2026-12-13-rodada5.md`.

### PAP-01-A3

- FASE 1: Obra 1 (A3_Meyniel_1973.pdf, M. Meyniel, J. Combinatorial Theory (B) 14, 137-147, 1973): tem um enunciado próprio identificável. É o THÉORÈME da p. 138, sem número e o único teorema principal da obra ("Soit G = (X, U) un 1-graphe fortement connexe à n sommets vérifiant la condition (1) ... G est hamiltonien."). Os Corollaires 1-4 da p. 146 são resultados de outros autores (Camion, Ghouila-Houri, Woodall, Ore), e o Lemme 4.1 é interno à prova. A identificação é pelo passo (iii): o nome "Meyniel" só aparece como autor. NOME.txt não pede segunda identificação. Gravei em FASE1.md antes de abrir fase2/.
- REGRA DA FONTE: As três candidatas são obras "proves" anteriores a 1980 e estão na ordem de ano do passo 1: Meyniel 1973, Häggkvist–Thomassen 1976, Bondy–Thomassen 1977. Não há empate, e a ordem por ano bate com as obras da anotação mostradas no Text-2. Nenhuma obra foi pulada. A escolhida foi a primeira, pelo passo iii. A justificativa dos passos anteriores confere. (i) A nota da anotação, citada no Text-2, não localiza número nem página. (ii) Nenhum enunciado da obra traz o nome literalmente.
- IDENTIFICAÇÃO: A minha coincide com a de quem montou: o Théorème da p. 138.
- TRANSCRIÇÃO: Conferi o enunciado_classico contra as imagens das pp. 137-138. Coincide palavra por palavra e símbolo por símbolo: Théorème, condição (1), "G est hamiltonien" e os parágrafos de definição. As grafias "couplet" e "l'un des arc" estão como impressas. Há só diferenças tipográficas: ⩾ por ≥ e Γ_G com subscrito em "_". A cópia não traz nada da "Démonstration". Contei 278 palavras separadas por espaço (o D3 diz 277; a diferença é irrelevante). Como passa de 150, o kit dá só a referência e a fonte_aberta, como a regra pede.
- CORTES E DEFINIÇÕES: Os três cortes estão marcados com [...]. São eles: "Les notations sont celles de [1].", as definições de sous-graphe engendré e partiel, e a notação (xy)_{X_i} usada só na prova. Nenhum tira hipótese ou definição de que o enunciado dependa. Ficaram as definições necessárias: 1-graphe, sommets, arcs, fini, sans boucles (convenção "nous ne considérerons que des 1-graphes finis sans boucles"), Γ±, d±, chemin, circuit, élémentaire, hamiltonien, adjacents, fortement connexe. Nenhuma definição necessária falta. Mesmo assim, como o kit não transcreve, o leitor lê tudo direto na obra.
- NOTA: A nota de notação é neutra e correta ("couplet" e "l'un des arc" estão de fato assim no impresso). Observação: ela fala de subscritos "_" de uma transcrição que o leitor não recebe. É inócua.
- REFERÊNCIA: Autor, revista, volume 14, ano 1973, pp. 137-147, Théorème sem número na p. 138 e definições nas pp. 137-138 conferem com as imagens. Detalhe: o título impresso traz "Graphe Oriente", sem acento, e a referência escreve "orienté". A revista aparece impressa como "Journal of Combinatorial Theory (B)", que equivale a "Series B". O DOI não aparece nas páginas, mas o campo de título do PDF é "PII: 0095-8956(73)90057-9", que bate com o DOI 10.1016/0095-8956(73)90057-9. A edição é a de 1973, a original.
- LEAN E TRECHOS: A declaração é a do item, PaperLib.Combinatorics.Digraph.MeynielExt::hasDirectedHamiltonCycle_of_isStronglyConnected_hasMeynielCondition, na linha 1322 de MeynielExt.lean. A cópia não traz docstring, comentários do PaperLib nem prova. Ela termina em ":= by" seguido de uma linha de comentário do Faros avisando que a prova ficou de fora. Os 12 trechos_extra conferem linha a linha com as cópias dos .lean. Trazem: IsLoopless, outDegree, inDegree (Basic), totalDegree (RobustExpander), IsStronglyConnected (Connectivity), HasDirectedHamiltonCycle (AbsorbingHamiltonicity) e HasMeynielCondition (MeynielExt). Trazem também o contexto de namespace, section, variable e "open Finset", de que depende a notação #{...}. Nenhum vem de dependência externa (D2 não se aplica). Na Mathlib fc4f59e só existe a estrutura Digraph (Adj). Nenhuma daquelas definições existe lá, então elas são necessárias. Também conferi a seção MeynielTheorem: ela só declara variable {V : Type*}, igual ao trecho. Os trechos não trazem nada da prova. O sha256sum -c dentro de kit/ deu OK nos 8 arquivos.
- NEUTRALIDADE: GUIDE, Text-1, Text-2, CARTAO.json e REGRA-DA-FONTE.md não opinam sobre a correspondência. O Text-1 não traz a relação exactMatch, a nota, o docstring nem a prova. Esses itens só aparecem no Text-2, depois do voto. O título do GUIDE é uma pergunta neutra.
- SUBSTITUIÇÕES: kit/SUBSTITUICOES.txt está vazio (0 bytes). A3 é item da amostra original e nenhum item saiu em favor dele. As substituições listadas em ITENS-secao.md (A2, A7, A10, A5, A11) são de outros kits e não cabe julgá-las aqui.
- FONTE ABERTA: A fonte_aberta é https://doi.org/10.1016/0095-8956(73)90057-9. Sem web, daqui só dá para conferir que o DOI corresponde à obra escolhida (pelo PII do PDF). Não dá para conferir se o link abre sem login; isso não quer dizer que a fonte seja fechada.
- BLOQUEANTES: nenhum
- RESSALVAS: (1) A contagem de palavras deu 278 aqui contra 277 no D3; as duas passam de 150. (2) A referência acentua "orienté", mas o título impresso diz "Oriente". (3) A cópia Lean termina em ":= by" e não em ":="; a linha seguinte é um comentário do Faros sem conteúdo da prova. (4) A nota de notação menciona subscritos de uma transcrição que o leitor não recebe. (5) O acesso aberto do DOI não pôde ser conferido daqui.
- CÓDIGO DO KIT CONFERIDO: 4e2bd757061191959a1c2c1163eaed784e306dfe8f0279bf3ff4e66cd9a598a2 (igual ao código em ITENS-secao.md)

VEREDITO: aprovado

## Movida em 13/12/2026 (rodada 5) de auditoria-kits-2026-12-13.md

Auditou o kit do A6 com o código 889005ef…. O kit mudou depois pelas ressalvas das rodadas 2 a 4 (rodada 5, 13/12/2026) e foi auditado de novo em `analises/PAP-01/kits-auditoria/auditoria-kits-2026-12-13-rodada5.md`.

### PAP-01-A6

- FASE 1: uma obra candidata, Ritt e Raudenbush, "Ideal theory and algebraic difference equations" (1939). Identifiquei o THEOREM do §10, p. 449 ("For any difference field 𝒥, the ring of difference polynomials in the unknowns y1, …, yn is a difference ring with a basis theorem."). Os enunciados da obra não têm nome nem número. A introdução anuncia "a basis theorem for infinite systems of difference polynomials", e esse é o enunciado principal, não um lema nem um corolário. O teorema do §8 (decomposição em primos) e os Lemas I–III não são ele. O NOME.txt não pede segunda identificação. Gravei em FASE1.md antes de abrir fase2/.
- REGRA DA FONTE: aplicada corretamente. Há uma única obra `proves` anterior a 1980 (a outra obra do registro, Levin 2008, fica fora do corte). Não há pulos e o registro diz "nenhuma". Usou-se o passo iii, com justificativa certa para os anteriores: (i) a nota da anotação (vista no Text-2) não localiza número nem página; (ii) nenhum enunciado da obra traz o nome. O passo 4 não foi preciso. A edição é a de 1939.
- IDENTIFICAÇÃO: coincide. Quem montou escolheu o mesmo teorema do §10, p. 449, e a identificação cega registrada também o escolheu.
- TRANSCRIÇÃO: conferi palavra por palavra e símbolo por símbolo contra as pp. 445–449: o teorema do §10 e os trechos dos §§1, 2, 3, 4, 5, 7 e 9 conferem com a obra. Só os marcadores de rodapé foram omitidos, e isso está declarado na nota. Não há nada da prova. Pela minha contagem (sequências separadas por espaço, sobre o enunciado_classico do montagem-item.yaml) são 594 palavras, não as 463 do desvio D3. As duas contagens passam de 150, então o kit corretamente só dá a referência e a fonte_aberta.
- CORTES E DEFINIÇÕES: todo corte está marcado com [...]. Os cortes tiram consequências ou observações: no §1 "In everything which follows…", no §3 "Thus, if a is in π…", no §4 a definição de prime, no §9 "Because the transform of unity is unity…" e "Any form of this ring will be called…". Nenhum tira hipótese ou definição de que o enunciado dependa. As definições necessárias estão todas presentes: difference ring/field, transform, difference ideal, perfect, {σ}, basis, "difference ring with a basis theorem", difference polynomial, transform de uma forma e o anel de formas. Os rodapés omitidos (van der Waerden, "marks" no §5, ordens negativas no §3) não são necessários. No kit, de qualquer modo, o leitor lê esses trechos na obra.
- NOTA: neutra e correta em relação à transcrição do montagem. Ressalva: no kit não há transcrição, e a nota fala de rótulos [§n, p. m:] e de [...] que não aparecem no arquivo. Isso é inócuo, mas fica deslocado.
- REFERÊNCIA: conferem pelas imagens os autores (J. F. Ritt e H. W. Raudenbush, Jr.), o título, o ano de 1939 (cabeçalho [November] e "1939]"), as páginas 445–452, o teorema do §10 sem número na p. 449 e as definições nas pp. 445–449. O nome da revista e o volume 46 não aparecem nas imagens; o volume só é coerente com o "1939-046" da URL da AMS. O DOI também não dá para conferir daqui.
- LEAN E TRECHOS: a declaração é MvPolynomial.exists_finset_perfectClosure_eq, na linha 1137 de RittRaudenbush.lean (módulo PaperLib.RingTheory.DifferenceRing.RittRaudenbush). Está sem prova, docstring ou comentário; termina em ":= by" seguido de uma linha de comentário do gerador avisando que a prova foi omitida, um detalhe menor. Os trechos_extra conferem com as linhas das cópias: Ideal.IsDifference (Ideal 88–97), Ideal.IsPerfectDifference (684–694), MvPolynomial.differenceEndo (Polynomial 127–134), Ideal.perfectClosure (WellMixed 406–409), mais os namespaces, sections e variables do contexto. As quatro definições não existem na Mathlib fc4f59e; lá há só um `perfectClosure` de IntermediateField, que não é o usado. Não falta nenhuma definição do PaperLib e não há nada de prova nos trechos. sha256sum -c dá OK nos 8 arquivos.
- NEUTRALIDADE: GUIDE, Text-1, CARTAO.json e o arquivo do enunciado clássico não opinam sobre a correspondência. A docstring, a anotação (exactMatch, nota) e a prova só aparecem no Text-2, que é a etapa 2. Há uma ressalva sobre o REGRA-DA-FONTE.md, descrita em RESSALVAS.
- SUBSTITUIÇÕES: kit/SUBSTITUICOES.txt está vazio (0 bytes), então não há saída a julgar neste kit. As substituições listadas em ITENS-secao.md (A2, A7, A10, A5 e A11) pertencem a outros kits.
- FONTE ABERTA: https://www.ams.org/journals/tran/1939-046-00/S0002-9947-1939-0000605-4. Sem web, não dá para conferir daqui se o link abre sem login nem se dá ao leitor o texto das pp. 445–449. Só confere que a URL é coerente com a obra (Trans. AMS 1939, vol. 46). Isso não quer dizer que a fonte seja fechada.
- BLOQUEANTES: nenhum
- RESSALVAS: (1) A contagem de 463 palavras do desvio D3 não se reproduz: contei 594. Isso não muda nada, porque as duas passam de 150. (2) A nota de notação do arquivo clássico descreve rótulos e [...] de uma transcrição que o kit não mostra. (3) A declaração Lean termina em ":= by" com uma linha de comentário do gerador. (4) O REGRA-DA-FONTE.md cita a "anotação do registro exactMatch" e o título do catálogo. Não está entre os arquivos da etapa 1 no CARTAO.json, mas convém não entregá-lo ao leitor antes do voto. (5) O volume 46 e a revista não aparecem nas imagens da obra. (6) O leitor depende de conseguir ler o PDF pela página da AMS: não testado daqui.
- CÓDIGO DO KIT CONFERIDO: 889005ef9b0fa3db9474862e1ba83b4a678f5289d1b4d33352efe92778ad9b2e (igual ao de ITENS-secao.md)

VEREDITO: aprovado

## Movida em 13/12/2026 (rodada 5) de auditoria-kits-2026-12-13.md

Auditou o kit do A9 com o código 6d9309a1…. O kit mudou depois pelas ressalvas das rodadas 2 a 4 (rodada 5, 13/12/2026) e foi auditado de novo em `analises/PAP-01/kits-auditoria/auditoria-kits-2026-12-13-rodada5.md`.

### PAP-01-A9

- FASE 1: Gravada em FASE1.md antes de abrir fase2/. Nome "Pillai's"; NOME.txt não pede segunda identificação. (1) Borel 1909: NENHUM. A obra define número simplesmente normal, "entièrement normal" e absolutamente normal (§§11–13, pp. 260–261) e dá a propriedade das frequências de blocos, mas não enuncia nenhuma equivalência de definições. (2) Weyl 1916: NENHUM. São os Sätze 1–21 sobre equidistribuição mod 1, lidos por OCR das imagens; não há nada sobre números normais em base r. (3) Pillai 1940: THEOREM II, p. 184 ("The two definitions are equivalent."), com as Definitions A e B e a definição de "simply normal" do §1, p. 179. O outro "THEOREM" da obra (p. 182) é o de Champernowne.
- REGRA DA FONTE: A ordem das candidatas por ano está correta (1909, 1916, 1940, 1951, 1952, sem empate) e não há recurso do passo 4. Os pulos de Borel e Weyl estão registrados com motivo sem_enunciado, passos i/ii/iii e local de registro, e conferem com a minha fase 1. As referências citadas nos registros também conferem com as obras (§12, pp. 260–261 em Borel; Satz 21 em Weyl). O passo iii está bem justificado: a nota da anotação (vista em Text-2) não dá número nem página, e nenhum enunciado da obra traz o nome "Pillai". A identificação cega da montagem foi registrada.
- IDENTIFICAÇÃO: Coincide. A montagem e a minha fase 1 apontam o THEOREM II, p. 184, com as definições da p. 179, e as duas afastam o THEOREM de Champernowne.
- TRANSCRIÇÃO: Conferi contra as imagens das pp. 179 e 184 e está correta palavra por palavra e símbolo por símbolo: "LET F (m, R, b, x) ... for every b < R ... simply normal in the scale of R.", as Definitions A e B e "THEOREM II: The two definitions are equivalent." Não entra nada da prova. São 131 palavras, abaixo do limite de 150, então não precisa de fonte_aberta. As diferenças são só tipográficas: o itálico de "simply normal" e "normal" se perdeu, os expoentes viraram ^ e a marca espúria em "Definition A" foi tirada (a nota declara isso).
- CORTES E DEFINIÇÕES: Há um único corte, marcado com [...], entre a p. 179 e a p. 184. Ele tira a motivação, as notações da prova de Champernowne, os Lemmas 1–9 e a frase de prova "Definition B obviously implies definition A...". A frase "Unless otherwise mentioned, the scale of notation is 10" também sai, mas não vale para o Theorem II, que é na escala r. O corte não tira nenhuma hipótese nem definição de que o enunciado dependa, e as definições necessárias (simply normal, A, B) estão presentes.
- NOTA: É neutra e correta (^ para expoentes, marca espúria em "Definition A", páginas de origem, prova omitida). Ela não menciona a perda do itálico, o que é irrelevante.
- REFERÊNCIA: Autor (S. S. Pillai), título ("On normal numbers"), ano (1940, "Received April 25, 1940"), páginas 179–184, Theorem II na p. 184 e definições na p. 179 conferem com as imagens. O nome da revista e a "Section A" não aparecem nas páginas do PDF, então não dá para conferi-los daqui; batem com o catálogo e o DOI. O volume não está na referência do kit e também não dá para conferi-lo pelas imagens. Edição: a de 1940, coerente com o year.
- LEAN E TRECHOS: A declaração é a do item (PaperLib.NumberTheory.NormalNumber.BorelWallChampernowne.BorelWallChampernowne::pillai_isBorelNormalBase_iff, linha 927 da cópia de 91adefe). Ela está cortada em ":= by", seguida só do marcador do gerador, sem prova, docstring nem comentário. Os trechos de Basic.lean (51; 59–60 digitCount; 205–209 IsSimplyNormal; 255–256 IsNormalInBase) e de BorelWallChampernowne.lean (147–148 IsSimplyNormalBase; 228–229 IsBorelNormalBase) são exatamente os da cópia, sem prova. Conferi que nenhuma dessas definições existe na Mathlib fc4f59e, e o restante que o enunciado usa (Int.fract, Nat.floor, Finset, Filter.Tendsto) é da Mathlib. Os trechos 86-86 e 88-88 são linhas em branco: a numeração está deslocada em um, porque "namespace PaperLib.NumberTheory.NormalMoreauKakutani" está na linha 85 e "open Filter MeasureTheory" na 87. Por isso aparecem no kit dois cabeçalhos "Context..." vazios, o que não muda o sentido do enunciado. O sha256sum -c dentro de kit/ deu OK para os 8 arquivos.
- NEUTRALIDADE: GUIDE, Text-1, CARTAO.json e REGRA-DA-FONTE.md não opinam sobre a correspondência. A etapa 1 não traz relação exactMatch, nota, docstring nem prova; tudo isso fica no Text-2, na etapa 2. O REGRA-DA-FONTE.md não entra nos arquivos da etapa 1 do CARTAO.
- SUBSTITUIÇÕES: kit/SUBSTITUICOES.txt está vazio (hash do arquivo vazio), e A9 está na amostra original sorteada; não há saída a julgar para este kit. As substituições de A2, A7, A10, A5 e A11 listadas em ITENS-secao.md pertencem a outros kits e não foram julgadas aqui.
- FONTE ABERTA: Não há nem é exigida, porque são 131 palavras.
- BLOQUEANTES: nenhum
- RESSALVAS: (1) Os trechos_extra 86-86 e 88-88 apontam para linhas em branco, porque estão deslocados em um em relação a 85 e 87. Convém corrigir para 85-85 e 87-87 ou removê-los. (2) A referência não traz o volume da revista, que não dá para conferir pelas imagens. (3) No arquivo Lean do kit, "namespace Real" (Basic.lean:51) aparece sem o fechamento e antes das definições de BorelWallChampernowne, que estão em outro namespace. Isso é só apresentação. (4) O item 4 do Text-2 mistura português ("no formal-papers", "trecho arquivado em") num texto em inglês, o que é cosmético. (5) O itálico do original se perdeu na transcrição, sem efeito no conteúdo.
- CÓDIGO DO KIT CONFERIDO: 6d9309a11f73bbccec1d0fb9f32a7261098e759add8696627d3f5e3cdb43b983 (igual ao de ITENS-secao.md)

VEREDITO: aprovado

## Movida em 13/12/2026 (rodada 5) de auditoria-kits-2026-12-13.md

Auditou o kit do A13 com o código 8c380dc0…. O kit mudou depois pelas ressalvas das rodadas 2 a 4 (rodada 5, 13/12/2026) e foi auditado de novo em `analises/PAP-01/kits-auditoria/auditoria-kits-2026-12-13-rodada5.md`.

### PAP-01-A13

- FASE 1: Gravei FASE1.md antes de abrir fase2/. Obra 1 (Erdős–Kac 1940, pp. 738–742): CONTÉM. É o THEOREM sem número da p. 739, com as hipóteses e definições do §1 da p. 738. O caso ν(m) da introdução é, nas palavras dos próprios autores, um caso particular do teorema principal (pp. 738 e 742), e pela regra vale o principal. Segunda identificação, "Finite-index solvable-quotient extension" em Gruenberg 1957: NENHUM. O que mais se parece é o Lema 1.5 (p. 33), que vale para uma propriedade-raiz 𝒫 geral, e a observação sem número da p. 38 sobre extensão finita de grupo residualmente finito. Os dois só se parecem com o nome ou são caso particular.
- REGRA DA FONTE: A ordem das candidatas está certa pelo year: Erdős–Kac 1940, Rényi–Turán 1958, Kubilius 1964. Harper 2009 aparece na anotação do Text-2, mas fica fora pelo corte de 1980. Nenhuma obra foi pulada e a primeira foi usada. O passo é o iii. A justificativa dos passos anteriores se sustenta: (i) a nota da anotação no Text-2 não localiza número nem página; (ii) o Theorem da obra não tem nome. A identificação cega está registrada.
- IDENTIFICAÇÃO: Coincide com a minha: o Theorem da p. 739 com o §1 da p. 738.
- TRANSCRIÇÃO: Conferi palavra por palavra e símbolo por símbolo contra as imagens das pp. 738–739, e confere. Vai de "1. In what follows…" até "…= D(ω).", sem nada da prova. Dá 111 palavras, abaixo de 150, então não precisa de fonte_aberta. Diferenças só tipográficas: o itálico foi perdido, os índices foram linearizados e o expoente ½ virou ^{1/2}.
- CORTES E DEFINIÇÕES: Não há corte. O trecho é contínuo, e o que separa as duas páginas é só o cabeçalho e as notas de rodapé, que não entram. Estão todas as definições de que o teorema depende: p primo, ω real, f aditiva com f(p^α)=f(p) e |f(p)|≦1, A_n, B_n e D(ω). Não falta nenhuma.
- NOTA: É neutra e correta, mas incompleta num detalhe. Ela diz que só π^{-1/2} está impresso como π^{-½}, mas o expoente de B_n também está impresso como ½ na fonte, e o kit o escreve como ^{1/2}. Não muda o conteúdo.
- REFERÊNCIA: Autores, título e pp. 738–742 conferem com as imagens, e a localização (Theorem da p. 739 com o §1 da p. 738) também. Não dá para conferir pelas imagens a revista (American Journal of Mathematics) nem o ano 1940: as páginas mostram só "Received December 7, 1939". A referência não traz o volume.
- LEAN E TRECHOS: A declaração do arquivo do kit é idêntica à da linha 165 de lean/…/ErdosKac.lean (módulo PaperLib.NumberTheory.ArithmeticFunction.ErdosKac, nome tendsto_erdosKac_cardDistinctFactors). Está cortada no ":= by", sem prova, sem docstring e sem comentários do PaperLib. O trecho_extra das linhas 43–46 é só o contexto open/namespace e não tem nada da prova. O enunciado usa só nomes da Mathlib, conferidos em fc4f59e: ArithmeticFunction.cardDistinctFactors (Misc.lean:328), ProbabilityTheory.cdf (CDF.lean:56), gaussianReal (Gaussian/Real.lean:219), além de Finset.Icc, ⌊⌋₊, Real.log e Real.sqrt. Portanto não falta nenhuma definição do PaperLib. sha256sum -c deu OK nos 8 arquivos.
- NEUTRALIDADE: GUIDE, Text-1, CARTAO.json e REGRA-DA-FONTE.md não opinam sobre a correspondência. A anotação (exactMatch e nota), o docstring, a prova e os axiomas aparecem só no Text-2. O REGRA-DA-FONTE.md não entra na etapa 1 segundo o CARTAO.json.
- SUBSTITUIÇÕES: Saiu PaperLib.GroupTheory.Solvable.ResiduallySolvable::isResiduallyFiniteSolvable_of_normal_finiteIndex (motivo sem_enunciado, caso (c)). A saída se justifica pela regra. A identificação da montagem (Lema 1.5, com ressalva) diverge da cega, e pelo passo 2 (iii) a obra não serve. A minha segunda identificação também deu NENHUM. Não há outra obra candidata. Não consigo conferir daqui que o passo 4 não tem livro anterior a 1980 no módulo: fica a afirmação do gerador.
- FONTE ABERTA: Não há fonte_aberta e ela não é necessária (111 palavras). O DOI 10.2307/2371483 não foi consultado, porque esta auditoria é sem web.
- BLOQUEANTES: nenhum
- RESSALVAS: (1) A nota_notacao poderia citar também o expoente ½ de B_n. (2) A referência não traz o volume da revista, e revista e ano não se confirmam pelas imagens. (3) A ausência de livro anterior a 1980 no passo 4 para A10 não pôde ser conferida daqui.
- CÓDIGO DO KIT CONFERIDO: 8c380dc01f51a9a0f1f9c4fa006b7749ef4bb11e9f68c70743bb14415d66a8ee (igual ao de ITENS-secao.md)

VEREDITO: aprovado

# PAP-01: identificação cega, rodada 2 (12/12/2026, noite)

Quem monta: Claude (sessão de 12/12/2026, ~18h–), com as obras enviadas pelo Leo. As obras **não** estão no repositório
(Lei 9.610, art. 46, III): aqui fica só o que foi procurado, quem identificou, o resultado e o SHA-256 do arquivo.
Antes de qualquer leitura desta rodada foram registrados os desvios D2–D4 do pré-registro (commit 7152b29).

Como na rodada 1: um agente novo por obra, sem contexto, que recebeu **só** o nome (regra 0) e a obra, copiada para uma
pasta à parte, com a ordem de não abrir nenhum outro arquivo nem a web; sem o Lean, o docstring, a anotação ou a prova.
Regras: vale enunciado próprio da obra; principal antes de corolário; se só se parece, NENHUM.

| Arquivo | SHA-256 |
|---|---|
| A9_Weyl_1916.pdf (escaneado, 40 pp., 313–352) | 474d27a0ab3044f4fa1821d9f73678a12cba005949108d309d6e7d9501cc31fe |
| A11_Shoenfield_1959_p644.png | a4478ab290d9b8b51f4891e9f7f1a645728028217f2bf37eaa08febfe313ea9f |
| A11_Shoenfield_1959_p645.png | 26d6a8c635f4104c82368721520a556d72a816b1f6989f2f279a1cb59718c968 |
| A11_Shoenfield_1959_p646.png | dc4d03f64ce0eecd36b98b5e7a00be0442fa7b9ee5a4f2ed0d422ecc37549a03 |
| A11_Shoenfield_1959_p647.png | 51edc9b920d58af3fdc788e2b6f4f712a1c5dda647a6da0715d9c76c82f2f0e1 |
| A11_Shoenfield_1959_p648.png | b7e1d8858af0eaee7b34a40c81d0a1d406a9f2f5ab512432b27532034c058942 |
| A11_Shoenfield_1959_p649.png | 3203dac55c45475ede6ceaf61e43bea62e99e555874580196ed5bd64d46c3cae |
| A11_Shoenfield_1959_p650.png | ede4defec11d87762b3a02e237f68381fa40effbd31ed8f4bc56bafbdefa30d9 |
| A11_Shoenfield_1959_p651.png | 25bef06fe685b0357cfe46af05e447974ef1eb08760ba954f75c3e829a517110 |
| A11_Shoenfield_1959_p652.png | f44f9f0bbd890cee3f2111be31d8c25a40459c058b531f35baf20d3195bcbef2 |
| A11_Shoenfield_1959_p653.png | 8bd8616dda7046497f837766eb8d13ae58b08d073b3cb95daf2dba00e5bd7c6c |
| A13_Erdos-Kac_1940_p738.png | 9d498432f1988636be5b80266cd27aff2e4283dff47700160bb4e3174dfd0bae |
| A13_Erdos-Kac_1940_p739.png | 78de11ef90b96978282d9faa3f50530d7ab066f5768256a30939826b6181c1b6 |
| A13_Erdos-Kac_1940_p740.png | 8cf8f8b492e1f692dac68fc6d3368aa26f0a31153393a7f2083ad6f7ee4de61b |
| A13_Erdos-Kac_1940_p741.png | 0da13c55194cd36bd7da556f69e19536c4f0bdd120642b9beef5cddc46b220b2 |
| A5_Whitney_1932_nonseparable.pdf (obra N citada pela p. 150 do A5; não é candidata) | dc5b3da59a06b4b6f21bd424add1d28576b059143a470f2593257a0073d14fa5 |

### a9-weyl
"Pillai's", Weyl 1916 (segunda candidata; Borel 1909 já pulada na rodada 1). **NENHUM.** Nenhuma das 40 páginas trata de
números normais, dígitos em base g ou frequências de blocos. Afastados: Satz 21 (pp. 348–349, equidistribuição de λ_n x
para quase todo x; a nota da p. 349 atribui o caso aⁿ a Hardy e Littlewood), §7 (pp. 346–347), Sätze 1–20 e 22
(equidistribuição de polinômios, Kronecker, casos de exceção). Obra pulada (`sem_enunciado`). **Próxima candidata:**
Pillai 1940 (`10.1007/bf03173913`, Proc. Indian Acad. Sci. A), não obtida nesta sessão: item pendente.

### a11-shoenfield
"Iterated Shoenfield Limit for sets", Shoenfield 1959, **artigo inteiro** (pp. 644–653). **NENHUM.** O Theorem 2 (p. 647)
é o lema do limite em um passo (grau ≤ d' sse limite de sequência uniformemente de grau ≤ d, com α de grau ≥ d), para
funções; não há forma iterada (d^(n), n limites) nem versão para conjuntos. Afastados: Corollary 2 (p. 646, hierarquia
aritmética), Theorem 4 e Corollary (pp. 650–651, completamentos), Theorems 1 e 3, Lemmas 1–2, §4. A identificação da
rodada 1 (só a p. 647) não bastava para pular; agora, com a obra inteira, pula (`sem_enunciado`). **Próxima candidata:**
Gold 1965 (`10.2307/2270580`, J. Symbolic Logic, "Limiting recursion"), não obtida: item pendente. Se Gold também der
NENHUM, não há outra candidata nem recurso do passo 4 listado: falha (c).

### a13
"Classical Erdős–Kac central limit", Erdős e Kac 1940 (primeira candidata), pp. 738–741 (a p. 742 não foi enviada).
**Identificado:** o THEOREM sem número da p. 739 ("main theorem"), com as hipóteses e notações do §1 (p. 738): f aditiva,
f(p^α) = f(p), |f(p)| ≦ 1, A_n, B_n, D(ω). O caso particular para ν(m) (número de divisores primos), na introdução da
p. 738, é apresentado pelos autores como consequência do teorema principal; pela regra (principal antes de corolário),
vale o principal. Afastados: Lemmas 1–5 (pp. 739–741, etapas da prova, um deles atribuído a Brun) e a menção ao teorema
central do limite do cálculo de probabilidades (de outros autores). Limite: a p. 742 (fim da prova) não foi vista; a
auditoria cega do kit refaz a identificação.

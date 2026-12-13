# PAP-01: montagem, rodada 4 (12–13/12/2026, noite)

As obras foram enviadas pelo autor e **não** estão no repositório (Lei 9.610, art. 46, III). Aqui ficam só o que foi procurado, quem identificou, o resultado e o SHA-256 de cada arquivo.

A identificação cega seguiu o método das rodadas 1 a 3. Para cada obra, um agente novo, sem contexto, recebeu **só** o nome (regra 0) e a obra, copiada para uma pasta à parte, com a ordem de não abrir nenhum outro arquivo nem a web. Não recebeu o Lean, o docstring, a anotação nem a prova. As regras de identificação foram as mesmas: vale enunciado próprio da obra; o principal vem antes do corolário ou do lema; se o enunciado só se parece com o nome, ou é só parte ou caso particular, a resposta é NENHUM.

| Arquivo | SHA-256 |
|---|---|
| A14_Golub_e_Welsch_1969.pdf (10 pp., 221–230, com camada de texto) | 0d50d9579fa116bf74fde0f63da43aa83595d681b4eae78d6d5fac1f2271682d |
| A15_A.Cohn_1922.pdf (39 pp.) | f122f0ff1ea9bd592245267dc30530957a855e4ccbe85990dd793f87a275da9b |

### a14-golub-welsch

**Item:** PaperLib.Analysis.OrthogonalPolynomials.MultipleOrthogonal.SimultaneousQuadrature::simultaneousQuad_exact_borges_odd_snd (posição 14; entrou no lugar do A5).

**Obra:** Golub e Welsch 1969 (`10.1090/s0025-5718-69-99647-1`). É a única obra candidata, e o gerador não lista recurso do passo 4.

**Nome pela regra 0:** o título no catálogo é 'Odd-node Borges theorem for `μ 1` (`2m + 1` nodes, multi-index `(m + 1, m)`)'. A regra 0 manda tirar "theorem" e a numeração. O gerador apagou também os números dentro do código (`μ 1`, `2m + 1`, `(m + 1, m)`) e deixou 'Odd-node Borges for `μ ` (` + ` nodes, multi-index `(m + , m)`)'. Esses números não são numeração de teorema: são parte do enunciado. Por isso o agente recebeu o nome com eles e foi avisado da forma sem eles. Ele respondeu que as duas formas levam à mesma resposta.

**Passos:**
- **Passo i:** a nota da anotação não localiza enunciado.
- **Passo ii:** nenhum enunciado da obra traz o nome.
- **Passo iii (identificação cega): NENHUM.** A obra só trata da quadratura de Gauss com um peso. Tem dois enunciados:
  - o Theorem sem número da p. 222, com o erro e os pesos da regra de Gauss, cuja prova os autores atribuem a Davis e Rabinowitz;
  - o "Theorem (Mysovskih)" da p. 227, de outro autor.
- Os resultados próprios do artigo (nós como autovalores da matriz de Jacobi, pesos pelo primeiro componente dos autovetores, recorrência a partir dos momentos) aparecem como dedução corrida, sem forma de enunciado. Não há nada de polinômios ortogonais múltiplos, de multi-índice nem da regra de Borges com 2m+1 nós.

**Resultado:** a obra foi pulada (`sem_enunciado`). Como não há outra candidata, é **falha (c)**: descarte registrado no montagem.yaml, antes de qualquer leitura. A auditoria cega do kit que entrar no lugar julga esta substituição e a do A5.

**#print axioms:** a execução 49046888385 deu só os três axiomas padrão (`analises/PAP-01/axiomas/execucao-49046888385.md`).

**Pendência do gerador:** a regra 0 apaga números dentro de código (crases). Neste item isso não pesou, porque ele sai, mas o nome que apareceria no kit ficaria sem sentido. Fica para corrigir com teste antes de um item assim precisar de kit; a correção não muda o nome de nenhum dos itens ativos, cujos títulos não têm crases.

### a15-cohn

**Item:** PaperLib.Analysis.Polynomial.GraceSzego::exists_isRoot_eq_neg_mul_of_binomial_szegoComposition (posição 15; entrou no lugar do A11).

**Obra:** A. Cohn 1922 (`10.1007/bf01215894`, Math. Z.). É a única obra candidata, e o gerador não lista recurso do passo 4.

**Nome pela regra 0:** "Szegő's Composition (Binomial-Sum Form)".

**Passos:**
- **Passo i:** a nota da anotação não localiza enunciado.
- **Passo ii:** nenhum enunciado traz o nome. Szegő só aparece como autor de outra prova (nota 6, p. 111).
- **Passo iii (identificação cega): NENHUM.**
  - O mais próximo é o **Satz IV, p. 141** (§9, "Satz von Grace"). Se A(x) = Σ C(n,ν) a_ν x^ν tem as raízes no interior do círculo unitário, e B(x) = Σ C(n,ν) b_ν x^ν no círculo unitário fechado, então C(x) = Σ C(n,ν) a_ν b_ν x^ν tem as raízes no interior.
  - Ele tem a forma de soma binomial, mas é só o caso do círculo unitário. Não traz a conclusão de que cada raiz de C é da forma −γβ, com γ na região circular e β raiz de B. O próprio Cohn o atribui, no essencial, a Grace.
  - Também não servem os Satz V (semiplano), V' (Egerváry), VI e VII (formas com fatoriais e de Malo–Schur).
  - O agente registrou o caso limítrofe: se o nome incluísse a versão do disco unitário, a resposta seria o Satz IV. Pela regra ("só parte ou caso particular" dá NENHUM), vale NENHUM.

**Resultado:** a obra foi pulada (`sem_enunciado`). Como não há outra candidata, é **falha (c)**: descarte registrado no montagem.yaml, antes de qualquer leitura. A auditoria cega do kit que entrar no lugar julga esta substituição e a do A11. Ela também pode refazer a identificação no Satz IV: se achar enunciado, as identificações divergem e a obra continua sem servir (passo 2, iii).

**#print axioms:** a execução 49046888385 deu só os três axiomas padrão.

### auditorias-kits-rodada4

As auditorias cegas de A3, A6, A9 e A13 estão em `analises/PAP-01/kits-auditoria/auditoria-kits-2026-12-13.md`, as quatro aprovadas. A do A13 julga também a substituição do A10. A seção antiga do A3 (código 5dca86b5…) foi movida para `auditoria-kits-historico.md`, nesta pasta.

**Ressalvas que mudariam o kit:** nenhuma foi aplicada. Aplicar qualquer uma muda o código do kit e pede auditoria nova.
- A9: os trechos_extra 86-86 e 88-88 apontam para linhas em branco; seriam 85 e 87.
- A3 e A6: a nota de notação descreve uma transcrição que o kit não mostra.
- A13: falta citar o expoente ½ de B_n na nota.
- A9 e A13: a referência não traz o volume.

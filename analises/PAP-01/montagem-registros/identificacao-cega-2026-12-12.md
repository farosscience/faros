# PAP-01: identificação cega (regra da fonte, passo 2, iii), 12/12/2026

Quem monta os kits: Claude (sessão de 12/12/2026), com as obras enviadas pelo Leo (PDFs e dois prints de página). As obras
**não** estão no repositório (Lei 9.610, art. 46, III): aqui fica só o que foi procurado, quem identificou e o resultado.

## Por que o passo iii em todos os itens

- Passo i: nenhuma nota de anotação `exactMatch` dos itens localiza número ou página na obra (notas lidas em
  `fields/<campo>/data/results.jsonl.gz`, catálogo 34060a3).
- Passo ii: nenhum enunciado numerado das obras traz o nome do teorema (regra 0) literalmente. Busca no texto extraído
  (pdftotext) por Brodmann, Meyniel, Whitney, Ritt, Raudenbush, Khinchin/Khintchine, Lévy, Kleinecke, Shirokov, Pillai,
  Shoenfield e Gruenberg: só cabeçalhos de página e citações (Good 1941 cita Lévy e Khintchine nas notas). Hurwitz 1891 não
  tem camada de texto; é anterior a todos os nomes em questão.

## Como foi a identificação

Um agente novo por obra, sem contexto, que recebeu **só** o nome (regra 0) e o arquivo da obra, copiado para uma pasta à
parte, com a ordem de não abrir nenhum outro arquivo nem a web; sem o Lean, o docstring, a anotação ou a prova. Regras dadas:
vale enunciado próprio da obra (citação de outro autor não conta); principal antes de corolário; se só se parece, NENHUM.
Os doze agentes rodaram em paralelo; as obras das candidatas seguintes (A7 Good, A8 Kleinecke) foram identificadas ao mesmo
tempo, mas só contam porque a candidata anterior deu NENHUM.

SHA-256 dos arquivos dados aos agentes (para a auditoria conferir que é a mesma obra):

| Arquivo | SHA-256 |
|---|---|
| Brodmann_1979.pdf | c0c0b2704ca95404ca902036fd4ac0a3954863ba37d1e447acc936339918d7e8 |
| Meyniel_1973.pdf | 3fa485bdcfd9b7f26014e5d866a21be6409b6c8d98ed6ce72dd9653ff157dd06 |
| Whitney_1952.pdf | 28f73d5fe038277b6bd8b080e16f71b1683b892a0f0f89d6ab0577c40d99a0ae |
| Whitney_1932_p150.png (só a p. 150) | 2e62707bbcc203219144319b7f74e73432cb858e667e5992056d0c3290a9f0c2 |
| Ritt_Raudenbush_1939.pdf | f0d6aee027397e8690350268023d09080b40ed31e97c389fef4a0daae534a719 |
| Hurwitz_1891.pdf (escaneado) | 95a1cd766c78de240e25fc822c5173142308069ee67a59747d5493cb6f1e6e24 |
| Good_1941.pdf | 258d70478ed741b65f144931db6970fbdf312de2dc6945d9e2e7113cd19fb143 |
| Singer_Wermer_1955.pdf | fd84fd6f7e4eb6b7cf6f3ee95b1c842185dfa62fe3493287df42c74d5bdb5b98 |
| Kleinecke_1957.pdf | 0dc6b77256693f9b05b4dcbeab04623081f15839092618f71714687107210328 |
| Borel_1909.pdf | 6369ba5442d28ba2c8e94030c045a5d546c32f6bcbf1a708a33e00cccfb88736 |
| Gruenberg_1957.pdf | 240bc1c0a23e37acc632af7be8fe0cbb0901ecd24f2e2b9e0ea259c08d9a018b |
| Shoenfield_1959_p647.png (só a p. 647) | fbcfa35d3459f2f1ab9a898ce45934a55821309c0b3eb71a170ba1375e8d708b |

## Resultados (resumo das respostas; o texto transcrito no kit é o da obra, conferido na imagem da página)

### A1
"Brodmann's for associated graded pieces", Brodmann 1979. **Identificado:** afirmação sem número no fim do comentário a (7),
p. 17 ("…we also see that B has an asymptotic value B*"), com M_n = I^nM/I^{n+1}M e B(n) = Ass_R(M_n) (p. 16) e as hipóteses
do Abstract. Considerados e afastados: (1) (é sobre M/I^nM), (7) (hipótese extra, afirma A = B), Lemma (4), Example (8).

### A3
"Meyniel's", Meyniel 1973. **Identificado:** THÉORÈME (único do artigo), p. 138, com a condição (1) e as definições das
pp. 137–138. Afastados: lema 4.1 (passo da prova), corolários 1–4 (casos particulares atribuídos a outros).

### A4
"Whitney's density (sequential rectangular form, )", Whitney 1952. **Identificado:** Theorem 1, pp. 88–89, com as definições
do §1. Observação do identificador: a forma retangular aparece na prova (completar com zeros), não no enunciado; a forma
sequencial decorre do ε arbitrário. Afastados: frase de intenção do §1, Theorem 2 (redução), lema de Fekete (citado).

### A5
"Whitney's Line-Graph Isomorphism", Whitney 1932, **só a p. 150** (print). **Identificado:** Theorem 1, p. 150, com a
convenção do §1 (sem 1- e 2-circuitos). Ressalvas do identificador: "congruent" não é definido na página (remete a N, 7, e a
nota ‡ diz que o autor antes usava "homeomorphic"); o resto da obra não foi visto.

### A6
"Ritt–Raudenbush Basis", Ritt e Raudenbush 1939. **Identificado:** Theorem do §10, p. 449, com as definições dos §§4, 5 e 7.
Afastados: Theorem do §8 (decomposição em primos), Lemma III (passo da prova), §13.

### a7-hurwitz
"Khinchin–Lévy (logarithmic form)", Hurwitz 1891 (escaneado, lido como imagem). **NENHUM.** Satz I e II (constante √5),
observações e Sätze 1)–3) da p. 283–284 (tipo Markov): nada sobre (1/n) log q_n em quase todo ponto.

### a7-good
Mesmo nome, Good 1941. **NENHUM.** Theorems 1–12 de dimensão de Hausdorff; §§23–24: média geométrica de q_n só para
quocientes 1 e 2, parte sob hipótese não provada; Lévy e Khintchine só citados.

### A7
As duas candidatas dão NENHUM; o gerador não lista livro anterior a 1980 do módulo (recurso do passo 4). **Falha (c)**,
descarte registrado em `montagem.yaml` antes de qualquer leitura (entries/PAP-01.yaml sem leituras). Entra o próximo da ordem
do sorteio; a auditoria cega do kit que entrar julga esta substituição e **refaz a identificação com as obras originais**
(o Leo tem os PDFs; não vão ao repositório). Se ela achar o enunciado em alguma das duas, a identificação diverge e, pelo
passo 2 (iii), a obra continua sem servir; o descarte só cai por erro de processo (obra errada, candidata esquecida,
recurso do passo 4 mal aplicado).

### a8-singer-wermer
"Kleinecke–Shirokov for inner commutators", Singer e Wermer 1955. **NENHUM.** Corollary 1.1 (p. 261) tem a conclusão
(espectro {0}) mas pede [a, b] na álgebra uniformemente fechada gerada por a e 1; o teorema de Putnam do "Added in proof" é de
outro autor. Obra pulada (`sem_enunciado`).

### A8
Mesmo nome, Kleinecke 1957. **Identificado:** enunciado (1), p. 535. Afastado: (2) (identidade algébrica Δ^n(T^n) = n!(ΔT)^n,
sem conclusão de quasinilpotência).

### a9-borel
"Pillai's", Borel 1909. **NENHUM.** O §12 (pp. 260–261) define "normal" exigindo que x e os produtos por potências de 10
sejam simplesmente normais; não enuncia que essa condição se reduz às bases b, b², b³, …; §§11, 13 são resultados de medida.
Obra pulada (`sem_enunciado`). A obra seguinte (Weyl 1916) não foi obtida nesta sessão: item pendente.

### A10
"Finite-index solvable-quotient extension", Gruenberg 1957. **Identificado, com ressalva:** Lemma 1.5, p. 33, com a condição
(3) e a definição de "residually 𝒫" (p. 29). Ressalva do identificador: a obra não enuncia junta a versão "índice finito +
quociente solúvel"; ela sai do lema com 𝒫 = "finito e solúvel" (a obra lista solubilidade e finitude como root properties,
não a conjunção). Considerados: observação da p. 38 (caso 𝒫 = finito, derivada do lema).

**Depois:** a auditoria cega refez a identificação e deu NENHUM; as identificações divergem e, pelo passo 2 (iii), a obra
não serve. Gruenberg 1957 pulada; falha (c) e descarte do item (ver `auditoria-regra-da-fonte-2026-12-12.md`).

### A11
"Iterated Shoenfield Limit for sets", Shoenfield 1959, **só a p. 647** (print). **NENHUM pelo que se vê:** o Theorem 2
(p. 647) é o lema do limite relativizado, de um passo (α de grau ≤ d' sse limite de sequência uniformemente de grau ≤ d,
com α de grau ≥ d), para funções; a forma iterada não está enunciada na página. Como o resto da obra não foi visto, **isto
não basta para pular a obra**: item pendente até haver a obra inteira (e, se ela der NENHUM, a candidata seguinte, Gold 1965).

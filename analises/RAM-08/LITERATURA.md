# RAM-08: literatura (07/12/2026)

Pergunta (entries/RAM-08.yaml): o grafo de dependências entre declarações do Mathlib tem ordem de Strahler e razões de bifurcação diferentes das do grafo de imports entre arquivos, no mesmo commit?

Revisão feita por um agente (Claude Opus 5.5) em 07/12/2026, com tempo máximo de 60 minutos para a sessão toda. **Nenhum dado foi baixado.**

## Como ler este arquivo

Cada fonte tem uma marca de como foi lida:

- **[lida, resumo]**: aberta nesta sessão pela ferramenta de leitura de páginas, que devolve um resumo feito por outro modelo, não o texto integral. Os números abaixo vêm desses resumos. Depois, o auditor cego (agente sem contexto) abriu as mesmas fontes, também por resumo, e conferiu cada número (ver "Auditoria cega", no fim): são **dois leitores por resumo, nenhum de texto integral**. Um leitor do PDF ainda deve conferir antes de qualquer número daqui virar afirmação.
- **[trecho]**: só um trecho devolvido pelo buscador (página não aberta).
- **[segunda mão]**: citada por outra fonte ou conhecida sem ter sido aberta nesta sessão.

## Resposta curta

1. **Nenhuma fonte achada calcula ordem de Strahler ou razão de bifurcação do Mathlib em nenhum dos dois níveis** (declarações ou arquivos), nem compara os dois níveis com nulos. A pergunta não está respondida na literatura achada. (Confiança média: busca curta, quatro consultas.)
2. **Os dois grafos no mesmo commit já existem publicados** (Li et al. 2026, commit 534cf0b do Mathlib, 02/02/2026), o que resolveria a parte de exportação do critério, se o conjunto de dados for conferido.
3. A literatura mostra que **o grafo de declarações não é um objeto único**: depende de que arestas entram (explícitas ou sintetizadas pelo compilador, enunciado ou prova) e de onde se corta (só o Mathlib ou também o núcleo do Lean). Dois trabalhos de 2026 dão profundidades máximas muito diferentes (84 contra cerca de 300 camadas). Isso pesa na viabilidade (ver VIABILIDADE.md).

## Fontes

### Li, Peng, Severini e Shafto 2026, *The Network Structure of Mathlib*, arXiv:2604.24797v2 (04/05/2026) — [lida, resumo]

Lida em três partes pelo autor da revisão (caracteres 0–100 mil e 100–200 mil do texto extraído do PDF, que tem ~226 mil, mais a página do resumo); os últimos ~26 mil caracteres não foram lidos por ele. O auditor leu o HTML inteiro (~257 mil caracteres, três blocos, por resumo) e não achou Strahler, Horton nem razão de bifurcação em parte nenhuma.

- Commit 534cf0b do Mathlib (02/02/2026). O conjunto de dados (cartão no Hugging Face, só [trecho]) diz lean4 v4.28.0-rc1.
- **Grafo de declarações:** 308.129 nós, 8.436.366 arestas (def. B.2.1). O texto da seção 5 dá 317.655 nós para o conjunto completo, sem conciliar com 308.129 (achado do resumo; a conferir).
- Arestas tiradas dos termos de prova compilados pela ferramenta jixia; o lean-training-data dá os metadados das declarações [corrigido pela auditoria]. Os autores descrevem o grafo de declarações como acíclico. 74,2% das arestas (6.257.832) são **sintetizadas** (resolução de instâncias de classes de tipo, notação como `+`, literais como `0`); 2.178.534 são explícitas. Partição enunciado/prova: 8,1% só enunciado, 43,9% só prova, 48,0% os dois.
- **Grafo de módulos (imports):** 7.563 nós e 23.570 arestas; a redução transitiva deixa 19.448 (tira 17,5%). Extraído com importGraph, num estado "depois do shake" (limpeza de imports).
- Profundidade: módulos, 153 arestas no caminho dirigido mais longo, ou seja, 154 camadas topológicas (os dois números são coerentes); declarações, 84 camadas topológicas. O 161 que aparece no texto é o caminho crítico de outro grafo (o de build) [corrigido pela auditoria; a primeira leitura tratou como contradição].
- Só 9,6% das arestas de declarações ficam dentro de um módulo; a mediana do "uso do import" (fração das declarações do módulo importado que o importador cita de fato) é 1,6%.
- **Não aparece:** Strahler, Horton, razão de bifurcação, árvore BFS, e nenhum nulo usado para testar ramificação ou profundidade. O único "nulo que preserva a sequência de graus" (def. A.2.3) é o termo k_i·k_j/2m da modularidade, em grafo não dirigido [precisado pela auditoria]. Modularidade: 0,48 declarações; 0,27 namespaces.
- Dados e código anunciados: https://huggingface.co/datasets/MathNetwork/MathlibGraph, https://github.com/MathNetwork/mathlib-network, Zenodo 10.5281/zenodo.19746468. Não abertos pelo autor da revisão. O buscador devolveu um cartão com o mesmo nome noutra conta (anon-mlib-d3a4/MathlibGraph, Apache-2.0, 633.364 nós e 10.889.011 arestas no ambiente completo Lean+Std+Mathlib) [trecho].
- **Achado do auditor (cartão lido por resumo, a confirmar):** o endereço MathNetwork/MathlibGraph leva hoje a CloK-Lab/MathlibGraph; Apache-2.0, commit 534cf0b, Lean v4.28.0-rc1; declarações 308.129 nós e 8.436.366 arestas, com marcas `is_explicit`/`is_simplifier`; **módulos 7.564 nós e 20.881 arestas, contra 7.563 e 23.570 no artigo**, com marca `is_exported`. O grafo de módulos publicado não é o mesmo do artigo.

Na entrada, a fonte estava como "segundo uma auditoria da primeira rodada [...] cerca de 308 mil declarações e 7.563 módulos; a conferir". **Esses dois números conferem** com o resumo lido.

### Aksenov, Bodnia, Freedman e Mulligan 2026, *Compression is all you need: Modeling Mathematics*, arXiv:2603.20396 (20/03/2026) — [lida, resumo]

- Grafo de declarações do Mathlib no commit d167cc6dc962ab340507362ea2f4bcfcff44f01b (17/10/2025), incluindo elementos do núcleo do Lean e um nó sintético para `Sort`: 463.719 vértices; cerca de 60 pares mutuamente dependentes (componentes fortemente conexas) colapsados, sobrando 463.661.
- Profundidade chega a cerca de 300; mede também o "comprimento desenrolado" (número de primitivos depois de expandir todas as referências), que cresce cerca de 1 bit por nível.
- Sem Strahler, sem razão de bifurcação, sem comparação com o nível de arquivos.
- Relevância: (a) o grafo de declarações, como extraído ali, não é acíclico sem colapsar ciclos, mas os ~60 pares vêm todos de recursão `unsafe` [precisado pela auditoria]: obstáculo pequeno; (b) a profundidade depende muito da extração (cerca de 300 aqui, 84 em Li et al.).

### Huch e Wenzel 2024 (grafo de teorias do AFP do Isabelle); Blanchette et al. 2015 (mineração do AFP); Bancerek et al. 2018 (MML do Mizar); Decan et al. 2019 (npm, PyPI, Maven) — [segunda mão]

Citados por Li et al. como trabalhos sobre grafos de dependência de bibliotecas. Não abertos. Pelo que Li et al. dizem deles, nenhum mede Strahler; não conferido.

### Alama, Mamane e Urban (dependências em Coq e Mizar, separando as lógicas das de processamento) — [segunda mão]

Citado por arXiv:2610.36776 [trecho]. Não aberto. Relevante para a escolha de arestas, se a pergunta for retomada.

### Literatura de Horton–Strahler — [trecho] e [segunda mão]

Yamamoto (arXiv:0904.2043, 1701.03213, 1907.13346; teorema central do limite e grandes desvios para a razão de bifurcação de árvores binárias aleatórias), Kovchegov e Zaliapin (arXiv:1207.7108, 1511.01558; auto-semelhança de Horton) e Arenas et al. 2004 (Horton–Strahler em redes sociais, arXiv:cond-mat/0312040) só apareceram como trechos do buscador. Shreve (leis de Horton esperadas em redes topologicamente aleatórias) é [segunda mão] (Wikipedia). Já revisados na RAM-10 (analises/RAM-10/LITERATURA.md); não relidos aqui.

### Gelman e Stern 2006, *The difference between "significant" and "not significant" is not itself statistically significant* (The American Statistician 60:328–331) — [segunda mão]

Não aberto nesta sessão; citado de conhecimento prévio do agente. Usado em VIABILIDADE.md contra o primeiro ramo do critério ("um cai fora do intervalo do seu nulo e o outro dentro"). A conferir por um segundo leitor.

## Resultados internos do Faros que pesam (lidos no repositório)

- RAM-06, A4 (V1, 2 de 3 votos): no grafo de imports (commit 02a839bc, 8.742 arquivos, 23.949 arestas, raiz NumberTheory.LSeries.ZetaZeros), Ω = 7 e R_b = 3,555 ficam dentro dos intervalos de 97,5% dos nulos que preservam graus e uma ordem topológica fixa.
- RAM-06, sensibilidade, e RAM-11: a fração de nulos com Ω abaixo do real é 0% na leitura A da ordem topológica, 95% na leitura B, e fica entre esses extremos sem ordem fixa (RAM-11). A posição do grafo real no seu nulo depende de como o nulo é construído.
- O commit 534cf0b de Li et al. **não é** o commit 02a839bc da RAM-06, e o grafo de módulos deles (7.563 nós) é menor que o da RAM-06 (8.742). O resultado da RAM-06 não se transfere ao commit de Li et al. sem recalcular.

### Para retomar (só vistos no buscador pelo auditor) — [trecho]

Goñi et al., *Exploring the randomness of Directed Acyclic Networks*, arXiv:1006.2307 (nulos para grafos acíclicos); *The Hourglass Effect in Hierarchical Dependency Networks*, arXiv:1605.05025. Não abertos.

## O que ficou sem leitor de texto integral

Todos os números de Li et al. e de Aksenov et al. (dois leitores, ambos por resumo); o conteúdo, a cópia canônica e a licença do conjunto MathlibGraph (inclusive a divergência do grafo de módulos); os trabalhos marcados [segunda mão].

## Auditoria cega (07/12/2026)

Agente sem contexto (Claude), que não sabia quem fez nem como, abriu as fontes por conta própria e refez as contas da VIABILIDADE.md. **Aprovado com ressalvas, nada bloqueante.** Conferiu: commit, tamanhos, partições de arestas, 9,6% e 1,6%, modularidade, Aksenov et al. inteiro. Corrigiu: profundidades (153/154/161), ferramentas (jixia), o nulo da modularidade, recursão `unsafe`, o grafo de módulos do conjunto de dados. Numa busca própria (5 consultas) também não achou Strahler ou Horton em grafos de dependência de bibliotecas formais ou de software, nem comparação entre os dois níveis. Correções aplicadas acima, com a marca "[... pela auditoria]".

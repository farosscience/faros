# Resultado: RAM-06, tentativa T2

**Resposta pelo critério pré-registrado: não.** O grafo de imports do Mathlib não se distingue de grafos aleatórios que preservam os graus, nem na ordem de Strahler nem na razão de bifurcação. Afirmação em V0: a auditoria cega abaixo confirmou com ressalvas, mas foi operada pelo autor e por isso não conta para o quórum.

- Método: [PREREGISTRO.md](PREREGISTRO.md), publicado antes do cálculo (commit `af7517d`).
- Código: [medir.py](medir.py). Para reproduzir: `python medir.py CAMINHO_DO_MATHLIB4`, com o Mathlib no commit `02a839bc624a28155c9f37ede1e7945c955633f4`.
- Grafo usado: [grafo.tsv](grafo.tsv), SHA-256 `2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713`.
- Números completos, incluindo os 100 nulos: [resultados.json](resultados.json).

## Números

Grafo: 8.742 arquivos e 23.949 arestas de import. Raiz `Mathlib.NumberTheory.LSeries.ZetaZeros`, cujo fecho tem 3.420 arquivos.

| Estatística | Mathlib | Intervalo de 97,5% dos 100 nulos | Nulos abaixo do real | Fora do intervalo? |
| --- | --- | --- | --- | --- |
| Ordem de Strahler Ω | 7 | 7 a 8 | 0% (63% iguais) | não |
| Razão de bifurcação R_b | 3,555 | 3,100 a 3,840 | 41% | não |

Segmentos por ordem no Mathlib (N_1 … N_7): 1.647, 372, 103, 26, 6, 2, 1. Regra de sensibilidade (árvore DFS): Ω = 7, R_b = 3,45.

## Ressalvas (da auditoria)

- **Ω está no limite inferior.** O valor real, 7, é o mínimo da distribuição nula: nenhum nulo ficou abaixo, e 37% ficaram acima. "Dentro do intervalo" aqui não quer dizer "típico". Como Ω é discreto e o intervalo é [7, 8], o teste de Ω tem pouco poder: só Ω ≤ 6 ou Ω ≥ 9 rejeitaria.
- **Os fechos têm tamanhos diferentes.** A partir da mesma raiz, os nulos alcançam em mediana 5.687 arquivos, cerca de 66% a mais que os 3.420 do Mathlib. As trocas preservam os graus, mas não o que a raiz alcança. Isso é um padrão real (o Mathlib é mais "local" que o acaso) e uma candidata a métrica para RAM-07.
- **Mistura do nulo.** Com 10 × arestas tentativas e cerca de 19% de aceitação, ~12,5% das arestas originais continuam no lugar, o que puxa os nulos levemente em direção ao real.
- Vale para uma raiz e uma regra de árvore.

## Desvios do pré-registro

1. **Bug de leitura corrigido.** A primeira execução encerrava a leitura do cabeçalho em linhas como `module -- shake: keep-all`, quando o pré-registro manda ignorar comentários. Com isso, 140 arquivos perdiam todos os imports, 733 arestas no total. O auditor encontrou o bug; a versão corrigida está publicada, e a resposta ("não") é a mesma nas duas execuções. Números da execução com o bug: 23.216 arestas, fecho de 3.314, R_b = 3,555, intervalo de R_b de 3,084 a 3,852.
2. O pré-registro não fixava o gerador aleatório. O código usa o `random` do Python com as sementes pré-registradas; o auditor usou o numpy e obteve a mesma resposta, com diferenças compatíveis com o acaso.

## Auditoria

Ver [AUDITORIA.md](AUDITORIA.md). Veredito: com ressalvas. O auditor recomputou tudo com código próprio, a partir só do pré-registro, antes de ver este código.

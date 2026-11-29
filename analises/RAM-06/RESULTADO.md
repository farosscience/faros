# Resultado: RAM-06, tentativa T2

**Resposta pelo critério pré-registrado: não.** Pelo critério pré-registrado, não foi detectada diferença em Ω ou em R_b entre a árvore BFS do Mathlib, para a raiz escolhida, e os grafos nulos que preservam os graus e uma ordem topológica fixa. Isso não demonstra equivalência entre os grafos nem ausência de organização no Mathlib: vale para estas duas medidas, esta raiz e esta regra de árvore. Afirmação em **V1** (reproduzida por uma auditoria externa); ver a seção Auditorias.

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

- **Ω = 7 é o valor mais comum nos nulos.** Nenhum nulo ficou abaixo de 7, mas 63% empataram com o real (71% na AU4): 7 é a moda e a mediana da distribuição nula, então a posição na borda não indica atipicidade. Como Ω é discreto e o intervalo é [7, 8], só Ω ≤ 6 ou Ω ≥ 9 rejeitaria. Isso descreve a região de rejeição; o poder do teste não foi estimado.
- **Os fechos têm tamanhos diferentes.** A partir da mesma raiz, os nulos alcançam em mediana 5.687 arquivos, cerca de 66% a mais que os 3.420 do Mathlib. As trocas preservam os graus, mas não o que a raiz alcança. É uma observação exploratória, feita depois de ver os dados e fora do critério pré-registrado; virou candidata a métrica em RAM-07.
- **Mistura do nulo.** Com 10 × arestas tentativas e cerca de 19% de aceitação, ~12,5% das arestas originais continuam no lugar. Isso pode aproximar os nulos do grafo real, mas o tamanho desse efeito não foi medido (falta uma análise de convergência).
- **O nulo tem uma restrição a mais.** Além dos graus, ele preserva uma ordem topológica fixa; a interpretação vale para esse nulo, não para qualquer grafo aleatório.
- **100 nulos** limitam a precisão dos percentis extremos.
- Vale para uma raiz e uma regra de árvore.

## Desvios do pré-registro

1. **Bug de leitura corrigido.** A primeira execução encerrava a leitura do cabeçalho em linhas como `module -- shake: keep-all`, quando o pré-registro manda ignorar comentários. Com isso, 140 arquivos perdiam todos os imports, 733 arestas no total. O auditor encontrou o bug; a versão corrigida está publicada, e a resposta ("não") é a mesma nas duas execuções. Números da execução com o bug: 23.216 arestas, fecho de 3.314, R_b = 3,555, intervalo de R_b de 3,084 a 3,852.
2. O pré-registro não fixava a forma do sorteio. O código usa o `random` do Python com as sementes pré-registradas e sorteia as duas arestas com duas chamadas a `randrange`. A AU2 usou numpy; a AU3 e a AU4 usaram `random`, com outras formas de sorteio. Todas chegaram à mesma resposta, com nulos diferentes.

## Origem das diferenças nos nulos: identificada

Trocando apenas `rng.randrange` (duas chamadas) por `rng.sample(range(m), 2)` em `medir.py`, os 100 nulos ficam **idênticos, um a um**, aos da AU4 (Ω, R_b, fecho e número de trocas aceitas). A diferença entre os nulos do autor e os da AU4 vem só da função de sorteio, não de erro de nenhum dos lados. Com essa troca, o intervalo de R_b é [3,100; 3,862] e a resposta continua "não".

## Auditorias

| id | Operada por | Modelo | Veredito | Conta para o quórum? |
| --- | --- | --- | --- | --- |
| AU2 | o autor | Claude Opus 5.5 | com ressalvas | não (operada pelo autor) |
| AU3 | Clara Garcia, amiga do autor | GPT-6.2 (OpenAI) | com ressalvas | sim |
| AU4 | Guilherme Cavalini, amigo do autor | GPT-6 (OpenAI) | com ressalvas | sim |

Detalhes em [AUDITORIA.md](AUDITORIA.md) (AU2), [AUDITORIA-AU3.md](AUDITORIA-AU3.md) e na pasta [AU4/](AU4/) (memorando, código, os 100 nulos e as respostas). As três recomputaram tudo com código próprio, a partir só do pré-registro, antes de ver este resultado. O código da AU4 foi executado de novo pelo autor e reproduziu exatamente os números relatados.

Para a afirmação chegar a V2 falta uma terceira auditoria externa concordando, de preferência de outra família de modelos (as duas externas usaram OpenAI).

## Lições para os próximos pré-registros

A AU3 e a AU4 apontaram que o pré-registro não fixava a ordem inicial das arestas, a forma do sorteio, a indexação das sementes nem o método de percentil. Isso deixou os nulos reproduzíveis só em distribuição, não número a número, e a forma do sorteio acabou sendo a causa de toda a diferença. Os próximos pré-registros devem fixar esses detalhes, inclusive a chamada exata ao gerador (por exemplo, `rng.sample(range(m), 2)`).

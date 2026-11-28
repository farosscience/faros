# Pré-registro: RAM-06, tentativa T2

Registrado em 28/11/2026, **antes de qualquer cálculo de ramificação**. O commit deste arquivo no git é a prova da data. Qualquer mudança de método depois disto será registrada como desvio, com motivo, na seção "Desvios" do resultado.

## Pergunta (da entrada RAM-06)

A ordem de Strahler e as razões de bifurcação de Horton da árvore de imports do Mathlib diferem das de grafos aleatórios que preservam quantas vezes cada arquivo importa e é importado?

## Dados

- Mathlib, repositório `leanprover-community/mathlib4`, commit `02a839bc624a28155c9f37ede1e7945c955633f4` (28/11/2026), licença Apache-2.0. Não é o commit `e62b985f` da tentativa T1, cujo hash completo não foi registrado.
- Só a pasta `Mathlib/`: um nó por arquivo `.lean` (nome do módulo = caminho com `/` trocado por `.`, sem `.lean`).

## Construção do grafo G

- Aresta `A → B` se o cabeçalho de `A` importa `B`, e `B` é um módulo de `Mathlib/`. Imports de fora (Init, Std, Batteries, Aesop, Qq etc.) são ignorados.
- Linhas de import reconhecidas no cabeçalho (antes da primeira linha que não seja import, comentário, linha em branco, `module` ou `prelude`): `import M`, `public import M`, `meta import M`, `public meta import M`, `import all M`, e combinações dessas palavras antes do nome do módulo.
- Arestas duplicadas contam uma vez. Laços (A importa A) não existem em Lean; se aparecerem, são descartados e registrados.

## Árvore a partir da raiz

- Raiz principal: `Mathlib.NumberTheory.LSeries.ZetaZeros` (a mesma da tentativa T1).
- O fecho de dependências da raiz é um grafo acíclico, não uma árvore. **Regra principal:** árvore de busca em largura (BFS) a partir da raiz, seguindo as arestas `A → B`. Cada nó fica pendurado no pai que o alcança com a menor profundidade; em empate, o pai de nome lexicograficamente menor. Para garantir o desempate, os filhos são expandidos em ordem lexicográfica e cada nível da BFS é processado inteiro antes do seguinte.
- **Regra de sensibilidade** (relatada, não decide a resposta): árvore de busca em profundidade (DFS) com filhos em ordem lexicográfica; cada nó fica no primeiro pai que o visita.

## Estatísticas

- **Ordem de Strahler**: folha = 1. Para um nó com filhos, seja m a maior ordem entre os filhos: se dois ou mais filhos têm ordem m, o nó tem ordem m + 1; senão, tem ordem m. Ω = ordem da raiz.
- **Número de segmentos de ordem k (N_k)**: número de nós de ordem k cujo pai tem ordem maior que k, mais a raiz (que tem ordem Ω).
- **Razão de bifurcação R_b**: R_b = exp(−b), onde b é a inclinação da regressão por mínimos quadrados de ln N_k sobre k, para k = 1, …, Ω. Se Ω < 3, R_b é relatado mas marcado como pouco informativo.
- Também se relata o tamanho do fecho (número de nós da árvore).

## Modelo nulo

- 100 grafos aleatórios obtidos de G por trocas de pares de arestas: escolhem-se `A → B` e `C → D` ao acaso e trocam-se para `A → D` e `C → B`.
- A troca só é aceita se não criar laço nem aresta repetida **e** respeitar uma ordem topológica fixa de G (calculada uma vez, pelo algoritmo de Kahn com desempate lexicográfico): cada aresta `X → Y` deve ter Y antes de X nessa ordem. Isso preserva exatamente quantas vezes cada arquivo importa e é importado e garante que o grafo continue sem ciclos.
- 10 × (número de arestas) tentativas de troca por grafo nulo.
- Semente do gerador aleatório: `20261128`; o nulo i usa a semente `20261128 + i`.
- Em cada nulo: mesma raiz, mesma regra BFS, mesmas estatísticas.

## Regra de decisão (fixada agora)

- Para Ω e para R_b, calcula-se o intervalo de 97,5% da distribuição dos 100 nulos (percentis 1,25 e 98,75), correção de Bonferroni para as duas estatísticas.
- **"Sim, difere"** se o valor do Mathlib cair fora do intervalo em pelo menos uma das duas estatísticas.
- **"Não"** se cair dentro nas duas.
- Também se relata a posição do valor real na distribuição nula (fração dos nulos abaixo dele).

## O que vale como resultado

O resultado desta tentativa é uma afirmação **V0** até passar pelo protocolo Faros. A recomputação por um auditor cego, a partir só deste pré-registro e dos dados, é o próximo passo.

## Limite de tempo

Computação até 30 minutos. Se estourar, reduz-se o número de trocas para 5 × arestas e isso é registrado como desvio.

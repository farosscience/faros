> **Versão da etapa 1 do kit de auditoria (gerada por `gerar_etapa1.py`).** Este é o pré-registro da RAM-07 com um trecho retirado: o número de nós e de arestas do grafo, que você vai calcular. Está marcado como [RETIRADO: ...]. Nada foi acrescentado ao método; o texto integral é entregue na etapa 2. Os arquivos citados com caminho (`../RAM-06/...`, `../RAM-11/nulo_livre.py`, `AUDITORIA-desenho-v0.1.md`) não fazem parte do kit: as instruções que vêm com este arquivo dizem o que fazer no lugar deles.

# Pré-registro: RAM-07, tentativa T1

Versão 0.2, 30/11/2026, escrita **antes de calcular qualquer métrica desta
lista, no Mathlib real ou nos nulos**. Mudanças depois deste commit entram como
desvios registrados.

Já conhecido antes deste registro (de RAM-06 e RAM-11): Ω, R_b e o tamanho do
fecho a partir de uma raiz, no real e nos nulos. Nenhuma métrica abaixo foi
calculada.

A versão 0.1 passou por uma revisão de desenho cega (agente sem contexto,
operado pelo autor; `AUDITORIA-desenho-v0.1.md`); as correções foram aceitas.

**M3 não é totalmente cega:** o fecho a partir de uma raiz, parente próximo de
M3, já era conhecido no real e nos nulos (RAM-06, RAM-11). M3 é relatada como
confirmatória informada.

## Pergunta (da entrada RAM-07)

Alguma métrica de ramificação do grafo de imports do Mathlib cai fora da
distribuição de grafos acíclicos nulos que preservam os graus de entrada e
saída, depois da correção de Holm para o número de métricas da lista?

## Dados e nulo

- Grafo: [`../RAM-06/grafo.tsv`](../RAM-06/grafo.tsv), SHA-256
  `2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713`
  ([RETIRADO: número de nós e de arestas], acíclico). Os nós são exatamente os que aparecem
  nesse arquivo, sem acrescentar nem tirar nada; numerados pela ordem
  lexicográfica dos nomes; arestas em lista ordenada.
- Nulo: exatamente o de RAM-11 (trocas de duas arestas com verificação de ciclo
  por ordem topológica dinâmica; [`../RAM-11/nulo_livre.py`](../RAM-11/nulo_livre.py),
  função `cadeia`).
- **Esquema paralelo de Besag e Clifford**, para que real e nulos sejam
  trocáveis: uma cadeia de 5 × m tentativas parte do grafo real, com semente
  `20301127`, e chega a um grafo x*. Cada nulo parte de x* e roda 5 × m
  tentativas com semente `20301128 + i`.
- **N = 1000 nulos** (i = 0…999). Sementes novas; as de RAM-11 não são
  reusadas. O menor p bilateral possível, 2/1001 ≈ 0,002, fica abaixo do primeiro
  limiar de Holm (0,05/6 ≈ 0,0083) mesmo com alguns empates.

## Métricas (lista fechada, 6)

Todas sobre o grafo inteiro, sem escolher raiz. Aresta a → b = "a importa b".

1. **M1, profundidade:** número de arestas do caminho mais longo.
2. **M2, largura máxima:** maior número de nós com o mesmo nível, onde o nível
   de um nó é o comprimento do caminho mais longo que sai dele (nós sem imports
   têm nível 0).
3. **M3, dependência transitiva média:** média, sobre todos os nós, do número de
   nós alcançáveis a partir dele (sem contar ele mesmo).
4. **M4, fração de imports redundantes:** fração das arestas a → b tais que b
   também é alcançável a partir de a por outro caminho de comprimento ≥ 2 (arestas
   fora da redução transitiva).
5. **M5, laços para a frente:** número de triplas (a, b, c) com a → b, b → c e
   a → c, contadas como triplas ordenadas distintas.
6. **M6, assortatividade:** correlação de Pearson, sobre as arestas a → b, entre
   o grau de saída de a e o grau de entrada de b (graus brutos). Se a variância
   for zero num grafo, M6 recebe p = 1.

M3 e M4 são calculadas com conjuntos de alcance em bitsets (inteiros de
Python), processando os nós em ordem topológica reversa.

## Teste

- Para cada métrica: p bilateral = min(1, 2 · min(n_≤, n_≥) / (N + 1)), em que
  n_≤ = 1 + número de nulos com valor ≤ real e n_≥ = 1 + número de nulos com
  valor ≥ real. Empates contam contra o real (já incluídos em n_≤ e n_≥).
- Correção de Holm sobre as 6 métricas, com α = 0,05.
- **Resolução:** "sim" se ao menos uma métrica passar após Holm, com a direção
  (real acima ou abaixo dos nulos) relatada; "não para esta lista" se nenhuma
  passar. Se a mistura for duvidosa (abaixo), um "sim" continua válido (o teste
  fica conservador), mas um "não" não pode ser declarado: o resultado vira
  "inconclusivo".
- **Diagnóstico de mistura (fixado antes):** a aceitação média deve ser de pelo
  menos 50%; e 50 nulos extras (sementes `20311128 + i`, i = 0…49) rodam 10 × m
  a partir de x*. Se, para alguma métrica, a mediana desses 50 diferir da
  mediana dos 1000 nulos em mais de 0,5 desvio-padrão dos 1000, a mistura é
  declarada duvidosa.
- Também relatado: valor real, mediana e percentis 2,5 e 97,5 dos nulos, e
  número de trocas aceitas por cadeia.

## Execução

Nas máquinas do GitHub (workflow com matriz; cada job roda um bloco de
sementes e grava `parte_*.json`; um job final agrega). Código em
`analises/RAM-07/`. O real é medido no mesmo job agregador, pelo mesmo código.

**Tempo máximo:** 24 horas de relógio entre o disparo e a agregação. Sementes
cujo job falhar são rodadas de novo, com a mesma semente, até completar N = 1000.
Nenhuma análise é feita com resultados parciais. Se o prazo estourar, a
tentativa é registrada como não concluída, sem resultado.

## Limites conhecidos de antemão

- A mistura da cadeia em 10 × m não tem verificação externa (RAM-11, A3 em V0).
  Se ela não misturar, os nulos ficam parecidos demais com o real e qualquer
  métrica tende a "não passar".
- O nulo não foi demonstrado uniforme sobre todos os DAGs com esses graus
  (ressalva da AU5 em RAM-11).
- As métricas não são independentes (M4 e M5 se sobrepõem, M1 e M2 também).
  Holm é válido mesmo assim, mas conservador.
- "Passar" significa só que o Mathlib difere deste nulo nesta métrica, não por
  que difere.

## Desvios registrados

- **D1 (registrado em 03/12/2026, depois da execução, antes de qualquer auditoria externa):**
  "Cada nulo parte de x\*" não dizia em que ordem fica a lista de arestas de x\*. No código
  (`rodar.py`, função `xestrela`), a lista de x\* é **ordenada** (`sorted`, pares de números
  dos nós) antes de servir de partida para cada nulo. Como a cadeia sorteia posições da lista,
  essa ordem decide quais trocas são propostas: outra ordem daria outros nulos, com a mesma lei
  sobre grafos. Foi assim que os 1000 nulos e os 50 extras rodaram. Apontado por um ensaio cego
  do kit de auditoria.

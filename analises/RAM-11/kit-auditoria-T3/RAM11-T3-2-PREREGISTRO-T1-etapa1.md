> **Versão da etapa 1 do kit de auditoria (gerada por `gerar_etapa1.py`).** Este é o pré-registro da T1 com trechos retirados: os números do autor que você vai calcular às cegas (Ω e R_b do grafo real, o número de arestas m) e os números e respostas de tentativas anteriores. Ficam os motivos do método (por exemplo, por que o diagnóstico da T1 não servia), os tempos de execução e o histórico de revisão do desenho. Cada trecho retirado está marcado como [RETIRADO: ...]. Nada foi acrescentado ao método; o texto integral é entregue na etapa 2. Onde aparece Ω_real ou R_b_real, leia: o valor que você calcula no grafo real.

# Pré-registro: RAM-11, tentativa T1

Registrado em 28/11/2026, **antes de qualquer cálculo de Ω, R_b ou fecho nos grafos nulos**. O commit deste arquivo no git é a prova da data.

**O que já foi feito antes deste registro:** um teste de viabilidade com uma única cadeia (semente 999, fora das sementes abaixo), rodada com 1 × e 10 × o número de arestas em tentativas. Ele mediu só tempo (29 s com 10 × arestas), aceitação [RETIRADO: o valor], fração de arestas originais que sobram [RETIRADO: o valor], aciclicidade e preservação de graus. Nenhuma estatística de ramificação foi calculada nos nulos. Os valores do Mathlib real já são conhecidos de RAM-06 [RETIRADO: Ω_real e R_b_real].

## Pergunta (da entrada RAM-11)

A ordem de Strahler e a razão de bifurcação da árvore de imports do Mathlib ficam dentro da distribuição de grafos acíclicos aleatórios que preservam os graus de entrada e saída, quando o modelo nulo não fixa uma ordem topológica?

## Dados

O mesmo grafo de RAM-06 T2: [`../RAM-06/grafo.tsv`](../RAM-06/grafo.tsv), SHA-256 `2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713` (Mathlib no commit `02a839bc624a28155c9f37ede1e7945c955633f4`) [RETIRADO: o número de arestas].

## Representação (fixada para reprodução exata)

- Nós: os nomes que aparecem no `grafo.tsv`, em ordem lexicográfica de Python (`sorted`), numerados de 0 em diante. Como a numeração segue a ordem lexicográfica, ordenar números é o mesmo que ordenar nomes.
- Arestas: pares `(a, b)` = "a importa b", em lista ordenada de forma crescente (`sorted`).

## Estatísticas no grafo

Exatamente as de RAM-06: árvore BFS a partir de `Mathlib.NumberTheory.LSeries.ZetaZeros`, com os pais de cada nível em ordem crescente e os filhos em ordem crescente; ordem de Strahler; N_k; R_b = exp(−b) pela regressão de ln N_k sobre k = 1…Ω; tamanho do fecho.

## Modelo nulo (sem ordem fixa)

- Cada nulo parte do grafo original.
- Em cada tentativa: `i, j = rng.sample(range(m), 2)`, com `m` = número de arestas, sobre a lista atual de arestas. Para `(a, b) = lista[i]` e `(c, d) = lista[j]`, propõe-se trocar por `(a, d)` e `(c, b)`.
- A proposta é rejeitada se `a == c`, `b == d`, `a == d` ou `c == b`; se `(a, d)` ou `(c, b)` já existem; ou se o grafo resultante tiver ciclo.
- A verificação de ciclo usa uma ordem topológica **dinâmica** (algoritmo de Pearce e Kelly, 2006): as duas arestas antigas são removidas, insere-se `(a, d)` e depois `(c, b)`. Se alguma das inserções criar ciclo, tudo é desfeito. A ordem é atualizada a cada troca aceita, então nenhuma ordem fica fixa ao longo da cadeia. Implementação: [`nulo_livre.py`](nulo_livre.py).
- Trocas aceitas atualizam a lista nas mesmas posições `i` e `j`.
- 10 × m tentativas por nulo, todas contadas, inclusive as rejeitadas.
- Gerador: `random.Random(20261128 + i)`, i = 0…99.
- **Duas ordens iniciais**, para diagnosticar a mistura: os nulos i = 0…49 começam da ordem topológica A (Kahn com as dependências saindo primeiro e desempate pelo menor número); os nulos i = 50…99 começam da ordem B (Kahn no grafo direto com desempate pelo menor número, depois invertida). [RETIRADO: o que essas duas ordens fixas davam em RAM-06]

## Diagnóstico de mistura (fixado agora)

Se a cadeia esquece o ponto de partida, os nulos que começam em A e em B devem ter a mesma distribuição. Teste de Kolmogorov-Smirnov de duas amostras (`scipy.stats.ks_2samp`, padrão bilateral) entre os grupos A e B, para R_b e para o tamanho do fecho. **Se algum dos dois testes tiver p < 0,01, a mistura é declarada insuficiente e a resposta é "inconclusivo".** Também se relatam aceitação e a fração de arestas originais que sobram.

## Regra de decisão (igual à de RAM-06)

- Com os 100 nulos juntos, intervalo de 97,5% de Ω e de R_b (percentis 1,25 e 98,75, por interpolação linear na posição h = (n − 1)p dos valores ordenados), intervalos fechados.
- **"Sim, difere"** se o valor do Mathlib cair fora do intervalo em pelo menos uma das duas estatísticas; **"não"** se cair dentro nas duas (desde que a mistura passe no diagnóstico).
- Relata-se a fração de nulos estritamente abaixo, igual e acima do real.

## Limite de tempo

Computação até 30 minutos com 2 processos. Se estourar, o resultado é registrado como interrompido; o número de tentativas não é reduzido depois de ver dados.

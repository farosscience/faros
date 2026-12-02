# Resultado: RAM-11, tentativa T3 (diagnóstico de estabilização)

**Pela regra pré-registrada: k\* = 5 × m e resposta "não".** Partidas diferentes não mostraram diferença detectável a partir de 5 × m tentativas (36 testes, todos com p ≥ 0,022). Em 40 × m, o Mathlib não difere do nulo: R_b = 3,555 fica no meio do intervalo, e Ω = 7 coincide com o limite superior, dentro só por empate. Afirmação A4 em V0: falta recomputação externa.

- Método: [PREREGISTRO.md](PREREGISTRO.md), commit `7d34dcf` (01/12/2026, 23h41, horário de Brasília), antes de qualquer cálculo. Desenho revisado por um auditor cego em três rodadas.
- Execução: GitHub Actions, [execução 46797056909](https://github.com/zuimleo/faros/actions/runs/46797056909), disparada 31 s depois do commit, sobre o mesmo commit. As 24 tarefas e a agregação terminaram na primeira tentativa, sem reexecuções. A tarefa mais lenta durou 18 min (a estimativa era de até ~20 min). Resultados gravados pelo próprio Actions no commit `a26cb9b`.
- Dados brutos: `parte_*.json` (600 cadeias). Resumo: [resultados_estabilizacao.json](resultados_estabilizacao.json).

## Diagnóstico (passa se os 12 testes do ponto tiverem p ≥ 0,01)

Valores de p para R_b (KS), fecho (KS) e Ω ≥ 7 (Fisher):

| Ponto | XA contra L em 40 × m | XB contra L em 40 × m | XA contra XB | L (i 0–99) contra L (i 100–199) em 40 × m | Passa? |
| --- | --- | --- | --- | --- | --- |
| 5 × m | 0,466 / 0,394 / 0,613 | 0,466 / 0,112 / 0,839 | 0,628 / 0,328 / 0,840 | 0,815 / 0,078 / 0,469 | sim |
| 10 × m | 0,545 / 0,142 / 0,538 | 0,022 / 0,142 / 0,146 | 0,088 / 0,545 / 0,463 | 0,583 / 0,368 / 0,469 | sim |
| 20 × m | 0,178 / 0,394 / 0,354 | 0,221 / 0,793 / 0,682 | 0,866 / 0,713 / 0,678 | 0,994 / 0,815 / 0,469 | sim |

**k\* = 5 × m**, o menor ponto da grade, portanto um limite superior: a estabilização pode ter ocorrido antes. O menor p (0,022) é compatível com o acaso: o mínimo esperado de 36 valores de p uniformes fica perto de 0,027. Mediana de trocas aceitas em 5 × m: cerca de 78 mil. Arestas da partida que sobram: cerca de 2% em 5 × m e 0,26% em 40 × m (L).

## Regra de decisão de RAM-06 (L, i = 0…99, em 40 × m)

| Estatística | Mathlib | Intervalo de 97,5% | Abaixo / iguais / acima | Fora? |
| --- | --- | --- | --- | --- |
| Ω | 7 | 5 a 7 | 61% / 39% / 0% | não |
| R_b | 3,555 | 3,056 a 4,434 | 45% / 0% / 55% | não |

**Resposta: não.**

Relatado sem efeito na decisão:

- Regra com as 200 cadeias de L em 40 × m: "não" (Ω de 5 a 7; R_b de 3,071 a 4,881).
- Regra com as 100 primeiras em 10 × m: "não" (Ω de 5 a 7; R_b de 3,164 a 4,560).
- Como apoio à T1: 10 × m está no ou depois de k\*.

## Ressalvas (da auditoria do resultado)

- **Ω real é o máximo que o nulo produz.** Nas 2.000 medições das cadeias (600 cadeias, todos os pontos de 5 × m em diante), Ω nunca passou de 7. (Correção de 02/12/2026: o texto dizia 1.400 medições; a contagem certa é 200 × 4 + 400 × 3 = 2.000. Ω = 8 só aparece em 55 das 200 partidas de XA, que são nulos de ordem fixa de RAM-06, não o nulo livre.) O "não" em Ω depende do intervalo fechado. Leitura honesta: o Mathlib empata com o Ω máximo do nulo (39% dos nulos empatam); não é típico. Na prática, só R_b discrimina.
- **XA era extrema em fecho e em Ω ≥ 7; XB, só em Ω ≥ 7, para baixo; nenhuma em R_b.** (Correção de 02/12/2026, apontada pelo auditor cego do kit da T3: o texto dizia "extremas em fecho" para as duas. O fecho mediano de XB fica no percentil 11,5 de L em 40 × m: baixo, mas não extremo. O de XA fica acima de todas as 200 cadeias de L.)
  - Fecho mediano na partida: 5.684 (XA) e 1.025 (XB), contra 2.914,5 em L a 40 × m.
  - Fração com Ω ≥ 7 na partida: 99,5% (XA) e 4% (XB); em 5 × m, cerca de 42–44% nos dois.
  - R_b mediano na partida: 3,63 (XA) e 3,60 (XB), já no meio da distribuição de L em 40 × m.
  - Por isso o diagnóstico informa sobre fecho e Ω ≥ 7, e pouco sobre R_b.
- **L parte do grafo real**, que já está no meio do nulo; a convergência de L sozinha não mostra nada. O que informa são as partidas opostas e a comparação independente dentro de L.
- **Passar não prova mistura.** O KS só detecta diferenças grandes (distância máxima de ~0,16 com 200 contra 200; ~0,23 com 100 contra 100). A referência em 40 × m pode não ser estacionária. Não se demonstrou que as trocas conectam todos os DAGs com esses graus.
- O indício de deriva entre 5 e 10 × m visto na RAM-07 (outras métricas, outras partidas) não apareceu nestas estatísticas.
- O autor conhecia a T1, a T2 e a RAM-07 ao escrever o pré-registro (declarado nele).

## Auditoria

Auditoria cega operada pelo autor (AU6; **não conta para o quórum**). O auditor recalculou com código próprio os 36 testes, k\* e a regra, e conferiu a integridade das 600 cadeias, as sementes, as tentativas e a ordem temporal (pré-registro → execução sobre o mesmo commit). A diferença máxima entre os p dele e os do JSON foi 0. Refez do zero o ponto 5 × m de duas cadeias sorteadas por ele (L i = 112 e i = 1), com Ω, R_b, fecho, trocas aceitas, N_k e retenção idênticos. Veredito: **confirma com ressalvas** (as acima).

A afirmação fica em V0 até recomputação externa no protocolo Faros.

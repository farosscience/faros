> **Versão da etapa 1 do kit de auditoria (gerada por `gerar_etapa1.py`).** Este é o pré-registro da T3 com trechos retirados: os números do autor que você vai calcular às cegas (Ω e R_b do grafo real, o número de arestas m) e os números e respostas de tentativas anteriores. Ficam os motivos do método (por exemplo, por que o diagnóstico da T1 não servia), os tempos de execução e o histórico de revisão do desenho. Cada trecho retirado está marcado como [RETIRADO: ...]. Nada foi acrescentado ao método; os links do GitHub Actions foram atualizados para o endereço atual do repositório; o texto integral é entregue na etapa 2. Onde aparece Ω_real ou R_b_real, leia: o valor que você calcula no grafo real.

# Pré-registro: RAM-11, tentativa T3 (diagnóstico de estabilização)

Registrado em 01/12/2026 (horário de Brasília), **antes de qualquer cálculo desta tentativa**. O commit deste arquivo no git é a prova da data.

## Por que esta tentativa existe

O critério de resolução da RAM-11 (em `entries/RAM-11.yaml`, sem alteração) pede um modelo nulo sem ordem topológica fixa "com diagnóstico de mistura fixado antes (número de trocas até a estatística estabilizar)".

- O diagnóstico pré-registrado da T1 (KS entre nulos que começam nas ordens A e B) saiu vazio: a ordem inicial não entra na cadeia, então os dois grupos eram só sementes diferentes (beco B1).
- O teste de mistura da T2 foi fixado antes da T2, mas depois de o resultado da T1 ser conhecido; valida a T1 retroativamente. Além disso, não mede "número de trocas até estabilizar" (testa só se 10 × m basta) e não tem verificação externa.

Esta tentativa **pretende cumprir o critério como está escrito**: um diagnóstico fixado antes de qualquer cálculo, que estima em quantas tentativas de troca as estatísticas estabilizam, com cadeias novas, e a regra de decisão de RAM-06 aplicada depois desse ponto. O texto do critério não muda.

**A resposta da RAM-11 passa a ser a da T3, qualquer que seja o resultado.** A T1 não é revalidada por este diagnóstico (ele foi fixado depois de a T1 ser conhecida); fica como tentativa anterior, de apoio.

## O que já se sabe antes deste registro

Quem escreve este pré-registro conhece tudo o que está publicado:

- [RETIRADO: três itens com os resultados já publicados da T1 e da T2 da RAM-11 e da RAM-07 (respostas, intervalos, valores de p, medianas e um indício de deriva em 5 × m).]

**Sementes:** as bases abaixo (2040…–2044…) não aparecem em nenhum outro lugar do repositório (conferido por busca no texto e no código no dia do registro). Nenhuma cadeia desta tentativa foi rodada, nem em teste; o código foi testado só com dados sintéticos (números sorteados, sem o grafo).

## Dados, representação, estatísticas e cadeia

Iguais aos da T1 ([`../PREREGISTRO.md`](../PREREGISTRO.md)): mesmo `grafo.tsv` (SHA-256 `2c32c038…4713`), mesma raiz e regra BFS, mesmas estatísticas (Ω, N_k, R_b, fecho), mesma cadeia de trocas com ordem topológica dinâmica (Pearce e Kelly), mesma implementação ([`../nulo_livre.py`](../nulo_livre.py), função `cadeia_com_pontos`; [`../medir.py`](../medir.py), função `medir`). m = número de arestas [RETIRADO: o valor]. Em cada ponto confere-se que os graus de entrada e saída são os do original e, no último, que o grafo é acíclico.

## Conjuntos de cadeias (todas independentes)

| Conjunto | Cadeias | Grafo de partida | Semente da cadeia | Pontos registrados |
| --- | --- | --- | --- | --- |
| L | 200 (i = 0…199) | o original | `20401201 + i` | 5, 10, 20 e 40 × m |
| XA | 200 (i = 0…199) | nulo de ordem fixa A de RAM-06, 10 × m, semente `20411201 + i` | `20421201 + i` | 5, 10 e 20 × m |
| XB | 200 (i = 0…199) | nulo de ordem fixa B de RAM-06, 10 × m, semente `20431201 + i` | `20441201 + i` | 5, 10 e 20 × m |

Ordem topológica inicial: em L, a ordem A da T1; em XA e XB, a ordem fixa que gerou a partida (como na T2). A ordem inicial não afeta a cadeia (a aceitação depende só de haver ciclo). Os grafos de partida de XA e XB são gerados como na T2 (`../../RAM-06/medir.py`, função `nulo`; ordem B de `../../RAM-06/sensibilidade/medir_kahn_B.py`). São partidas afastadas **em fecho** [RETIRADO: as medianas de fecho dessas partidas na T2 e a dos nulos da T1]; não são necessariamente extremas para a distribuição do nulo livre, e o R_b de partida não é conhecido (será relatado). Em cada ponto registram-se Ω, N_k, R_b, fecho, trocas aceitas e a fração de arestas da partida que sobram. Código: [`rodar.py`](rodar.py) e [`agregar.py`](agregar.py).

## Diagnóstico de estabilização (fixado agora)

Para cada ponto k em {5, 10, 20} × m, quatro comparações entre amostras independentes (cadeias diferentes):

1. XA em k contra L em 40 × m;
2. XB em k contra L em 40 × m;
3. XA em k contra XB em k;
4. L (i = 0…99) em k contra L (i = 100…199) em 40 × m.

Em cada comparação, três testes:

- **R_b:** Kolmogorov-Smirnov de duas amostras (`scipy.stats.ks_2samp`, padrão: bilateral, `method="auto"`);
- **fecho:** o mesmo KS;
- **Ω:** teste exato de Fisher bilateral (`scipy.stats.fisher_exact`) na tabela 2 × 2 de nulos com Ω ≥ Ω_real contra Ω < Ω_real [RETIRADO: o valor de Ω_real]. É a fração que decide a regra [RETIRADO: onde Ω_real fica em relação ao intervalo]; um KS em Ω, que é discreto e tem poucos valores, seria conservador demais.

O ponto k **passa** se os doze testes tiverem p ≥ 0,01.

**k\*** = o menor k em {5, 10, 20} × m tal que k e todos os pontos maiores da lista passam. É um limite superior na grade (a estabilização pode ocorrer antes). Se 20 × m não passa, não há k\*. Relata-se também a mediana de trocas **aceitas** em cada ponto.

**Sem correção para múltiplos testes, de propósito.** Doze testes por ponto, cada um exigindo p ≥ 0,01, tornam mais fácil reprovar, nunca mais fácil passar. Risco declarado: mesmo com mistura perfeita, um ponto reprova por acaso em no máximo cerca de 12% das vezes (cota de Bonferroni, 12 × 0,01; com testes independentes seria 1 − 0,99¹² ≈ 11%; como os testes são correlacionados e o KS e o Fisher são conservadores com empates, o valor real tende a ser menor). Só uma reprovação em 20 × m torna a resposta "inconclusiva" sem necessidade; reprovar em 5 ou 10 × m apenas empurra k\* para cima, e a regra usa 40 × m de qualquer jeito. Escolheu-se aceitar esse risco em vez de usar Holm porque o erro possível é deixar de concluir, nunca concluir mistura sem ela; uma correção afrouxaria justamente o teste que sustenta a resposta. Por isso o resultado "sem k\*" é lido como "não se mostrou estabilização até 20 × m", e não como "a cadeia não estabiliza".

## Regra de decisão da T3 (igual à de RAM-06)

- **Sem k\*:** resposta **inconclusiva** (não se mostrou estabilização até 20 × m; ver o risco declarado acima).
- **Com k\*:** com as cadeias de L de **i = 0 a i = 99** (sementes `20401201` a `20401300`; as 100 primeiras pela ordem das sementes, as mesmas da comparação 4) em 40 × m (40 ≥ 2 × k\* em qualquer caso), sem outra escolha possível, intervalo de 97,5% de Ω e de R_b (percentis 1,25 e 98,75, interpolação linear na posição h = (n − 1)p dos valores ordenados), intervalos fechados. **"Sim, difere"** se Ω_real ou R_b_real do Mathlib [RETIRADO: os dois valores] cair fora em pelo menos uma das duas; **"não"** se cair dentro nas duas. Usam-se 100 cadeias para a regra ficar igual à de RAM-06 e da T1; as cadeias i = 100…199 entram só no diagnóstico e num relato sem efeito.

## Relatado sem efeito na decisão

KS em Ω nas mesmas comparações; L em k contra L em 40 × m (mesmas cadeias, portanto não independentes); a regra de decisão com as 200 cadeias de L em 40 × m e com as 100 primeiras em 10 × m; se 10 × m está no ou depois de k\* (só como apoio à T1); medianas de R_b, fecho, retenção e trocas aceitas em cada ponto e conjunto; fecho e R_b medianos nas partidas de XA e XB.

## Limites conhecidos

- Com 200 contra 200 e α = 0,01, o KS só reprova diferenças com distância máxima entre as distribuições acumuladas de cerca de 0,16 ou mais; com 100 contra 100 (comparação 4), cerca de 0,23. O Fisher em Ω ≥ Ω_real só detecta mudanças grandes na fração. Passar não prova mistura perfeita.
- A referência (40 × m) não é garantidamente estacionária. Mistura mais lenta que 40 × m e invisível nas estatísticas medidas não seria detectada.
- O nulo converge para a distribuição uniforme sobre os DAGs alcançáveis por trocas a partir do grafo original; não se demonstrou que as trocas conectam todos os DAGs com esses graus.
- São 36 testes no total (12 por ponto, 3 pontos), sem correção. Para a resposta, só os 12 de 20 × m podem gerar um "inconclusivo" desnecessário (risco de no máximo ~12%, acima); os de 5 e 10 × m mudam apenas k\* e o relato de apoio à T1. O erro possível é deixar de concluir, nunca declarar mistura sem ela.
- O autor conhecia os resultados da T1, da T2 e da RAM-07 ao escrever este pré-registro (ver acima).

## Execução e limite de tempo

GitHub Actions, workflow [`.github/workflows/ram11-estabilizacao.yml`](../../../.github/workflows/ram11-estabilizacao.yml), Python 3.12, numpy 2.5.3, scipy 1.18.1: 24 tarefas (L, XA e XB, cada um em 8 partes de 25 cadeias, `i mod 8`, 4 processos por tarefa) e uma tarefa final que junta as partes e grava `resultados_estabilizacao.json` nesta pasta, com o commit executado.

**Tempo estimado, sem rodar nada no grafo** (dos registros de execuções anteriores nas mesmas máquinas): na T2 da RAM-11 ([execução 46220391684](https://github.com/farosscience/faros/actions/runs/46220391684)), cada cadeia levou de 14 a 40 s para 10 × m (S1) e de 47 a 80 s para 20 × m (S2), de 2,5 a 4 s por m de tentativas (4 s é o máximo, usado abaixo como teto); gerar a partida de ordem fixa custou poucos segundos (S3: 20 a 41 s com a cadeia de 10 × m); cada tarefa de 25 cadeias durou de 3 a 9 min. Na RAM-07 ([execução 46506665821](https://github.com/farosscience/faros/actions/runs/46506665821)), mesma cadeia, tarefas de 3,5 a 6 min. Para a T3, pelo teto: cadeia de L (40 × m) até cerca de 170 s; de XA e XB (20 × m mais a partida) até cerca de 85 s. Com 25 cadeias em 4 processos (7 rodadas), uma tarefa de L leva cerca de 20 min e uma de XA ou XB cerca de 10 min, umas 18 vezes abaixo do limite de 6 horas do GitHub. Não é preciso dividir mais.

**Limite e falhas:** cada tarefa tem limite de 120 min (seis vezes o estimado), para que um travamento apareça como falha em vez de consumir 6 horas. Se uma tarefa falhar ou estourar o limite, reexecuta-se **só essa tarefa**, na mesma execução ("Re-run failed jobs"), com o mesmo código e as mesmas sementes; o resultado é determinístico, então a reexecução produz as mesmas cadeias. São permitidas até duas reexecuções por tarefa, inclusive da tarefa final de agregação (por exemplo, se o push falhar). Vale **uma única execução** do workflow: não se dispara uma execução nova depois de começar esta; se a execução inteira for cancelada antes de terminar, uma nova execução com o mesmo commit conta como reexecução e só pode repetir as mesmas sementes. O resultado só é gravado no repositório quando as 600 cadeias estão presentes; com partes faltando, o resumo fica apenas como artefato da execução. Se, depois das reexecuções, ainda faltar alguma parte, o resultado é registrado como **interrompido** num `RESULTADO.md` nesta pasta, com o link da execução e a lista das tarefas que falharam. O número de tentativas nunca é reduzido, e nenhuma semente é trocada.

## Auditoria

Desenho revisado por um auditor cego em duas rodadas antes do registro. Primeira: aprova com ressalvas; achados aplicados: sementes novas, Ω no diagnóstico, resposta sempre da T3, RAM-07 no que já se sabia, comparação independente dentro de L, trocas aceitas, versões fixadas, conferência de graus. Segunda: aprova com ressalvas menores; aplicadas (gravar só resultado completo, KS em Ω também na comparação 4, nota sobre os 36 testes). Terceira, só das mudanças finais (cadeias que decidem, risco sem correção, tempo e falhas): aprova com ressalvas; aplicadas (faixas de tempo corrigidas, cota de Bonferroni, registro de "interrompido", execução única). O resultado vale como V0 até recomputação externa no protocolo Faros.

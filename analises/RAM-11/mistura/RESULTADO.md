# Resultado: RAM-11, tentativa T2 (teste de mistura)

**O critério operacional pré-registrado foi cumprido: o teste não encontrou falta de mistura em 10 × m, e a resposta "não" da T1 fica não refutada.** Isso não prova que 10 × m basta: com 100 contra 100 e α = 0,01, o KS só reprova diferenças grandes (distância máxima entre as distribuições acumuladas de 0,23 ou mais).

Desenho resumido: S1 = as 100 cadeias da T1 (sementes 20261128 + i); S2 = 100 cadeias novas com 20 × m (sementes 20271128 + i); S3 = 100 cadeias de 10 × m, 50 partindo de nulos de ordem fixa A (S3A) e 50 de ordem fixa B (S3B) de RAM-06. Detalhes no pré-registro. Afirmação em V0; ver Auditoria.

- Método: [PREREGISTRO.md](PREREGISTRO.md), publicado antes da execução (commit `d07cf86`) e revisado por uma auditoria cega de desenho antes de rodar.
- Execução: GitHub Actions, [execução 46220391684](https://github.com/farosscience/faros/actions/runs/46220391684), 12 tarefas em paralelo, 9 min 13 s, com registro público.
- Dados brutos: `parte_*.json`; resumo: [resultados_mistura.json](resultados_mistura.json).

## Critério principal (KS de duas amostras; passa se p ≥ 0,01)

| Comparação | R_b | Fecho |
| --- | --- | --- |
| S1 em 10 × m contra S2 em 20 × m (mais tentativas) | p = 0,111 | p = 0,078 |
| S1 em 10 × m contra S3A em 10 × m (partida de fecho grande) | p = 0,804 | p = 0,350 |
| S1 em 10 × m contra S3B em 10 × m (partida de fecho pequeno) | p = 0,804 | p = 0,173 |

Integridade: as 100 cadeias de S1 em 10 × m reproduzem exatamente a T1.

## Partidas opostas

| | Fecho mediano na partida | Fecho mediano em 10 × m |
| --- | --- | --- |
| S3A | 5.695 | 2.622 |
| S3B | 1.080 | 3.200 |
| S1 (grafo original) | 3.420 | 2.899,5 |

Partindo de extremos opostos, as cadeias chegam à faixa de S1. Isso mostra que saíram dos extremos, não que chegaram à distribuição estacionária: com fecho de 350 a 5.002, o cruzamento das medianas é compatível com ruído (AU5). O R_b na partida de S3A e S3B não foi relatado. Sobram cerca de 0,7% das arestas da partida. S3A contra S3B em 10 × m: p = 0,97 (R_b) e 0,11 (fecho).

## Relatado sem efeito na decisão

- Sensibilidade: a regra de decisão de RAM-06 aplicada a S2 em 20 × m também dá "não" (intervalo de Ω de 4 a 7, com 59% abaixo e nenhum acima do real; intervalo de R_b de 3,07 a 4,63).
- S1 em 5 × m contra S2 em 20 × m: p = 0,37 (R_b), 0,91 (fecho).

## Ressalvas (da auditoria)

- O fecho tem dispersão enorme (de 350 a 5.002), o que reduz o poder do KS com 100 contra 100.
- Os p-valores de S1 contra S2 são os mais baixos (0,078 no fecho): sinal limítrofe, segundo a AU4. As medianas de S2 oscilam entre 10 × m e 20 × m (2.637 e 3.208), o que é compatível com ruído numa distribuição tão dispersa, mas é o ponto a vigiar.

- Evidência adicional, achada pela AU5: entre 5 × m e 10 × m da mesma cadeia, a correlação entre as 100 cadeias da T1 é quase nula (R_b −0,03; fecho 0,11; Ω 0,09). Apoia, sem provar, que 10 × m passa do tempo de descorrelação dessas estatísticas.
- O nulo converge para a distribuição uniforme sobre os DAGs alcançáveis por trocas a partir do grafo original; não se demonstrou que as trocas conectam todos os DAGs com esses graus.

## Auditorias

Esta tentativa (T2) não teve recomputação externa: as auditorias externas por amostra ([AU3](../AU3/AUDITORIA-AU3.md), [AU4](../AU4/AUDITORIA-AU4.md), [AU5](../AU5/AUDITORIA-AU5.md)) refizeram cadeias da T1, mas não receberam os dados brutos da T2 (`parte_*.json`).


Auditoria cega enxuta, operada pelo autor (não conta para o quórum): recalculou os seis testes e a integridade a partir dos dados brutos, com código próprio. Veredito: **com ressalvas** (as acima); confirma que o critério passa e que "não refutada" é a formulação correta.

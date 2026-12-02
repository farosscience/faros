# Resultado: RAM-11, tentativa T1

**Resposta pela regra pré-registrada: não.** Com o nulo sem ordem topológica fixa, Ω = 7 e R_b = 3,555 do Mathlib ficam dentro dos intervalos de 97,5% dos 100 nulos. **Mas a mistura da cadeia não foi demonstrada:** o diagnóstico pré-registrado se mostrou incapaz de medi-la (ver Desvios). **Atualização (T2, 29/11/2026):** um teste de mistura pré-registrado, com partidas opostas, não encontrou falta de mistura em 10 × m (critério operacional cumprido); a resposta fica não refutada. Ver [mistura/RESULTADO.md](mistura/RESULTADO.md). Esteve marcada como resolvida de 30/11 a 01/12/2026 e foi reaberta na revisão geral (ver a entrada). **Atualização (T3, 01–02/12/2026):** um diagnóstico de estabilização pré-registrado antes de qualquer cálculo, com 600 cadeias novas, deu k\* = 5 × m e resposta "não"; a resposta da pergunta passa a ser a da T3, e esta T1 fica como apoio. Ver [estabilizacao/RESULTADO.md](estabilizacao/RESULTADO.md). Na prática só R_b discrimina: Ω real está no máximo dos nulos e entra no intervalo apenas por empate com o limite.

- Método: [PREREGISTRO.md](PREREGISTRO.md), publicado antes do cálculo (commit `57b421c`).
- Código: [medir.py](medir.py) e [nulo_livre.py](nulo_livre.py). Para reproduzir: `python medir.py --processos 2` (cerca de 24 min).
- Números completos, incluindo os 100 nulos: [resultados.json](resultados.json).

## Números

| Estatística | Mathlib | Intervalo de 97,5% dos 100 nulos | Abaixo / iguais / acima do real | Fora? |
| --- | --- | --- | --- | --- |
| Ordem de Strahler Ω | 7 | 5 a 7 | 70% / 30% / 0% | não |
| Razão de bifurcação R_b | 3,555 | 3,138 a 4,497 | 26% / 0% / 74% | não |

- Ω nos nulos: 6 (67), 7 (30), 5 (2), 4 (1).
- Aceitação média das trocas: 67,3%. Arestas originais que sobram no fim: 0,65% (contra 12,5% no nulo com ordem fixa de RAM-06).
- Fecho dos nulos: de 350 a 5.002, mediana 2.899,5; o do Mathlib (3.420) fica acima de 70% deles. Não entra na regra de decisão.

## Comparação com RAM-06

| | RAM-06, ordem fixa A | RAM-06, ordem fixa B | RAM-11, sem ordem fixa |
| --- | --- | --- | --- |
| Nulos abaixo do Ω real | 0% | 95% | 70% |
| Fecho mediano dos nulos | 5.687 | 1.090 | 2.899,5 |
| Resposta | não | não | não |

Sem ordem fixa, o nulo fica entre os dois extremos de RAM-06. A resposta "não" se mantém nas três versões.

## Desvios e falhas do pré-registro

1. **O diagnóstico de mistura não mede mistura (falha de desenho, achada pela auditoria).** A troca é aceita ou rejeitada só conforme o grafo resultante tenha ciclo; a ordem topológica inicial não influencia a cadeia. O auditor confirmou: o nulo i = 0 sai com as mesmas arestas partindo da ordem A ou da B. Os grupos "A" e "B" eram, portanto, só sementes diferentes da mesma cadeia, e o teste de Kolmogorov-Smirnov (p = 0,27 para R_b; p = 0,87 para o fecho) passaria de qualquer jeito. Pela letra do pré-registro, o diagnóstico "passou" e a resposta é "não"; mas isso não é evidência de mistura. As 0,65% de arestas originais que sobram são um bom indício, não um teste.
2. Sem outros desvios: o código segue o pré-registro, conferido pela auditoria.

## Ressalvas (da auditoria)

- **Ω real na borda superior.** Nenhum nulo passa de 7; o real fica dentro só por empate com o limite do intervalo fechado. Com Ω discreto, o teste é pouco resolutivo.
- **R_b depende de Ω.** A mediana de R_b é 4,00 nos nulos com Ω = 6 e 3,53 nos nulos com Ω = 7. Condicionado a Ω = 7, o R_b real (3,555) fica perto da mediana (18 de 30 abaixo), então "não difere em R_b" se mantém.
- Os grupos de sementes 0–49 e 50–99 têm Ω = 7 em 20 e 10 nulos (Fisher p ≈ 0,049, sem correção). Isso é variação entre sementes, não falta de mistura, mas mostra a sensibilidade de Ω com 100 nulos.

## Próximo passo

Um diagnóstico de mistura que funcione, pré-registrado: comparar as distribuições com 5 × m, 10 × m e 20 × m tentativas, ou a autocorrelação de R_b ao longo da cadeia. Só depois disso, e de auditorias externas, a pergunta pode ser resolvida.

## Auditoria

[AUDITORIA.md](AUDITORIA.md): veredito com ressalvas. O auditor implementou a verificação de ciclo do zero, por busca direta, sem ver este código, e obteve cadeias idênticas às do autor para os nulos i = 0 e i = 50. Auditoria operada pelo autor: não conta para o quórum.

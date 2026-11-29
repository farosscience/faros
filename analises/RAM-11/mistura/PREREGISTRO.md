# Pré-registro: RAM-11, tentativa T2 (teste de mistura)

Registrado em 29/11/2026, antes de qualquer cálculo desta tentativa. Corrige a falha da T1: o diagnóstico A/B não media mistura (a ordem inicial não influencia a cadeia).

## Pergunta desta tentativa

10 × m tentativas por nulo bastam para a cadeia do nulo sem ordem fixa esquecer o grafo inicial? Se sim, a resposta "não" da T1 fica sustentada; se não, a T1 passa a inconclusiva.

## Desenho

Mesma cadeia, mesmo grafo, mesmas estatísticas e mesma implementação da T1 ([`../nulo_livre.py`](../nulo_livre.py) e [`../medir.py`](../medir.py)), com dois conjuntos **independentes** de cadeias:

- **S1**: as 100 cadeias da T1 (sementes `20261128 + i`, i = 0…99), com estatísticas registradas em 5 × m e 10 × m tentativas. As de 10 × m devem reproduzir exatamente a T1 (checagem de integridade).
- **S2**: 100 cadeias novas (sementes `20271128 + i`, i = 0…99), com 20 × m tentativas e estatísticas registradas em 1, 2, 5, 10 e 20 × m.

- **S3**: 100 cadeias que partem de **grafos iniciais extremos**, com 10 × m tentativas. Para i = 0…49 (S3A), o grafo inicial é um nulo de ordem fixa A de RAM-06 (fecho tipicamente grande); para i = 50…99 (S3B), um nulo de ordem fixa B (fecho tipicamente pequeno). Cada grafo inicial é gerado pelo nulo de RAM-06 (`../../RAM-06/medir.py`, função `nulo`, 10 × m tentativas, ordem A ou a ordem B de `../../RAM-06/sensibilidade/medir_kahn_B.py`) com semente `20281128 + i`; a cadeia livre parte dele com semente `20291128 + i`, usando como ordem inicial a ordem fixa que o gerou. Em RAM-06 esses dois tipos tinham fechos medianos de 5.687 e 1.090.

S1 e S2 partem do grafo original (a ordem inicial não afeta a cadeia, como mostrou a T1). Em cada ponto registram-se Ω, R_b, fecho e a fração de arestas do grafo de partida que sobram.

## Critério de mistura (fixado agora)

Testes de Kolmogorov-Smirnov de duas amostras (`scipy.stats.ks_2samp`, bilateral), para **R_b e fecho**, em três comparações:

1. S1 em 10 × m contra S2 em 20 × m (mais tentativas a partir do mesmo início);
2. S1 em 10 × m contra S3A em 10 × m (partida de fecho grande);
3. S1 em 10 × m contra S3B em 10 × m (partida de fecho pequeno).

- Se os seis testes tiverem p ≥ 0,01: **10 × m considerado suficiente**; a resposta da T1 fica **não refutada** pelo teste de mistura (não "provada": o teste tem poder limitado).
- Se algum tiver p < 0,01: **mistura insuficiente em 10 × m**; a T1 passa a **inconclusiva**.

Seis testes sem correção tornam mais fácil reprovar, nunca mais fácil passar. Ω é relatado mas não entra no critério: é discreto, e o KS fica conservador demais com empates. A comparação 2 contra 3 é a mais importante: partidas opostas que chegam à mesma distribuição são evidência de que a cadeia esquece o início.

Relatado também, sem efeito na decisão: os mesmos testes para Ω; S3A contra S3B diretamente; S1 em 5 × m contra S2 em 20 × m; a evolução das medianas de R_b, fecho e retenção em S2 ao longo de 1, 2, 5, 10 e 20 × m; e a regra de decisão de RAM-06 aplicada a S2 em 20 × m, como sensibilidade.

**Limite conhecido:** com 100 contra 100, o teste de KS só detecta diferenças moderadas entre distribuições. Passar no teste não prova mistura perfeita; reprovar indica falta de mistura.

## Execução

Nas máquinas padrão do GitHub Actions (4 processadores cada), em 12 tarefas paralelas (S1, S2 e S3, cada um dividido em 4 partes de 25 cadeias), pelo workflow [`.github/workflows/ram11-mistura.yml`](../../../.github/workflows/ram11-mistura.yml). O registro da execução fica público na aba Actions do repositório. Uma tarefa final junta as partes e grava `resultados_mistura.json` nesta pasta.

## Limite de tempo

6 horas por tarefa (limite do GitHub). Se uma tarefa falhar ou estourar, a agregação roda mesmo assim e registra o resultado como interrompido, sem reduzir tentativas.

## O que já foi visto antes de rodar

Um teste de funcionamento local com 2 cadeias de S3 (i = 0 e i = 50), só em 1 × m: fechos de partida 5.618 (S3A) e 324 (S3B), e 4.564 e 2.380 depois de 1 × m. Nenhum dado em 10 × m ou 20 × m foi visto, e nenhuma escolha deste pré-registro foi feita depois disso.

## Revisão antes de rodar

Este desenho passou por uma auditoria cega só de desenho antes de qualquer execução. Ela apontou que a versão anterior (só S1 contra S2, ambos partindo do grafo original) deixava passar mistura lenta, e propôs o conjunto S3. Também levou a escrever "não refutada" em vez de "sustentada".

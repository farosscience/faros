# Auditoria AU2: RAM-06, tentativa T2

- Data: 28/11/2026
- Protocolo: faros-v0.1, **cega, mas operada pelo autor** (não conta para o quórum)
- Auditor: agente sem contexto (modelo declarado: Claude Opus 5.5, Anthropic, a mesma família do autor)
- Veredito: **com ressalvas**

## Como foi feita

Fase 1: o auditor recebeu só o pré-registro e o código-fonte do Mathlib, foi proibido de abrir o repositório Faros e implementou o método do zero. Fase 2: depois de anotar seus números, leu o código e os resultados do autor e comparou.

## Números do auditor (Fase 1)

- 8.742 arquivos, 23.949 arestas, nenhum laço.
- Regra BFS: Ω = 7; N_k = 1.647, 372, 103, 26, 6, 2, 1; R_b = 3,555; fecho de 3.420.
- Regra DFS: Ω = 7; R_b = 3,450.
- 100 nulos (numpy, sementes do pré-registro, aceitação ~18,8%): intervalo de Ω [7, 8], fração abaixo 0 e iguais 0,74; intervalo de R_b [3,089; 3,865], fração abaixo 0,29. Fecho dos nulos: mediana 5.672.
- Resposta: não difere.
- Leituras de ambiguidades: `module -- comentário` conta como `module`; gerador numpy; percentil por interpolação linear; tentativa com i = j conta como rejeitada.

## Comparação (Fase 2)

| Item | Auditor | Primeira execução do autor | Autor, parser corrigido |
| --- | --- | --- | --- |
| Arestas | 23.949 | 23.216 | 23.949 |
| Ω BFS | 7 | 7 | 7 |
| R_b BFS | 3,5551 | 3,5549 | 3,5551 |
| Fecho | 3.420 | 3.314 | 3.420 |
| Intervalo de R_b | 3,089–3,865 | 3,084–3,852 | 3,100–3,840 |
| Resposta | não | não | não |

## Achados

1. **Bug de leitura (real):** linhas como `module -- shake: keep-all` encerravam o cabeçalho; 140 arquivos perdiam todos os imports (733 arestas), entre eles `Mathlib.Init` e `Mathlib.Tactic`. É desvio do pré-registro. Corrigido, os números batem; a resposta não muda.
2. A diferença restante entre os nulos do auditor e os do autor é aleatoriedade (geradores diferentes).
3. Nenhum bug encontrado no BFS, no DFS, no Strahler, em N_k, no algoritmo de Kahn, na restrição topológica ou na checagem de graus.

## Ressalvas de interpretação

- Ω real coincide com o mínimo da distribuição nula; o teste de Ω tem pouco poder.
- Os nulos alcançam fechos ~66% maiores que o real.
- Mistura razoável mas incompleta com 10 × arestas tentativas (~12,5% das arestas originais ficam no lugar).
- O resultado vale para uma raiz e uma regra de árvore.

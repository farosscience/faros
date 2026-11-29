# Auditoria AU3: RAM-11, tentativas T1 e T2 (auditoria por amostra)

- Data: 29/11/2026
- Protocolo: faros-v0.1, auditoria por amostra do [AUDITAR.md](../../../AUDITAR.md)
- **Operada por Clara Garcia**, amiga do autor (nome publicado com autorização dada em RAM-06)
- Modelo declarado: GPT-6.2 (OpenAI)
- Conversa: https://chatgpt.com/share/6b0ba2ac-7920-83e9-ab8c-05238e6fa0e5 (duas mensagens, como previsto; os arquivos gerados não podem ser baixados pelo link compartilhado)
- Veredito: **com ressalvas** (conta como confirma)

## Etapa 1 (sem ver o resultado do autor)

- SHA-256 confere; grafo real: Ω = 7, N_k = 1.647, 372, 103, 26, 6, 2, 1, R_b = 3,555, fecho = 3.420.
- Sorteio próprio com `random.SystemRandom().sample(range(100), 3)`: **i = 93, 29, 89**.
- Cadeias refeitas do zero, com verificação de ciclo por busca bidirecional (sem ordem topológica), em Python com NumPy e Numba:

| i | 5 × m: Ω, R_b, fecho, aceitas | 10 × m: Ω, R_b, fecho, aceitas |
| --- | --- | --- |
| 93 | 7; 3,596959907; 4.381; 78.485 | 6; 4,114108814; 2.872; 161.241 |
| 29 | 7; 3,650315111; 4.730; 77.974 | 6; 4,222918301; 2.978; 160.494 |
| 89 | 6; 4,178007204; 3.496; 78.072 | 6; 4,078616234; 3.349; 161.452 |

- Em todos os pontos: sem ciclos, graus de entrada e saída preservados, 23.949 arestas, sem duplicatas.

## Etapa 2

- **24 de 24 valores iguais aos do autor** (diferença máxima de 8,9 × 10⁻¹⁶, arredondamento). O autor conferiu do seu lado: 24 de 24.
- Intervalos de 97,5% e decisão recalculados a partir dos 100 nulos: Ω de 5 a 7, R_b de 3,138 a 4,497, resposta **não**. Frações (70/30/0 para Ω; 26/0/74 para R_b), fecho, aceitação, R_b condicionado a Ω e o teste de Fisher conferem.

## Ressalvas

1. O diagnóstico de mistura da T1 não mede mistura (o autor já registrava). Pequeno exagero do autor: "passaria de qualquer jeito" não é literal, porque o teste ainda pode rejeitar por acaso.
2. "10 × m basta" na T2 é cumprir um critério operacional, não demonstração de convergência; não rejeitar diferença não prova igualdade de distribuições.
3. Ω não entra no critério principal de mistura da T2.
4. Os dados brutos da T2 não foram dados ao auditor (estão publicados no repositório).

## Por que a execução conta como verificada

As cadeias foram sorteadas pelo próprio auditor, e 24 números exatos não se acertam sem executar o algoritmo.

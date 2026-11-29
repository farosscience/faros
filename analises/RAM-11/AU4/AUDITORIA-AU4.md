# Auditoria AU4: RAM-11, tentativas T1 e T2 (auditoria por amostra)

- Data: 28–29/11/2026
- Protocolo: faros-v0.1, auditoria por amostra do [AUDITAR.md](../../../AUDITAR.md)
- **Operada por pessoa próxima do autor**, sem conhecimento do projeto, seguindo instruções de onde clicar, na conta Gemini do autor (a mesma operadora da AU5 de RAM-06)
- Modelo declarado: Gemini (Google), modo "Neon - Alto"
- Veredito: **com ressalvas** (conta como confirma)
- **Procedimento:** três mensagens em vez de duas. Na etapa 1 o Gemini atingiu o limite de execução antes de sortear as cadeias e sugeriu uma mensagem de continuação; a operadora enviou "pode rodar agora". A continuação foi neutra e anterior ao contato com o resultado do autor. O link compartilhado só abre com conta Google; o autor leu a conversa na própria conta.

## Etapa 1 (sem ver o resultado do autor)

- SHA-256 confere; grafo real: Ω = 7, N_k = 1.647, 372, 103, 26, 6, 2, 1, R_b = 3,555083, fecho = 3.420.
- Sorteio próprio com `random.SystemRandom()`: **i = 2, 85, 87**. Verificação de ciclo por busca bidirecional, validada antes contra busca simples (0 divergências em 2.000 tentativas).

| i | 5 × m: Ω, R_b, fecho, aceitas | 10 × m: Ω, R_b, fecho, aceitas |
| --- | --- | --- |
| 2 | 6; 3,738651; 2.215; 78.143 | 7; 3,536755; 4.018; 161.025 |
| 85 | 6; 4,188426; 3.251; 78.537 | 6; 3,479783; 1.179; 161.598 |
| 87 | 7; 3,491449; 4.476; 78.782 | 7; 3,604157; 4.376; 161.751 |

## Etapa 2

- **24 de 24 valores iguais aos do autor** (diferença máxima de 8,9 × 10⁻¹⁶); o autor conferiu: 24 de 24.
- Intervalos e decisão recalculados: Ω de 5 a 7, R_b de 3,138 a 4,497; resposta **não**. Demais números da T1 conferem.

## Erros e exageros apontados (corrigidos no texto)

1. "Mostrou que 10 × m basta" e "são suficientes" são fortes demais: não rejeitar diferença não mostra suficiência.
2. Com 100 contra 100 e α = 0,01, o KS só reprova se a distância entre as distribuições acumuladas for de pelo menos 0,23; diferenças menores passam. O p = 0,078 do fecho (S1 contra S2) e o salto da mediana de S2 entre 10 × m e 20 × m são sinais limítrofes.
3. Mediana do fecho: 2.899,5, não 2.900.
4. O CSV junta medições de 5 × m que vieram da T2 (S1), não da T1.
5. O texto da T2 resume pouco o desenho de S2 e S3 (está no pré-registro).

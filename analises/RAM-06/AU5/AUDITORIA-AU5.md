# Auditoria AU5: RAM-06, tentativa T2

- Data: 28/11/2026
- Protocolo: faros-v0.1, caminho sem internet do [AUDITAR.md](../../../AUDITAR.md)
- **Operada por pessoa próxima do autor**, sem conhecimento do projeto, que seguiu instruções de onde clicar, na conta Gemini do autor e na presença dele.
- Modelo declarado: Gemini (Google), modo informado pelo operador como "Neon - Alto". É uma família diferente das outras duas auditorias externas (OpenAI).
- Conversa: https://gemini.google.com/share/d/19obPQQ35NKXzn6nkHYTKrMUPfePklisp. O autor não conseguiu abri-la sem login; o registro usa as respostas copiadas pelo operador ([etapa 1](etapa1_resposta.txt), [etapa 2 com código e saídas](etapa2_codigo_e_resposta.txt)).
- Veredito: **com ressalvas**, que conta como confirma.

## Etapa 1 (sem ver o resultado do autor)

- SHA-256 confere; 23.949 arestas, 8.742 nós, sem duplicatas nem laços; grafo acíclico.
- BFS: Ω = 7; N_k = 1.647, 372, 103, 26, 6, 2, 1; R_b = 3,555083; fecho = 3.420. DFS: Ω = 7; R_b = 3,449959.
- Nulos: só 2 de 100, porque o limite de execuções de código foi atingido. Resposta na etapa 1: **inconclusivo**, sem números inventados.
- Escolhas de implementação declaradas já na etapa 1: `random.Random(20261128 + i)`, i = 0…99; duas chamadas a `randrange` por tentativa, com i = j contado como rejeição; Kahn na direção em que as dependências saem primeiro; BFS ordenando cada nível.

## Etapa 2 (depois de ver o resultado)

O auditor completou os 100 nulos e rodou análises de sensibilidade. Com as escolhas declaradas na etapa 1, reproduziu **exatamente** a distribuição nula do autor: Ω com 63% iguais a 7 e 37% iguais a 8; intervalo de R_b de 3,1003 a 3,8402; 41% abaixo; fecho mediano 5.687; mínimo 2.310; aceitação de 18,78%.

### Por que o voto conta, apesar da ordem das etapas

Os nulos foram concluídos depois de o auditor ver o resultado do autor, o que foge do procedimento. O voto foi aceito por este motivo: as escolhas de implementação estavam fixadas na etapa 1, antes de qualquer exposição, e conhecer o resumo do autor não ajuda a reproduzir 100 grafos aleatórios número a número. A concordância exata só sai de executar o mesmo algoritmo. Quem discordar desse critério tem aqui todo o material para julgar.

## Achados

1. **Ambiguidade da direção de Kahn (confirmada pelo autor).** O pré-registro admite duas ordens topológicas válidas. Na leitura B (Kahn no grafo direto, depois invertido), os nulos dão Ω ∈ {5: 11, 6: 84, 7: 5}, intervalo [5, 7], **95% dos nulos abaixo do real**; o intervalo de R_b fica em 3,000 a 4,582, a aceitação em 33,7% e o **fecho mediano em 1.090, menor que o real**. A resposta continua "não", mas o Mathlib passa a ficar no limite superior. Reexecução do autor: [sensibilidade/](../sensibilidade/).
2. **O contraste de fecho não indica localidade.** Ele inverte de sinal conforme a ordem topológica, porque a posição da raiz nessa ordem limita o que ela pode alcançar (posição 8.709 de 8.742 na leitura A; 6.031 na leitura B).
3. **Por que ~12,5% das arestas ficam no lugar.** Se todas as arestas tivessem a mesma chance de troca, só ~2,3% ficariam; o excesso vem da heterogeneidade imposta pela ordem fixa (46% das arestas têm vão menor que 100 posições).
4. A leitura de BFS sem ordenar cada nível mudaria o pai de 225 nós (R_b = 3,536); o autor implementou a leitura fiel.
5. Indexação i = 1…100 e gerador numpy mudam pouco os números e não mudam a resposta.

## Ressalvas

- O modelo nulo não amostra DAGs uniformemente: depende da ordem topológica fixa. Generalizar para "grafos aleatórios que preservam graus" exige um nulo sem ordem fixa (agora pergunta RAM-11).
- Ω tem pouca resolução: é inteiro e concentrado.
- A auditoria não cobre a construção do grafo a partir do código-fonte do Mathlib.

# Auditoria AU3: RAM-06, tentativa T2

- Data: 28/11/2026
- Protocolo: faros-v0.1, caminho sem internet do [AUDITAR.md](../../AUDITAR.md)
- **Operada por pessoa de fora**: Clara Garcia, amiga do autor (nome publicado com autorização). Ela anexou os arquivos e colou os textos; o autor não interveio.
- Conversa completa: https://chatgpt.com/share/6b0b7190-0220-83e9-a4b4-6bea08169368
- Modelo declarado: GPT-6.2 (OpenAI). É outra família de modelos, diferente da do autor (Claude).
- Veredito: **com ressalvas**, que conta como confirma pela regra fixada no PROTOCOLO antes desta auditoria
- **Execução do código:** na etapa 2, o próprio auditor disse não ter registro verificável da execução da etapa 1. A conversa compartilhada mostra só as duas mensagens previstas, sem tentativas refeitas, mas não exibe as células de código. A execução foi considerada verificada por outro caminho: o auditor obteve exatamente os sete N_k, o R_b com seis casas e o tamanho do fecho, valores que não estavam nos arquivos recebidos e que não há como acertar sem calcular. Com isso, A4 sobe para V1.

## Etapa 1: números do auditor (sem ver o resultado do autor)

- SHA-256 do grafo.tsv: confere. 23.949 arestas.
- BFS: Ω = 7; N_k = 1.647, 372, 103, 26, 6, 2, 1; R_b = 3,555083; fecho = 3.420.
- DFS: Ω = 7; R_b = 3,449959.
- Nulos (100, `random.Random` do Python com sementes 20261128 a 20261227, 239.490 tentativas por nulo): intervalo de 97,5% de Ω [7; 8]; de R_b [3,045900; 3,835838]; fração dos nulos abaixo do real 0,00 (Ω) e 0,44 (R_b); aceitação média das trocas 18,80%. Preservação de graus, número de arestas e ordem topológica verificada em todos os nulos.
- Resposta pelo critério: **não**.
- Leituras de ambiguidades: pais de cada nível em ordem lexicográfica; nulos indexados de 0 a 99; Kahn com desempate lexicográfico; lista de arestas ordenada e duas posições distintas sorteadas; trocas degeneradas rejeitadas; percentil por interpolação linear (NumPy); extremos contam como dentro do intervalo; "abaixo" estritamente menor; cada nulo parte do grafo original.

## Etapa 2: comparação com o resultado do autor

Concordância exata em arestas, fecho, Ω, todos os N_k, R_b (BFS e DFS) e intervalo de Ω. Diferenças apenas nos nulos: limite inferior de R_b 3,046 contra 3,100 e fração abaixo 44% contra 41%. O auditor considera isso compatível com detalhes de implementação do sorteio, mas ressalta que a compatibilidade não prova a causa, porque o pré-registro não fixava esses detalhes.

## Erros ou exageros do autor apontados (todos aceitos e corrigidos no RESULTADO.md)

1. "Não se distingue de grafos aleatórios" generaliza demais: são duas estatísticas, uma raiz e uma regra de árvore.
2. Chamar o fecho menor de "padrão real" é prematuro; é observação exploratória.
3. Os 12,5% de arestas que ficam no lugar não mostram, sozinhos, que os nulos puxam para o real, nem que o efeito é "leve".
4. O baixo poder do teste de Ω não foi estimado formalmente.
5. O bug de leitura foi um erro real; a diferença de 733 arestas confere, mas a correção no código não pôde ser verificada (o código não foi dado ao auditor, de propósito).

## Ressalvas

- Alguns números do autor (8.742 arquivos, 63% dos nulos iguais, mediana de 5.687 nos fechos nulos, 12,5% de arestas remanescentes) não foram confirmados de forma independente.
- O nulo preserva também uma ordem topológica fixa, e isso deve acompanhar a interpretação.
- 100 nulos limitam a precisão dos percentis extremos.
- Formulação proposta pelo auditor, adotada: "Pelo critério pré-registrado, não foi detectada diferença em Ω ou R_b entre a árvore BFS do Mathlib, para a raiz selecionada, e os grafos nulos submetidos às restrições estabelecidas."

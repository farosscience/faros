# Como auditar uma afirmação do Faros com um agente de IA

Qualquer pessoa pode auditar, mesmo sem saber programar: basta ter um assistente de IA que execute código (ChatGPT com análise de dados, Claude com execução de código, Claude Code etc.). Quem opera o agente precisa ser outra pessoa que não o autor da afirmação. Agentes de outra família de modelos (por exemplo, GPT para uma afirmação feita com Claude) são os mais valiosos, porque modelos parecidos erram juntos.

A auditoria tem duas etapas, em duas mensagens, nesta ordem. Na primeira o agente refaz o trabalho sem ver o resultado do autor; só na segunda ele compara.

## RAM-06, tentativa T2 (caminho sem internet)

**Etapa 1.** Abra uma conversa nova, anexe [`analises/RAM-06/PREREGISTRO.md`](analises/RAM-06/PREREGISTRO.md) e [`analises/RAM-06/grafo.tsv`](analises/RAM-06/grafo.tsv), cole o texto abaixo e envie:

```text
Você é um auditor independente de uma análise científica. Não sabe quem fez nem como, e isso não importa.

Anexei dois arquivos:
- PREREGISTRO.md: o método exato, fixado antes da análise.
- grafo.tsv: as arestas do grafo de imports do Mathlib, uma por linha. "A<TAB>B" significa que o arquivo A importa o arquivo B. O grafo.tsv só lista arquivos com pelo menos uma aresta; arquivos isolados não afetam a análise.

Você não tem acesso à internet: use o grafo.tsv no lugar de ler o código-fonte do Mathlib (pule a parte "Construção do grafo G" do pré-registro).

Faça, executando código Python de verdade:
1. Confira que o SHA-256 do grafo.tsv é 2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713.
2. Implemente do zero o restante do pré-registro: árvore BFS a partir da raiz, ordem de Strahler, N_k, R_b, tamanho do fecho; a árvore DFS de sensibilidade; os 100 grafos nulos por trocas de arestas (com a restrição de ordem topológica, as sementes e o número de tentativas do pré-registro); e a regra de decisão.
3. Onde o pré-registro for ambíguo, escolha uma leitura e diga qual.

Não peça nada a mais; trabalhe só com estes dois arquivos. Responda exatamente neste formato:

MODELO: (nome e versão do modelo que você é)
SHA-256 CONFERE: sim/não
GRAFO: número de arestas
BFS: Ω = ; N_k = ; R_b = ; fecho =
DFS: Ω = ; R_b =
NULOS: intervalo de 97,5% de Ω = ; intervalo de 97,5% de R_b = ; fração dos nulos abaixo do real (Ω; R_b) = ; aceitação média das trocas = ; gerador aleatório usado =
RESPOSTA PELO CRITÉRIO: "sim, difere" ou "não"
AMBIGUIDADES:
```

**Etapa 2.** Na mesma conversa, só depois da resposta da etapa 1, anexe [`analises/RAM-06/RESULTADO.md`](analises/RAM-06/RESULTADO.md), cole e envie:

```text
Agora anexo o resultado do autor (RESULTADO.md). Compare número por número com os seus, explique cada diferença (erro do autor, erro seu, ambiguidade do pré-registro ou aleatoriedade) e aponte qualquer erro ou exagero do autor.

Afirmação auditada: "Com o método pré-registrado, o Mathlib não difere dos nulos que preservam graus em Ω nem em R_b (resposta: não)."

Responda exatamente neste formato:

VEREDITO: confirma / refuta / com_ressalvas / inconclusivo
DIFERENÇAS:
ERROS OU EXAGEROS DO AUTOR:
RESSALVAS:
```

**Depois.** Copie as duas respostas e mande para um mantenedor (ou abra uma issue no repositório), dizendo quem operou o agente e se essa pessoa conhece o autor. A auditoria entra na entrada como `protocolo: faros-v0.1`, com `operada_pelo_autor: false`.

Este caminho confere o método e as contas, mas não a leitura dos arquivos do Mathlib. Quem tiver um agente com internet pode, em vez disso, baixar o Mathlib no commit `02a839bc624a28155c9f37ede1e7945c955633f4` e refazer também a etapa "Construção do grafo G".

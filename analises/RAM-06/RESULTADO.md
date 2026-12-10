# Resultado: RAM-06, tentativa T2

> **Nota de 10/12/2026: estado atual.** A nota de 02/12/2026, abaixo, e o texto depois da linha ficam como estavam; o que mudou está marcado com [SUPERADO] ou [RESSALVA de 10/12/2026]. Onde esta nota e o resto divergirem, vale esta nota.
>
> - **A afirmação A4 está confirmada, em V2, desde 10/12/2026**, com 3 de 3 votos cegos que confirmam: AU3 e AU4 (GPT) e AU6 (Claude Sonnet 5.5, Victoria Sciorili), todas "com ressalvas". As três pessoas conhecem o autor (piloto). Duas famílias de modelos, mas não as do quórum antigo: a frase sobre "duas famílias de modelos" no parágrafo [SUPERADO] logo abaixo da linha falava de AU3, AU4 e AU5.
> - **A pergunta RAM-06 continua marcada como aberta**: passar a resolvida é decisão à parte (ver a entrada).
> - **Ressalvas da AU6**, sem mudar o texto da A4 nem o pré-registro:
>   1. **Limite do intervalo.** O Ω real = 7 fica exatamente no limite do intervalo de 97,5% dos nulos nas duas leituras da ordem topológica: no limite inferior na leitura A ([7, 8]) e no superior na leitura B ([5, 7]). O "não" depende de tratar o intervalo como fechado (o limite conta como dentro), convenção que o pré-registro não fixa. As três auditorias que votam usaram intervalo fechado.
>   2. **"Moda e mediana" só na leitura A.** A frase da seção de ressalvas "Ω = 7 é a moda e a mediana… a posição na borda não indica atipicidade" (e "só Ω ≤ 6 ou Ω ≥ 9 rejeitaria") vale só na leitura A. Na leitura B, 7 é o máximo dos nulos (95% abaixo, 5% iguais, nenhum acima), a moda é 6 e só Ω ≤ 4 ou Ω ≥ 8 rejeitaria.
>   3. **Lições incompletas.** As "lições para os próximos pré-registros", no fim, omitem as duas decisões que mais pesaram: as duas leituras da ordem topológica e a convenção do limite (fechado ou aberto).
>   4. A AU6 reproduziu os números agregados dos nulos do autor (distribuição de Ω, intervalo e fração de R_b, fecho mediano) com `random.Random` e duas chamadas a `randrange`, e os da variante da AU4 com `sample` (Ω 7 em 71%, R_b [3,100; 3,862]); não conferiu nulo a nulo (não recebeu os nulos).
>
> **Nota de 02/12/2026: estado atual.** [SUPERADO em 10/12/2026 no estado da A4: ver a nota acima] O texto abaixo da linha é o registro de 28/11 a 01/12/2026 e fica como estava; os trechos superados estão marcados com [SUPERADO], sem apagar nada. Onde a nota e o texto abaixo divergirem, vale a nota.
>
> - **A pergunta RAM-06 está aberta**, não resolvida. [SUPERADO em 10/12/2026: a A4 está em V2, com 3 de 3; ver a nota de 10/12/2026] A afirmação A4 está em **V1**, em auditoria, com **2 de 3 votos cegos** válidos (AU3 e AU4, ambas com GPT, ambas "com ressalvas"). Falta uma terceira recomputação cega.
> - **A AU5 não conta como voto cego.** Ela completou os nulos (o número decisivo) depois de ver este resultado, na conta Gemini do autor; saiu do quórum na revisão geral de 01/12/2026. Por isso estão superadas, abaixo, as frases que falam em "três auditorias externas cegas", em "V2" e em pergunta "resolvida".
> - **"Resolvida", se a A4 chegar lá, quer dizer resolvida pelo critério pré-registrado**: estas duas medidas (Ω e R_b), esta raiz, esta regra de árvore e este nulo, que preserva os graus e uma ordem topológica fixa. Não resolve a questão científica geral (se o grafo de imports do Mathlib se ramifica como rios, árvores ou outro sistema), e "não" quer dizer "não detectado", não "igual".
>
> Limitações que valem para qualquer voto:
>
> - **Sensibilidade à ordem topológica.** O pré-registro admite duas leituras válidas da ordem fixa. Na leitura A (a usada no resultado), 0% dos nulos ficam abaixo do Ω real; na leitura B, 95%. A resposta pelo critério é "não" nas duas, mas a posição do Mathlib na distribuição nula vai de um extremo ao outro (seção "Sensibilidade à ordem topológica", abaixo). Se o resultado vale para nulos sem ordem fixa é a pergunta [RAM-11](../../entries/RAM-11.yaml), criada para isso.
> - **Poder estatístico não estimado.** Ω é discreto e o intervalo dos nulos é [7, 8]: só Ω ≤ 6 ou Ω ≥ 9 rejeitaria. [RESSALVA de 10/12/2026: na leitura A; na B o intervalo é [5, 7]; ver a nota de 10/12/2026] Não se mediu com que probabilidade o teste detectaria uma diferença real.
> - 100 nulos, uma raiz e uma regra de árvore (ressalvas abaixo).

---

**Resposta pelo critério pré-registrado: não.** Pelo critério pré-registrado, não foi detectada diferença em Ω ou em R_b entre a árvore BFS do Mathlib, para a raiz escolhida, e os grafos nulos que preservam os graus e uma ordem topológica fixa. Isso não demonstra equivalência entre os grafos nem ausência de organização no Mathlib: vale para estas duas medidas, esta raiz e esta regra de árvore. [SUPERADO em 01/12/2026; ver a nota no topo] Afirmação em **V2**, confirmada por três auditorias externas cegas, de duas famílias de modelos; a pergunta RAM-06 está **resolvida** neste escopo. O piloto usou procedimento simplificado: auditores convidados pelo autor, sem sorteio por drand nem commit-reveal formal.

- Método: [PREREGISTRO.md](PREREGISTRO.md), publicado antes do cálculo (commit `af7517d`).
- Código: [medir.py](medir.py). Para reproduzir: `python medir.py CAMINHO_DO_MATHLIB4`, com o Mathlib no commit `02a839bc624a28155c9f37ede1e7945c955633f4`.
- Grafo usado: [grafo.tsv](grafo.tsv), SHA-256 `2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713`.
- Números completos, incluindo os 100 nulos: [resultados.json](resultados.json).

## Números

Grafo: 8.742 arquivos e 23.949 arestas de import. Raiz `Mathlib.NumberTheory.LSeries.ZetaZeros`, cujo fecho tem 3.420 arquivos.

| Estatística | Mathlib | Intervalo de 97,5% dos 100 nulos | Nulos abaixo do real | Fora do intervalo? |
| --- | --- | --- | --- | --- |
| Ordem de Strahler Ω | 7 | 7 a 8 | 0% (63% iguais) | não |
| Razão de bifurcação R_b | 3,555 | 3,100 a 3,840 | 41% | não |

Segmentos por ordem no Mathlib (N_1 … N_7): 1.647, 372, 103, 26, 6, 2, 1. Regra de sensibilidade (árvore DFS): Ω = 7, R_b = 3,45.

## Sensibilidade à ordem topológica (achado da AU5, confirmado pelo autor)

O pré-registro admite duas ordens topológicas válidas. Todas as execuções acima usam a leitura A (Kahn com as dependências saindo primeiro). Pela leitura B (Kahn no grafo direto, depois invertido), reexecutada pelo autor em [sensibilidade/](sensibilidade/):

| | Leitura A | Leitura B |
| --- | --- | --- |
| Ω nos nulos | 7 (63%) ou 8 (37%) | 5 (11%), 6 (84%) ou 7 (5%) |
| Nulos abaixo do Ω real | 0% | 95% |
| Intervalo de R_b | 3,100 a 3,840 | 3,000 a 4,582 |
| Fecho mediano dos nulos | 5.687 | 1.090 |
| Resposta pelo critério | não | não |

A resposta é a mesma, mas a posição do Mathlib na distribuição nula muda de um extremo ao outro. O resultado vale para o nulo com ordem fixa; se ele generaliza para nulos sem ordem fixa é a pergunta [RAM-11](../../entries/RAM-11.yaml).

## Ressalvas (das auditorias)

- **Ω = 7 é o valor mais comum nos nulos.** Nenhum nulo ficou abaixo de 7, mas 63% empataram com o real (71% na AU4): 7 é a moda e a mediana da distribuição nula, então a posição na borda não indica atipicidade. Como Ω é discreto e o intervalo é [7, 8], só Ω ≤ 6 ou Ω ≥ 9 rejeitaria. [RESSALVA de 10/12/2026 (AU6): vale só na leitura A; na leitura B, 7 é o máximo dos nulos e a moda é 6; ver a nota no topo] Isso descreve a região de rejeição; o poder do teste não foi estimado.
- **Os fechos têm tamanhos diferentes.** A partir da mesma raiz, os nulos alcançam em mediana 5.687 arquivos, cerca de 66% a mais que os 3.420 do Mathlib. As trocas preservam os graus, mas não o que a raiz alcança. Era uma observação exploratória, fora do critério pré-registrado. **A AU5 mostrou que ela não indica localidade**: o contraste inverte de sinal com a outra leitura da ordem topológica (abaixo). Registrada como beco sem saída em RAM-07.
- **Mistura do nulo.** Com 10 × arestas tentativas e cerca de 19% de aceitação, ~12,5% das arestas originais continuam no lugar. Isso pode aproximar os nulos do grafo real, mas o tamanho desse efeito não foi medido (falta uma análise de convergência).
- **O nulo tem uma restrição a mais.** Além dos graus, ele preserva uma ordem topológica fixa; a interpretação vale para esse nulo, não para qualquer grafo aleatório.
- **100 nulos** limitam a precisão dos percentis extremos.
- Vale para uma raiz e uma regra de árvore.

## Desvios do pré-registro

1. **Bug de leitura corrigido.** A primeira execução encerrava a leitura do cabeçalho em linhas como `module -- shake: keep-all`, quando o pré-registro manda ignorar comentários. Com isso, 140 arquivos perdiam todos os imports, 733 arestas no total. O auditor encontrou o bug; a versão corrigida está publicada, e a resposta ("não") é a mesma nas duas execuções. Números da execução com o bug: 23.216 arestas, fecho de 3.314, R_b = 3,555, intervalo de R_b de 3,084 a 3,852.
2. O pré-registro não fixava a forma do sorteio. O código usa o `random` do Python com as sementes pré-registradas e sorteia as duas arestas com duas chamadas a `randrange`. A AU2 usou numpy; a AU3 e a AU4 usaram `random`, com outras formas de sorteio. Todas chegaram à mesma resposta, com nulos diferentes.

## Origem das diferenças nos nulos: identificada

Trocando apenas `rng.randrange` (duas chamadas) por `rng.sample(range(m), 2)` em `medir.py`, os 100 nulos ficam **idênticos, um a um**, aos da AU4 (Ω, R_b, fecho e número de trocas aceitas). A diferença entre os nulos do autor e os da AU4 vem só da função de sorteio, não de erro de nenhum dos lados. Com essa troca, o intervalo de R_b é [3,100; 3,862] e a resposta continua "não".

## Auditorias

| id | Operada por | Modelo | Veredito | Conta para o quórum? |
| --- | --- | --- | --- | --- |
| AU2 | o autor | Claude Opus 5.5 | com ressalvas | não (operada pelo autor) |
| AU3 | Clara Garcia, amiga do autor | GPT-6.2 (OpenAI) | com ressalvas | sim |
| AU4 | Guilherme Cavalini, amigo do autor | GPT-6 (OpenAI) | com ressalvas | sim |
| AU5 | pessoa próxima do autor, sem conhecimento do projeto, na conta Gemini do autor | Gemini (Google) | com ressalvas | sim, com ressalva de procedimento [SUPERADO: não conta como voto cego desde 01/12/2026] |

Detalhes em [AUDITORIA.md](AUDITORIA.md) (AU2), [AUDITORIA-AU3.md](AUDITORIA-AU3.md) e na pasta [AU4/](AU4/) (memorando, código, os 100 nulos e as respostas). As três recomputaram tudo com código próprio, a partir só do pré-registro, antes de ver este resultado. O código da AU4 foi executado de novo pelo autor e reproduziu exatamente os números relatados.

Detalhes da AU5 em [AU5/AUDITORIA-AU5.md](AU5/AUDITORIA-AU5.md). A AU5 concluiu os nulos depois de ver este resultado, mas com escolhas de implementação fixadas antes, e reproduziu exatamente a distribuição nula do autor; o voto foi aceito por isso [SUPERADO em 01/12/2026: não é mais aceito como cego]. [SUPERADO em 01/12/2026: a AU5 saiu do quórum e a A4 voltou a V1, com 2 de 3; ver a nota no topo] Com AU3, AU4 e AU5 confirmando, de duas famílias de modelos, a afirmação está em V2.

## Lições para os próximos pré-registros

A AU3 e a AU4 apontaram que o pré-registro não fixava a ordem inicial das arestas, a forma do sorteio, a indexação das sementes nem o método de percentil. Isso deixou os nulos reproduzíveis só em distribuição, não número a número, e a forma do sorteio acabou sendo a causa de toda a diferença. Os próximos pré-registros devem fixar esses detalhes, inclusive a chamada exata ao gerador (por exemplo, `rng.sample(range(m), 2)`). [RESSALVA de 10/12/2026 (AU6): faltam nesta lista as duas que mais pesaram: qual leitura da ordem topológica e se o limite do intervalo conta como dentro; ver a nota no topo]

# RAM-08: conta de viabilidade (07/12/2026)

Feita **antes de baixar qualquer dado**, como pede a lição da RAM-10. Usa só números já publicados no repositório (RAM-06, RAM-11) e na literatura (LITERATURA.md). Os números do grafo de declarações vêm de Li et al. 2026, lidos por resumo (dois leitores, nenhum de texto integral). Revisada depois da auditoria cega (ver o fim).

## Conclusão

**Beco sem saída na forma escrita, na leitura de uma raiz com bootstrap só dos nulos; e o ramo 1 do critério puxa para "sim" em qualquer leitura.** O critério de resolução da entrada leva, provavelmente (probabilidade não estimada), a um "sim" que vem do desenho do teste e do tamanho dos grafos, não da estrutura do Mathlib, ou a uma conta que não se define. Não vale baixar dados nem rodar nulos com esse critério. Abaixo, a conta e o que seria preciso para retomar.

## 1. Quantas unidades independentes existem

- O critério não fala de raiz, árvore nem BFS, nem diz o que o bootstrap reamostra. **Na leitura que segue o padrão da RAM-06** (uma raiz, uma árvore BFS por grafo), há **uma unidade por nível**: um Mathlib, um commit, uma árvore. A comparação entre os níveis tem n = 1 de cada lado, e a única variação medida é a dos **nulos** de cada grafo, que diz quão típico cada grafo é contra o seu nulo, não quão incerta é a diferença entre os níveis.
- Há uma leitura fiel ao texto e mais informativa para o ramo 2: bootstrap sobre **muitas raízes emparelhadas** (cada módulo contra as declarações dele). Ela incorpora a variação do lado real, mas os fechos das raízes se sobrepõem, a regra de agregação no nível de declarações não está definida, e ela não salva o ramo 1 (seção 3b). Está no item 3 de "retomar".
- Raiz: no grafo de arquivos é um módulo; no de declarações não há uma declaração correspondente fixada (o módulo ZetaZeros tem várias).

## 2. Que precisão isso dá (leitura de uma raiz)

Escore z = (valor real − média dos nulos) / desvio-padrão dos nulos. Com os 100 nulos da RAM-06 (leitura A da ordem topológica, a pré-registrada), reamostrando os nulos 4.000 vezes (o auditor refez com outra semente e obteve o mesmo até a segunda casa):

| Medida | z do grafo de arquivos | IC 95% bootstrap (só nulos) | semi-largura |
|---|---|---|---|
| Ω | −0,76 | −0,92 a −0,62 | 0,15 |
| R_b | 0,28 | 0,10 a 0,48 | 0,19 |

Com dois grafos, a semi-largura do IC da diferença de z fica perto de √2 × 0,15 ≈ 0,21 a √2 × 0,19 ≈ 0,27, **se** o grafo de declarações tiver dispersão parecida. **E ela é um parâmetro escolhido pelo analista:** cai com √(número de nulos). Com 1.000 nulos ficaria perto de 0,07. Qualquer diferença de posição não nula vira "significativa" com nulos suficientes; o critério não fixa o número de nulos nem uma margem.

**Quanto a escolha do nulo, sozinha, move o z do mesmo grafo** (RAM-06, pasta sensibilidade):

| Nulo (mesmo grafo de arquivos, mesmo Ω real = 7) | Ω nos nulos | z de Ω |
|---|---|---|
| Leitura A da ordem topológica (pré-registrada) | 7 (63%), 8 (37%) | −0,76 |
| Leitura B (Kahn no grafo direto, invertido) | 5 (11%), 6 (84%), 7 (5%) | +2,67 |

O z da leitura B sai das contagens exatas de 100 nulos em analises/RAM-06/RESULTADO.md, porque resultados_kahn_B.json não guarda a lista de nulos. As duas leituras são válidas pelo pré-registro da RAM-06. **A troca muda o z em ~3,4, de 11 a 17 vezes a resolução do teste.** Isso é um problema de validade (o z depende da construção do nulo); não prova sozinho que o IC excluiria zero com o nulo fixado.

## 3. Que desfechos são possíveis

**(a) Ω sem variação no nulo do grafo de declarações (hipótese).** Ω é inteiro; no grafo de arquivos o nulo já só tem 2 ou 3 valores. Se o fecho de uma declaração tiver dezenas de milhares de nós (hipótese: o tamanho não foi medido) e Ω se concentrar como em árvores aleatórias grandes (log₄ n ± O(1); a BFS num grafo com nós de grau enorme, como instâncias, foge desse modelo), quase todos os nulos dariam o mesmo Ω. Aí o desvio-padrão é ~0, o z não se define ou explode, e o intervalo de 95% é um ponto. **Probabilidade não estimada; plausível.**

**(b) Ramo 1: "um grafo cai fora do intervalo do seu nulo e o outro dentro".** O de arquivos está dentro (RAM-06, A4, ainda não resolvida, num commit diferente do de Li et al.; o auditor conferiu que continua dentro com intervalo de 95%, além dos 97,5% usados). Então o ramo 1 dá "sim" ⇔ o grafo de declarações cai fora do seu nulo. Isso compara significâncias de dois testes, não os grafos (Gelman e Stern 2006, [segunda mão]). Com ~41 vezes mais nós e ~360 vezes mais arestas, o teste no grafo de declarações tem outro poder, e "cair fora" pode vir só do tamanho. **Este ramo, sozinho, basta para puxar para "sim" em qualquer leitura do ramo 2.**

**(c) Ramo 2: IC bootstrap da diferença de z exclui zero.** Com resolução que o analista escolhe pelo número de nulos (seção 2) e com o z dependente da construção do nulo, **"sim" é o desfecho provável** (probabilidade não estimada).

**(d) "Não"** exige que nenhum ramo dispare: os dois grafos do mesmo lado do seu nulo (os dois dentro ou os dois fora) **e** |Δz| abaixo da resolução, em Ω e em R_b. Com (a)–(c), improvável, e só para uma raiz e uma extração.

O desfecho mais provável não é "inconclusivo", como na RAM-10, mas o espelho dele: **um "sim" que o teste tenderia a dar a quase qualquer par de grafos de tamanhos tão diferentes.** Não informaria sobre a pergunta e seria fácil de atacar quando o projeto for aberto.

## 4. Outros obstáculos (não decisivos sozinhos)

- **O grafo de declarações não é único.** 74% das arestas de Li et al. são sintetizadas pelo compilador; Aksenov et al., com outra extração (núcleo do Lean incluído), chegam a profundidade ~300 contra 84 camadas. Ω e R_b de uma árvore BFS mudam com essas escolhas.
- **Aciclicidade:** obstáculo pequeno. Li et al. descrevem o grafo deles como acíclico; os ~60 pares em ciclo de Aksenov et al. vêm de recursão `unsafe`.
- **Custo.** O nulo da RAM-06 fez 10 × m tentativas de troca; com m = 8.436.366, são ~8,4 × 10⁷ por nulo e ~8,4 × 10⁹ para 100 nulos, ~352 vezes a RAM-06 (46 s). Escalado linearmente, ~4,5 h em Python, o que é otimista: ignora a memória (vários GB para 8,4 milhões de arestas em Python), a BFS e o Strahler em fechos maiores e o limite de 6 h por tarefa do Actions; e 10 × m pode não bastar para misturar (a RAM-11 exigiu diagnóstico de mistura). Caberia com código compilado e várias tarefas; **não é o impedimento principal**.
- **Mesmo commit.** Os dados prontos de Li et al. estão no 534cf0b; a RAM-06 está no 02a839bc. E o grafo de módulos publicado no conjunto de dados (7.564 nós, 20.881 arestas, segundo o auditor) não bate com o do artigo (7.563, 23.570).

## 5. O que seria preciso para retomar

1. **Fixar as duas definições** que a nota de estado e esta conta pedem, separadamente: (a) que arestas entram no grafo de declarações (explícitas, sintetizadas, enunciado, prova; núcleo do Lean ou não; ciclos `unsafe`); (b) a "espessura" de um lema, como peso do nó (linhas, número de lemas abaixo dele ou número de usos). Pré-registrar a escolha e uma de sensibilidade.
2. **Emendar o critério de resolução da entrada** (decisão a registrar na entrada, não só na análise): trocar a comparação de significâncias por uma estimativa com margem de equivalência escrita antes, por exemplo a diferença das posições (percentis) dos dois grafos nos seus nulos, com uma medida que não cresça com o tamanho (R_b, não Ω cru), e com o número de nulos fixado.
3. **Ter réplicas.** Muitas raízes emparelhadas (cada módulo contra as declarações dele), com uma regra de agregação da raiz no nível de declarações (por exemplo, a união dos fechos das declarações do módulo) e um desenho com blocos quase independentes (por exemplo, raízes em pastas de topo diferentes, umas 30); refazer esta conta de precisão com esse n.
4. **Fixar o nulo** de um jeito que não dependa da leitura da ordem topológica, ou exigir a mesma resposta nas leituras A e B e sem ordem fixa; fixar antes o número de nulos e o diagnóstico de mistura. Ver Goñi et al., arXiv:1006.2307 (nulos para grafos acíclicos), ainda não lido.
5. **Conferir os dados:** Li et al. no texto integral; o conjunto MathlibGraph (cópia canônica, licença, partições de arestas) e a divergência do grafo de módulos (20.881 contra 23.570 arestas); se o grafo de arquivos refeito com o parser da RAM-06 no commit 534cf0b bate com algum dos dois.
6. **Nova conta de viabilidade e auditoria cega** antes de qualquer download.

## Auditoria cega (07/12/2026)

Agente sem contexto, que não sabia quem fez nem como. **Aprovado com ressalvas, nada bloqueante.** Refez em python3 todos os números (z, IC bootstrap, z da leitura B, razões de tamanho, custo) e conferiu. Ressalvas aplicadas nesta versão: a conclusão vale para a leitura de uma raiz com bootstrap só dos nulos, e o ramo 1 é o argumento que vale em qualquer leitura (R1); "por construção" e "quase sempre" rebaixados para "provável, não estimado", e acrescentado que a resolução cai com o número de nulos (R2); o item (d) lia o critério errado (R3); o tamanho do fecho de declarações é hipótese (R4); "espessura" separada da escolha de arestas (R5); itens novos em "retomar": divergência do grafo de módulos, agregação da raiz, número de nulos e mistura, emenda do critério (R6); razão de arestas 357,9 (antes "~350"); origem do z da leitura B; custo dito otimista.

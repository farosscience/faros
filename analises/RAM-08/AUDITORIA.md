# RAM-08: auditoria cega de LITERATURA.md e VIABILIDADE.md (07/12/2026)

Auditor: agente sem contexto (Claude), que recebeu só o repositório e a tarefa, sem saber quem fez os arquivos nem como. Abriu as fontes por conta própria (por resumo da ferramenta de leitura) e refez as contas em python3. Não votou: é a revisão interna exigida antes de levar a análise ao autor, não uma auditoria externa do protocolo.

**Veredito: aprovado com ressalvas, nada bloqueante.** As ressalvas foram aplicadas na versão commitada dos dois arquivos (marcas "[... pela auditoria]" em LITERATURA.md; seção "Auditoria cega" no fim de cada arquivo). O relatório abaixo é o integral, com os números de linha referentes à primeira versão.

---

## Auditoria cega: RAM-08 (LITERATURA.md e VIABILIDADE.md)

**Veredito: aprovado com ressalvas.** Nenhum ponto é bloqueante. A conclusão principal se sustenta: com o critério como está escrito, o resultado tende a "sim" por motivos que não dizem nada sobre o Mathlib, e não vale baixar dados. Mas três afirmações estão fortes demais ("por construção", "quase sempre", "uma árvore por grafo, pelo critério"), há uma leitura errada do próprio critério no item (d), e falta registrar uma divergência no conjunto de dados de Li et al.

### 1. Fontes (abri arXiv abs e HTML das duas, e o cartão do Hugging Face)

**Li et al. 2026, arXiv:2604.24797v2.** Li o HTML inteiro, em três blocos, por resumo do leitor de páginas.

O que confere:
- Autores Li, Peng, Severini e Shafto; v2 de 04/05/2026.
- Commit 534cf0b, de 02/02/2026.
- 308.129 declarações e 8.436.366 arestas (def. B.2.1).
- 317.655 nós em outro trecho ("Methodology"), sem conciliação com 308.129. Confirmado.
- 74,2% de arestas sintetizadas: 6.257.832 sintetizadas e 2.178.534 explícitas.
- Partição 8,1% só enunciado, 43,9% só prova, 48,0% os dois.
- Grafo de módulos: 7.563 nós e 23.570 arestas. A redução transitiva tira 4.122 arestas (17,5%) e deixa 19.448.
- O grafo de módulos foi extraído com importGraph e está "depois do shake".
- 9,6% das arestas ficam dentro de um módulo; a mediana do uso do import é 1,6%.
- Modularidade 0,48 (declarações) e 0,27 (namespaces).
- lean4 v4.28.0-rc1: está no cartão de dados, não no artigo.
- Strahler, Horton e razão de bifurcação não aparecem no texto inteiro, incluindo o trecho final que o autor não leu.

O que não confere ou está impreciso:
- **LITERATURA l.31: o "153, 154 e 161" não é uma contradição do artigo.** 153 é a profundidade em arestas (C.1.3); 154 é o número de camadas topológicas (um caminho de 153 arestas passa por 154 camadas); 161 é o caminho crítico do grafo de build. Para as declarações, o artigo diz "a DAG with 84 topological layers" (camadas, não arestas).
- **l.33: o artigo cita, sim, um "random null model preserving the degree sequence"** (Def. A.2.3), mas é só o termo k_i·k_j/2m da modularidade, em grafo não dirigido, não um teste nulo de ramificação.
- **l.29: a atribuição das ferramentas está trocada em parte.** As arestas vêm do jixia; o lean-training-data dá os metadados.
- **l.43 e VIABILIDADE l.50: Li et al. dizem que o grafo de declarações deles é um DAG.** Em Aksenov et al., os ~60 pares em ciclo vêm todos de "unsafe recursion". A aciclicidade é um obstáculo menor do que o texto sugere.
- **Achado novo.** O endereço MathNetwork/MathlibGraph leva hoje a CloK-Lab/MathlibGraph. O cartão diz: licença Apache-2.0, commit 534cf0b, Lean v4.28.0-rc1; declarações 308.129 nós e 8.436.366 arestas; **módulos 7.564 nós e 20.881 arestas, contra 7.563 e 23.570 no artigo.** As arestas de declarações têm as marcas `is_explicit`/`is_simplifier`; as de módulos, `is_exported`. O cartão foi lido por resumo; a confirmar.

**Aksenov et al. 2026, arXiv:2603.20396.** Tudo confere: autores, data 20/03/2026, commit d167cc6dc962ab340507362ea2f4bcfcff44f01b (17/10/2025), 463.719 → 463.661 vértices, ~60 pares colapsados, núcleo do Lean e nó `Sort` incluídos, profundidade "approximately 300", ~1 bit por nível. Sem Strahler, Horton nem comparação com arquivos. Falta a nuance "unsafe recursion".

**Fontes de segunda mão e trechos.** Os identificadores arXiv de Yamamoto, Kovchegov–Zaliapin e Arenas et al. batem com títulos reais (buscador). Gelman e Stern 2006, The American Statistician 60:328–331: referência bate, página não aberta. arXiv:2610.36776 (Park) mede só profundidade e "bulk", sem Strahler.

**Busca de trabalho anterior (5 consultas).** Ninguém calcula Strahler ou Horton em grafos do Mathlib, de outra biblioteca formal ou de software, nem compara declarações com arquivos. "Pergunta não respondida" se mantém. Para "retomar", só vistos no buscador: Goñi et al., arXiv:1006.2307 (nulos para DAGs); "The Hourglass Effect in Hierarchical Dependency Networks", arXiv:1605.05025.

### 2. Contas (refeitas em python3 a partir dos JSON)

- z de Ω, leitura A: −0,766 (ddof 0) ou −0,763 (ddof 1). IC bootstrap (4.000 reamostras): −0,94 a −0,61, semi-largura 0,17. O texto dá −0,92 a −0,62 e 0,15; diferença de semente. Confere.
- z de R_b: 0,283; IC 0,10 a 0,47; semi-largura 0,19. Confere.
- Semi-largura da diferença: √2·0,15 = 0,21; √2·0,19 = 0,27. Confere.
- z de Ω na leitura B: +2,67. Confere. Ressalva: `resultados_kahn_B.json` não traz a lista de nulos; o z sai das proporções 11/84/5 em RESULTADO.md. Dizer isso.
- Diferença entre leituras: 3,43; de 11 a 17 vezes a resolução. Confere.
- Razões de tamanho: 40,7 confere; 8.436.366/23.570 = 357,9 ("~360", não "~350").
- Custo: 8,44 × 10⁷ tentativas por nulo, 8,44 × 10⁹ para 100; razão 352; ~4,5 h escalando os 45,7 s. Confere, mas é otimista (memória, limite de 6 h do Actions, BFS e Strahler em fechos maiores).
- Ramo 1 com intervalo de 95% (a RAM-06 usou 97,5%): Ω [7, 8], R_b [3,109; 3,830]; o real continua dentro.

### 3. Raciocínio

O argumento central se sustenta, sobretudo pelo ramo 1: comparar "fora contra dentro" é comparar significâncias de dois testes com poder muito diferente; esse ramo sozinho basta para dar "sim", qualquer que seja a leitura do ramo 2.

- **R1:** "pelo critério, uma árvore por grafo" não tem base no texto, que não fala de raiz, árvore, BFS nem do que o bootstrap reamostra. Há uma leitura fiel e mais informativa (bootstrap sobre muitas raízes emparelhadas). Trocar a conclusão por "beco sem saída na leitura de uma raiz com bootstrap só dos nulos; o ramo 1 enviesa para 'sim' em qualquer leitura".
- **R2:** "sim por construção" e "quase sempre" sem estimativa. A sensibilidade de 3,4 é problema de validade, não prova que o IC exclui zero com o nulo fixado. Argumento mais forte não escrito: a semi-largura cai com √(número de nulos); com 1.000 nulos, ~0,07. Rebaixar para "provável, não estimado".
- **R3:** o item (d) lê o critério errado: "não" exige os dois do mesmo lado (dentro ou fora) e |Δz| pequeno.
- **R4:** "árvore com dezenas de milhares de nós" é hipótese; concentração log₄ n ± O(1) plausível, mas a BFS num DAG com nós de grau enorme foge desse modelo.
- **R5:** a "espessura" da nota de estado é um peso do nó (linhas, lemas abaixo, usos), não uma escolha de arestas. Separar.
- **R6:** faltam em "retomar": (a) a divergência do grafo de módulos no conjunto de dados, e se o grafo refeito com o parser da RAM-06 no 534cf0b bate com algum; (b) regra de agregação da raiz no nível de declarações; (c) número de nulos e diagnóstico de mistura fixados antes; (d) emenda formal do critério da entrada.
- **R7:** "vai de 0% para 95%" junta o caso sem ordem fixa, que na RAM-11 dá 61–70%; separar as três situações.

### 4. Honestidade das marcas

Corretas e conservadoras em geral. Ressalvas: "cruzados entre dois resumos independentes" não é verificável (dizer quais números); os "~26 mil caracteres" não lidos são do PDF, o HTML tem ~257 mil; com esta auditoria, os números de Li e Aksenov passam a ter dois leitores por resumo, nenhum de texto integral.

Fontes consultadas pelo auditor: https://arxiv.org/abs/2604.24797, https://arxiv.org/html/2604.24797v2, https://arxiv.org/abs/2603.20396, https://arxiv.org/html/2603.20396v1, https://huggingface.co/datasets/MathNetwork/MathlibGraph (leva a CloK-Lab/MathlibGraph), https://arxiv.org/abs/2610.36776. Nada foi editado nem baixado.

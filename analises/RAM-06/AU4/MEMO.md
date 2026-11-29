# RAM-06 · T2 — Memo de auditoria independente

**Data:** 28 de novembro de 2026  
**Objeto:** reprodução e revisão do resultado científico sobre a ordem de Strahler e a razão de bifurcação de Horton na árvore de imports do Mathlib.  
**Operador:** Guilherme Cavalini, amigo do autor (nome publicado com autorização).  
**Modelo responsável pela consolidação e reexecução:** ChatGPT (GPT-6.2).  
**Veredito:** **COM RESSALVAS** — resposta operacional pré-registrada **“não”**, reproduzida.

## 1. Conclusão executiva

A afirmação auditada é: “Com o método pré-registrado, o Mathlib não difere dos nulos que preservam graus em Ω nem em R_b (resposta: não).”

A auditoria confirma a **resposta operacional**. Todos os números publicados sobre o grafo real foram reproduzidos, à precisão informada pelo autor. Os 100 grafos nulos da auditoria apresentam diferenças em relação aos números publicados pelo autor, mas ambos os intervalos empíricos contêm os valores reais, de modo que a regra pré-registrada determina a mesma resposta: **não**.

O resultado não demonstra equivalência estrutural entre o Mathlib e grafos aleatórios. Sustenta somente a ausência de diferença detectada nas duas estatísticas, para a raiz, a árvore BFS e o modelo nulo especificados. As diferenças entre as amostras nulas, a interpretação da posição de Ω, a mistura das trocas e a generalização relativa à localidade exigem ressalvas.

## 2. Escopo, fontes e rastreabilidade

A auditoria original foi apresentada em resposta ao pré-registro e ao TSV, antes de o resultado do autor ser fornecido. Na presente consolidação, já com o resultado do autor conhecido, foi feita uma **nova execução** a partir do TSV e das escolhas de implementação anteriormente declaradas. Esta última não constitui uma segunda auditoria cega; constitui uma reexecução verificável da anterior. Não houve acesso à internet nem ao código-fonte do Mathlib.

| Fonte fornecida | Uso |
| --- | --- |
| `1-PREREGISTRO.md` | Método e regra de decisão; fonte normativa. |
| `2-grafo(1).tsv` | Dados de entrada; cada linha representa A → B, onde A importa B. |
| `3-RESULTADO.md` | Valores e interpretações publicados pelo autor; base de comparação. |

O autor identifica o Mathlib no commit `02a839bc624a28155c9f37ede1e7945c955633f4` e o pré-registro no commit `af7517d`. Esses identificadores e a cronologia são alegações documentais: não foram verificados no repositório. Conforme a instrução recebida, a etapa de extração dos imports do código Lean não foi reproduzida.

**SHA-256 calculado:** `2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713` — **confere**.

**Integridade:** 8.742 vértices presentes nas arestas; 23.949 arestas; sem duplicatas ou laços. A ordem topológica abrangeu todos os vértices, confirmando que o grafo fornecido é acíclico. Arquivos isolados não aparecem no TSV e não afetam as árvores da raiz ou as trocas.

## 3. Método executado e leituras operacionais

- **Raiz:** `Mathlib.NumberTheory.LSeries.ZetaZeros`.
- **BFS:** seguir A → B; expandir cada nível inteiro, ordenando lexicograficamente os pais da fronteira e os filhos. A primeira descoberta de um nó fixa o pai de menor nome entre os candidatos de profundidade mínima.
- **DFS:** visitar filhos em ordem lexicográfica; o primeiro pai que visita o nó é mantido. A DFS é análise de sensibilidade, sem efeito na decisão.
- **Strahler:** folhas recebem ordem 1; um nó recebe a maior ordem dos filhos, acrescida de 1 quando pelo menos dois filhos têm essa ordem máxima. Ω é a ordem da raiz.
- **Segmentos:** N_k conta nós de ordem k com pai de ordem maior que k, acrescentando a raiz à sua ordem. O fecho inclui a raiz.
- **Razão de bifurcação:** R_b = exp(−b), sendo b a inclinação da regressão de mínimos quadrados, com intercepto e sem ponderação, de ln(N_k) sobre k = 1,…,Ω.
- **Ordem topológica:** Kahn sobre a orientação invertida, com desempate lexicográfico global entre os nós disponíveis, garantindo que B anteceda A para toda aresta A → B. A mesma ordem é usada nos 100 nulos.
- **Modelo nulo:** cada nulo começa novamente no grafo original, com a lista inicial de arestas ordenada lexicograficamente. São sorteados dois índices distintos por `random.Random(seed).sample(range(m), 2)`; as novas arestas substituem as antigas nas mesmas posições. A semente é `20261128 + i`, com i = 0,…,99. Rejeitam-se pares de mesma origem ou mesmo destino (sem alteração), laços, duplicatas e violações da ordem topológica. Todas as rejeições contam como tentativas.
- **Esforço:** 239.490 tentativas por nulo (10 × 23.949); 23.949.000 tentativas no total. Não se reduziu a quantidade prescrita.
- **Percentis:** interpolação linear na posição h = (n − 1)p, para p = 0,0125 e 0,9875; intervalos fechados. A posição do valor real é calculada pela fração estritamente abaixo dele.

O gerador usado é o Mersenne Twister (MT19937) da biblioteca padrão do Python. A nova execução utilizou Python **3.13.5**, enquanto a resposta anterior havia registrado Python 3.12.14. Os resultados publicados anteriormente foram reproduzidos à precisão indicada. O pré-registro não fixa todos os detalhes operacionais do sorteio, a indexação inicial das sementes ou a interpolação de percentis; as escolhas acima explicitam a implementação desta auditoria.

## 4. Comparação numérica: autor × auditoria

Os valores da coluna Auditoria foram obtidos novamente na presente execução. Valores aproximados do autor são preservados como publicados; diferenças de arredondamento não são tratadas como erros.

| Métrica | Autor | Auditoria | Comparação / classificação |
| --- | ---: | ---: | --- |
| Vértices presentes no grafo | 8.742 | 8.742 | Idêntico |
| Arestas | 23.949 | 23.949 | Idêntico |
| Fecho BFS real | 3.420 | 3.420 | Idêntico |
| BFS: Ω | 7 | 7 | Idêntico |
| BFS: N₁ | 1.647 | 1.647 | Idêntico |
| BFS: N₂ | 372 | 372 | Idêntico |
| BFS: N₃ | 103 | 103 | Idêntico |
| BFS: N₄ | 26 | 26 | Idêntico |
| BFS: N₅ | 6 | 6 | Idêntico |
| BFS: N₆ | 2 | 2 | Idêntico |
| BFS: N₇ | 1 | 1 | Idêntico |
| BFS: R_b | 3,555 | 3,5550829449 | Arredondamento |
| DFS: Ω | 7 | 7 | Idêntico |
| DFS: R_b | 3,45 | 3,4499591457 | Arredondamento |
| Quantidade de nulos | 100 | 100 | Idêntico |
| Tentativas por nulo | 10 × arestas | 239.490 | Idêntico ao método declarado |
| Intervalo empírico de 97,5% de Ω | [7; 8] | [7; 8] | Idêntico |
| Ω nulo abaixo do real | 0% | 0% | Idêntico |
| Ω nulo igual ao real | 63% | 71% | +8 p.p. na auditoria |
| Ω nulo acima do real | 37% | 29% | −8 p.p. na auditoria |
| Intervalo empírico de 97,5% de R_b | [3,100; 3,840] | [3,1003636012; 3,8617472411] | Limite inferior coincide por arredondamento; superior +0,0217472411 em relação ao publicado |
| R_b nulo abaixo do real | 41% | 31% | −10 p.p. na auditoria |
| Fecho nulo mediano | 5.687 | 5.667,5 | −19,5 arquivos na auditoria |
| Aumento do fecho mediano sobre o real | ~66% | 65,716374% | Aproximação compatível; cálculo a partir da mediana do autor: 66,286550% |
| Aceitação média das trocas | ~19% | 18,78448369% | Aproximação compatível |
| Arestas originais presentes ao final | ~12,5% | 12,48369452% | Aproximação compatível, como sobreposição de conjuntos |
| Resposta pela regra pré-registrada | Não | Não | Idêntico |

Resultados complementares da auditoria: DFS N₁…N₇ = [1587, 295, 79, 18, 6, 2, 1]; fecho DFS = 3.420. Os fechos dos nulos variaram de **4.456 a 5.839**; todos os 100 excederam o fecho real. Foram aceitas **4.498.696** trocas em 23.949.000 tentativas. Na nova execução, 69 nulos tiveram R_b acima do real e nenhum teve R_b exatamente igual.

## 5. Explicação das diferenças

A divergência dos resultados dos nulos não pode ser atribuída especificamente a erro do autor ou do auditor com as evidências disponíveis. A classificação mais defensável é **ambiguidade de implementação do pré-registro, com diferentes realizações pseudoaleatórias; causa específica não identificada**. A mesma implementação com as mesmas sementes reproduziu os resultados da auditoria; não se trata de flutuação espontânea entre reexecuções determinísticas idênticas.

O autor relata uso de `random` do Python e menciona um auditor que utilizou NumPy. A presente auditoria também usa `random` do Python, portanto a distinção Python versus NumPy não explica nossas divergências. Essa passagem pode referir-se a outro auditor, cujo material não foi disponibilizado.

Mesmo com as mesmas sementes e o mesmo gerador, uma ordem diferente das arestas, outra função de sorteio ou uma ordem topológica efetivamente distinta pode produzir outras cadeias de trocas. É necessário examinar `medir.py` e `resultados.json` do autor para identificar a origem. A interpolação de percentis, isoladamente, não explica as diferenças nas frações de nulos abaixo/iguais/acima. A simples mudança de índices i = 0,…,99 para i = 1,…,100, mantendo todo o restante idêntico, substituiria um nulo e poderia alterar essas frações em no máximo 1 p.p., insuficiente para explicar as diferenças observadas de 8 e 10 p.p.

O autor relata um bug anterior no parser: 140 arquivos afetados, perda de 733 arestas, total de 23.216 arestas, fecho de 3.314, R_b = 3,555 e intervalo [3,084; 3,852], com resposta “não”. A identidade 23.216 + 733 = 23.949 é consistente. Não é possível reproduzir as demais informações históricas sem o grafo anterior e o código correspondente. Corrigir a implementação para cumprir o método anteriormente fixado não constitui, por si só, alteração indevida do método. Trata-se de erro de extração declarado pelo autor, não demonstrado de forma independente nesta auditoria.

## 6. Aplicação da regra de decisão

O pré-registro determina a resposta “sim, difere” se pelo menos uma estatística real estiver fora de seu intervalo empírico de 97,5% (percentis 1,25 e 98,75; correção de Bonferroni declarada no método). Caso contrário, a resposta é “não”.

| Estatística | Real | Intervalo da auditoria | Fora? |
| --- | ---: | --- | --- |
| Ω | 7 | [7; 8] | Não |
| R_b | 3,5550829449 | [3,1003636012; 3,8617472411] | Não |

**Resposta pelo critério: “não”.** O resultado de sensibilidade DFS também foi reproduzido, mas não participa dessa regra. O fecho é uma estatística descritiva adicional e igualmente não participa da decisão.

## 7. Erros, exageros e limites interpretativos

1. **Ausência de rejeição não prova equivalência.** A formulação “não se distingue” deve ficar condicionada ao procedimento e às duas estatísticas. O nulo preserva graus de entrada e saída e respeita uma ordem topológica fixa; não representa todos os grafos aleatórios que preservam graus, sem outras restrições. A auditoria não sustenta uma afirmação de equivalência estrutural do Mathlib.
2. **Ω na borda inferior não implica atipicidade.** O mínimo observado dos nulos é 7, mas 7 também é a moda e a mediana — 63% dos nulos do autor e 71% dos da auditoria empatam com o real. A contagem de 0% abaixo exclui os empates. “Dentro do intervalo” não implica tipicidade em geral, mas a posição na borda, neste caso, não é evidência suficiente de atipicidade.
3. **Baixo poder estatístico não foi demonstrado.** Com o intervalo observado [7; 8], Ω ≤ 6 ou Ω ≥ 9 acarretaria rejeição pelo critério de Ω isolado. Isso descreve a região de rejeição, não a probabilidade de detectar alternativas. Quantificar poder exige hipóteses alternativas definidas e avaliação da sensibilidade sob elas. O número limitado de valores de Ω é uma preocupação legítima, não uma estimativa de poder.
4. **Sobreposição final não prova mistura insuficiente ou viés em direção ao real.** A auditoria reproduz cerca de 12,5% de arestas originais presentes no grafo final. Restrições de graus e da ordem topológica podem produzir sobreposição mesmo após convergência; uma aresta final pode ter sido removida e posteriormente recriada. Não há diagnóstico de convergência que sustente a direção ou magnitude de um suposto viés em Ω e R_b.
5. **“O Mathlib é mais local que o acaso” extrapola o resultado.** Para esta raiz, sob o modelo nulo especificado, os fechos dos 100 nulos foram maiores que o real; a mediana foi 65,716% superior. Trata-se de um achado descritivo relevante e uma hipótese para RAM-07, mas não estabelece localidade para todo o Mathlib, outras raízes ou outros modelos nulos. Tampouco modifica a resposta de RAM-06. Uma avaliação confirmatória dessa hipótese deve fixar métrica, raízes, modelo nulo e regra de decisão antes de novos cálculos.
6. **Reprodução exata dos nulos do autor não demonstrada.** Os números de referência do grafo real e a resposta final coincidem; as distribuições nulas não coincidem integralmente. Não se pode classificar a discrepância como mera aleatoriedade sem identificar as escolhas determinísticas de implementação.

## 8. Verificações, limitações e próximos passos científicos

**Verificações efetivamente realizadas na nova execução:** checksum dos bytes do TSV; ausência de laços e duplicatas; ordenação topológica de todos os vértices; preservação exata dos vetores de graus de entrada e saída de cada vértice e do número de arestas em cada nulo; respeito à ordem topológica fixa em todos os nulos finais; recomputação de BFS, DFS, N_k, R_b, fechos e intervalos; aplicação da regra de decisão. O código e os resultados individuais acompanham o memo.

**Limites:** não houve inspeção do código Lean nem verificação da procedência do TSV perante o repositório, do pré-registro perante o histórico Git, do parser original/corrigido, de `medir.py`, de `resultados.json` ou de `AUDITORIA.md`. A situação de quórum no protocolo Faros e a passagem de V0 a outro nível de evidência não foram auditadas. Os intervalos são empíricos, com apenas 100 nulos, e os percentis extremos dependem de poucas observações nas caudas. A execução não demonstrou amostragem uniforme do espaço de DAGs admissíveis, mistura ou calibração inferencial além do critério operacional pré-registrado.

Para fechar as ressalvas de reprodução, recomenda-se obter os 100 resultados individuais e o código do autor, comparar a ordem inicial de arestas, a ordem topológica e a sequência das primeiras trocas por semente. Eventual análise de convergência, mais tentativas ou outras raízes deve ser distinguida da análise pré-registrada, não usada para alterar retroativamente sua decisão.

## 9. Arquivos de evidência e reprodução

| Arquivo | Conteúdo |
| --- | --- |
| `RAM06_T2_nulos_auditoria.tsv` | 100 linhas de dados, uma por nulo, com i, semente, Ω, N_k, R_b, fecho, tentativas, aceitas, taxa de aceitação, arestas originais retidas e fração de retenção. Separador TAB; decimais com ponto; N_k separado por vírgulas. Taxas são frações de 0 a 1. |
| `RAM06_T2_auditoria.py` | Implementação autônoma da nova execução; apenas biblioteca padrão do Python. Inclui verificações de integridade e invariantes. |
| `RAM06_T2_resumo_execucao.json` | Resumo numérico produzido pelo programa, incluindo estatísticas reais, distribuição dos nulos, versão do Python e decisão. |

Reprodução local, na pasta contendo o script e o TSV original:

```bash
python RAM06_T2_auditoria.py "2-grafo(1).tsv" --out . --workers 4
```

O script verifica o SHA-256 esperado antes do cálculo. `--workers 1` pode ser usado para execução serial; cada nulo tem sua própria semente. A reexecução escreve novamente os arquivos TSV e JSON na pasta escolhida por `--out`.

## 10. Formulação final recomendada

> Para a raiz `Mathlib.NumberTheory.LSeries.ZetaZeros`, usando a árvore BFS e o modelo nulo que preserva os graus sob uma ordem topológica fixa, o critério pré-registrado não detectou diferença em Ω nem em R_b nos 100 nulos gerados. A resposta operacional “não” foi reproduzida por auditoria independente, com ressalvas sobre a reprodução exata da distribuição dos nulos e o alcance inferencial do resultado.

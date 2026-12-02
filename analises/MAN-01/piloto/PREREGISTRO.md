# MAN-01, piloto: α numa muda digitalizada de *Rhizophora mangle*

30/11/2026, escrito antes de qualquer cálculo de α.

**Escopo:** piloto descritivo, uma única muda. Não testa P1 nem P2 do
protocolo de campo e não muda o estado de nenhuma afirmação além de registrar
os números.

## Dados

- `TF_05_Adjusted.csv`, de https://github.com/tinochi22/Mangrove-Phyllotaxis
  (commit `fe5b8259a7675f15e8915e4e47c706f4cb5f7d2b`), SHA-256 `2560f34b23eaf9865d3edb4b097f6ad608b1d32e68aa60578755d8b53369876c`. Muda de *R. mangle* digitalizada em 3D
  (Turneffe Atoll, Belize, 2016; paper doi:10.1093/insilicoplants/diac002).
  Cada linha é um ponto com X, Y, Z, diâmetro (unidade não declarada no
  arquivo; presume-se cm) e tipo (mainst, br, rt, apbud).
- Licença do repositório não declarada (por isso o arquivo não é hospedado no Faros desde 01/12/2026; baixe-o do link acima, no commit indicado, e confira o SHA-256): os dados são usados para pesquisa,
  com citação. (Texto original deste pré-registro: "a cópia aqui serve só à reprodução"; a cópia foi retirada.)

## Método

1. Linhas `apbud` (gemas apicais) são descartadas.
2. **Eixo:** começa numa linha cujo Topo começa com `*^` e vai até a linha
   anterior ao próximo começo. O tipo do eixo é o `code1` da sua primeira linha.
   O primeiro eixo (`mainst`) é o tronco. Os pontos de um eixo estão em ordem
   da inserção para a ponta.
3. **Pai de um eixo:** o ponto mais próximo (distância euclidiana em X, Y, Z) do
   primeiro ponto do eixo, entre os pontos de todos os outros eixos. Se a
   distância passar de 5 unidades, o eixo fica sem pai e é excluído. Se o ponto
   mais próximo for o primeiro ou o último do eixo pai, o eixo também é excluído.
4. **Nó:** cada par (eixo pai, ponto k) que recebe ao menos um eixo filho.
   d_pai = diâmetro no ponto k−1 do eixo pai; filhos = o diâmetro no ponto k+1
   do eixo pai (continuação) e o diâmetro do primeiro ponto de cada eixo filho.
5. **α do nó:** como em `CAMPO-PREREGISTRO.md` v0.2: solução de
   d_pai^α = Σ d_filho^α por bissecção que expande o limite superior; +∞ se
   algum filho for maior ou igual ao pai.
6. **Grupos:** nós cujos filhos são de eixos `rt` (raiz) e nós cujos filhos
   são de eixos `br` ou `mainst` (copa). Nós mistos são relatados à parte.
7. **Relatado:** por grupo, número de nós, mediana de α (contando +∞), quartis,
   proporção sem solução. Também só com nós em que todos os diâmetros são ≥ 1,0,
   porque a resolução de 0,1 pesa muito em ramos finos.

Sem teste estatístico: é uma planta só.

## Limites

- Uma muda de 1 a 2,5 m, não uma árvore adulta; Belize, não Santos.
- O diâmetro tem resolução de 0,1; em ramos finos o erro relativo é grande.
- A ligação pai–filho é inferida pela proximidade espacial (o arquivo não traz o
  pai explícito).

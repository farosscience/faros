# RAM-01/02: etapa 0 (checagem de viabilidade)

Feita em 07/12/2026 (17h18–17h30 e 20h42–21h10; pausa por limite de uso), seguindo
`analises/TRIAGEM-RAM.md`, "Recomendação". **Sem pré-registro, sem α, sem mudar o estado das
entradas.** Nada foi medido além da contagem de árvores.

Como os dados foram lidos: o contêiner da conversa não alcança o Zenodo nem a Wiley, então a
leitura rodou no GitHub Actions (`.github/workflows/ram01-etapa0.yml`, disparo manual), com
`analises/RAM-01/etapa0/inspecionar.py` e `analises/RAM-01/etapa0/fontes.py`. Execuções:
47910172467 (falhou num arquivo oculto `._` do Mac; corrigido), 47910581638, 47910964594 e
47911979185 (verdes). Os logs expiram em ~90 dias; os números que importam estão copiados abaixo.

## 1. Árvores por espécie na área de estudo (Zenodo 7307956, zip pequeno)

Fonte: `analysis_and_figures/trees_summary.csv` (835 linhas = as 835 árvores da área de estudo
de 1,4 ha; o zip tem 25,7 MB e foi baixado inteiro). Colunas `species` e `Dead`.

| Código | Espécie | Total | Vivas | Mortas | Decisão |
|---|---|---:|---:|---:|---|
| ACERPS | *Acer pseudoplatanus* (bordo-sicômoro) | 541 | 532 | 9 | entra |
| FRAXEX | *Fraxinus excelsior* (freixo) | 85 | 84 | 1 | entra |
| CORYAV | *Corylus avellana* (aveleira) | 67 | 67 | 0 | entra |
| QUERRO | *Quercus robur* (carvalho) | 37 | 35 | 2 | entra |
| CRATMO | *Crataegus monogyna* (pilriteiro) | 26 | 24 | 2 | entra, perto do limite de ~20 |
| ACERCA | *Acer campestre* (bordo-campestre) | 2 | 2 | 0 | **sem intervalo** (n = 2) |
| Unknown | sem espécie | 77 | 71 | 6 | fora: não é espécie |
| **Soma** | | **835** | **815** | **20** | |

Ressalvas: (i) a contagem é de árvores, não de bifurcações utilizáveis; aveleira e pilriteiro
são arbustos ou árvores pequenas e podem ter poucas bifurcações acima do diâmetro mínimo que o
protocolo fixar (não contado aqui); (ii) se o protocolo excluir árvores mortas, os números
são os da coluna "Vivas"; (iii) a contagem vale para as 835 árvores do inventário de 1,4 ha
(notebook do zip: "Link with census &1.4ha > trees_summary.csv (#835)"). Os QSMs e o
`tls_summary.csv` têm 876 árvores e a tese usa 554 (559 no cap. 3); o pareamento entre essas
listas não foi feito.

## 2. Treegraph (Yang et al. 2024, doi 10.1002/rse2.399)

**O artigo não abriu no texto integral:** a página da Wiley pede verificação anti-robô no
navegador e devolve 403 ao Actions. Foi lida a **tese de doutorado da primeira autora**
(W. Yang, UCL, 2024, acesso aberto: https://discovery.ucl.ac.uk/id/eprint/10204226), que tem o
Treegraph no capítulo 4 e a análise de escala no capítulo 5. O que segue é da tese, não do
artigo; a declaração de disponibilidade de dados do artigo **não foi lida**.

- **Wytham está nos dados?** Sim. Das 603 árvores, 554 são de Wytham Woods (6 espécies), de uma
  área de 1 ha dentro da parcela, com nuvens e QSMs do mesmo Zenodo 7307956 (tese, seção 2.2.1).
  Não conferido como as 554 árvores em 1 ha se relacionam com as 835 em 1,4 ha.
- **Que expoente, e como?** Não é o α de Leonardo ajustado. São (a) o expoente de escala do
  raio do modelo WBE (a, previsto 1/2), calculado nó a nó e resumido pela mediana por grupo
  local-espécie, e (b) a razão de áreas em cada bifurcação (Σ r_filho² / r_pai², isto é, o teste
  de α = 2), também por grupo. Só entram galhos cujo pai tem diâmetro > 10 cm. Resultado: razões
  medianas perto de 1 e intervalos de a que não excluem 1/2, lidos pela autora como apoio à
  preservação de área por espécie, com IQR largos e desvios (tese, seções 5.2.2 e 5.3.3,
  tabelas 5.2 e 5.3). WW-A. c. (bordo-campestre) está entre os grupos com razão mediana < 1. Os
  valores das tabelas 5.2 e 5.3 para os grupos de Wytham **não foram extraídos** (o texto do PDF
  saiu sem as tabelas).
- **As 8 árvores medidas à mão:** são árvores de rua de **Milton Keynes** (4 espécies), não de
  Wytham. Foram 106 galhos, 3.557 diâmetros com trena e paquímetro, diâmetro abaixo e acima de
  cada bifurcação e comprimento entre bifurcações (seção 2.4). Na validação, o Treegraph errou o
  diâmetro com RMSE de 2,99 cm (33,45%) e superestima galhos abaixo de ~3,5 cm (cap. 5, seção
  5.3.4, e cap. 6).
- **Dados simulados de Wytham (cap. 3):** a autora gerou nuvens sintéticas da própria parcela de
  Wytham (librat, a partir dos QSMs v2.0.0, com o mesmo escaneamento em grade de 20 m), isto é,
  com arquitetura conhecida e oclusão simulada, e mostrou com elas que o TreeQSM (v2.3.1) infla
  os diâmetros dos galhos finos. A limitação dita por ela: a simulação reproduz mal os galhos
  finos da copa alta. A tese também diz que os QSMs de Wytham foram feitos com o TreeQSM v2.0.0.
- **Essas medições são públicas?** Não achado. A tese cita como públicos só as nuvens das 45
  árvores de Milton Keynes e as saídas do Treegraph (Zenodo 8400905; a lista de referências cita
  8412120 para o mesmo título). A página do 8400905 descreve nuvens (.ply) e saídas do Treegraph
  (159,1 MB e 1,7 GB), sem medições manuais (lida por resumo da ferramenta de leitura, não pelos
  arquivos). Ressalva: a declaração de dados do artigo não foi lida.
- **Serviriam de referência externa?** Mesmo se fossem públicas, validariam o jeito de medir em
  outras árvores (urbanas, outras espécies, outro escaneamento), não em Wytham. No máximo dariam
  o erro do método num caso parecido; não dizem nada sobre o viés nas árvores de Wytham.

## 3. Zip de 39,5 GB (QSMs), sem baixar

Lido só o diretório central do zip (requisições HTTP Range) e **um** QSM de 2,08 MB para ver os
campos; 4.502.178 bytes (~4,5 MB) em 8 requisições.

- `DATA_QSM_opt.zip`: 8.767 entradas; **8.762 arquivos .mat** (39,5 GB), um `trees.txt`
  (56 KB) e arquivos do Mac. **876 árvores distintas, 10 QSMs por árvore** (874 árvores) ou 11
  (2 árvores). Nos nomes vistos no log, as rodadas da mesma árvore têm a mesma sequência de
  parâmetros e só mudam o último índice (0–9); o zip se chama `DATA_QSM_opt` e o `trees.txt`
  lista um modelo por árvore. Tudo indica repetições estocásticas com o conjunto ótimo de
  parâmetros: a dispersão entre rodadas mede ruído de reconstrução, não sensibilidade a
  parâmetros.
- Campos do QSM (formato TreeQSM 2.0, `wytham_winter_1118-…mat`): `Sta`, `Axe`, `Rad`, `Len`
  (cilindros), `CPar`, `CExt`, `Added`, `BOrd`/`BPar`/`BVol`/`BLen`/`BAng` (galhos), `P`
  (81.147 pontos da nuvem), `Bal`/`Cen`/`Nei` (conjuntos de cobertura), `Segs`/`SPar`/`SChi`
  (segmentos), `TreeData` e outros.
- **Raio antes da correção: não guardado.** Só existe `Rad`. A tese diz que os QSMs de Wytham são
  do TreeQSM v2.0.0; a documentação do rTwig diz que o formato v2.0 é diferente do das versões
  mais novas e mostra o campo `UnmodRadius` em dados da v2.4.1. Se `Rad` já vem corrigido na
  versão 2.0, **não conferido**.
- **Mas os pontos estão lá:** cada QSM guarda pontos (`P`) e os segmentos/conjuntos de
  cobertura. Se `P` é a nuvem inteira ou uma subamostra, **não conferido**; a nuvem bruta também
  está nos zips `DATA_clouds_ply` (1,49 GB) e `DATA_clouds_txt` (1,81 GB). Dá para reajustar o
  raio de cada segmento direto dos pontos, sem passar pela correção do TreeQSM, e dá para
  comparar as ~10 rodadas da mesma árvore.

## 4. Conclusão: **(b)**, critério interno defensável, com ressalva

**Não existe referência externa para Wytham.** As únicas medições manuais achadas são de outras
árvores (Milton Keynes), não estão publicadas pelo que se achou e não diriam o viés em Wytham.

**Critério interno defensável: concordância entre métodos independentes, só onde eles
concordam.** Para cada bifurcação, três estimativas de raio que não dependem umas das outras na
etapa que decide o raio:
1. o `Rad` do TreeQSM (com a dispersão entre as ~10 rodadas da mesma árvore);
2. um reajuste do raio direto dos pontos guardados no QSM (`P` + `Segs`), sem a correção do
   TreeQSM, com janela de medição como parâmetro (é a curva da RAM-02);
3. o Treegraph (outro algoritmo, em Python, já aplicado a Wytham pela própria autora).

A regra, a fixar no pré-registro antes de olhar os dados: α só é reportado no domínio
(diâmetro do pai, janela) em que os três métodos concordam dentro de uma tolerância fixada antes;
o domínio mínimo esperado é o dos galhos com pai > 10 cm, onde a autora do Treegraph restringiu a
análise para evitar erros de segmentação (seção 4.4.4; as árvores colhidas, com DAP de
12–37,5 cm, quase não têm bifurcações nesse domínio) e onde a tese já fez o teste da razão de
áreas. O pré-registro precisa de uma regra para parear as bifurcações entre métodos: o Treegraph
superestima o número de bifurcações em ~11% e a topologia dele não coincide com a do TreeQSM. Se a diferença de α entre métodos, nesse domínio,
for maior que a semi-largura do intervalo amostral, o desfecho é "indeterminado pelo método", e
não um α. A "faixa de janelas sem viés detectável" da RAM-02 passa a ser definida como o patamar
da curva α(janela) em que os três métodos concordam.

**Complemento para o viés comum:** as nuvens simuladas de Wytham da tese (cap. 3), com
arquitetura conhecida, dão uma referência parcial e sintética justamente para o viés da nuvem
(oclusão). Uma validação do protocolo nelas (mesmo escaneamento, raios verdadeiros conhecidos)
é mais forte que cilindros sintéticos isolados; limite: a simulação reproduz mal os galhos finos
da copa alta. Se essas nuvens estão publicadas, **não conferido**.

**Ressalva principal:** os três métodos leem a mesma nuvem de pontos, e os métodos 1 e 2
compartilham a segmentação e a topologia do TreeQSM. Concordância entre eles reduz o viés de
cada algoritmo, mas não exclui vieses coincidentes nem o viés comum da nuvem (oclusão, vento, registro), que é
justamente o que infla os galhos finos. Por isso o resultado vale só no domínio de galhos grossos
e não substitui uma referência medida à mão. Outras ressalvas: (i) a tese já reporta razão de
áreas por espécie em Wytham para pai > 10 cm, então a parte "α = 2 ou não" nesse domínio é em
parte respondida pela literatura e a RAM-01 vira, ali, comparação com um resultado publicado;
os valores ainda precisam ser extraídos da tabela 5.3; (ii) a viabilidade por espécie depende
do número de bifurcações com pai > 10 cm, não contado (aveleira e pilriteiro podem ficar sem
intervalo por isso); (iii) o reajuste dos raios pelos pontos é trabalho novo e precisa de
validação própria (de preferência nas nuvens simuladas de Wytham), a definir no pré-registro;
(iv) custo: as saídas do Treegraph para Wytham não são públicas (o Zenodo 8400905 só tem Milton
Keynes), então o método 3 exige rodar o Treegraph nas nuvens de Wytham; (v) no domínio de pai
> 10 cm o critério quase se reduz ao recorte da tese, e o ganho sobre ela é pequeno diante da
cota limitada.

**Próximo passo (não feito aqui):** pré-registro da RAM-01/02 com essa regra e essas
ressalvas, depois de (1) extrair os valores de Wytham das tabelas 5.2 e 5.3 da tese, (2) contar
bifurcações com pai > 10 cm por espécie, (3) tentar ler a declaração de dados do artigo e
(4) conferir se as nuvens simuladas de Wytham estão publicadas. Pesar antes, diante da ressalva
(v), se o ganho justifica o custo.

## 5. Auditor cego

Agente sem contexto (não sabia quem fez nem como), com os logs das execuções 47910964594 e
47911979185, o repositório e a web. Não conseguiu baixar os artefatos do Actions (proxy).
**Veredito: aprovado com ressalvas, nenhuma bloqueante.** Conferiu: a contagem bate com o log
(soma 835, 815 vivas, 20 mortas) e as decisões seguem a regra; as afirmações da tese batem com
o texto; os números do zip grande (8.762 .mat, 876 árvores, 10×874 + 11×2) e os campos do QSM
conferem; a conclusão (b) se sustenta como critério de robustez entre algoritmos restrito a
galhos grossos, não como validação, e não deveria ser (c); nenhum α e nenhum pré-registro.

Ressalvas, todas aplicadas acima: (1) as rodadas por árvore não variam os parâmetros, são
repetições; (2) omissão das nuvens simuladas de Wytham da tese, referência parcial para o viés
da nuvem; (3) "onde o Treegraph foi validado melhor" não está na fonte; (4) "exclui" era forte
demais (os métodos 1 e 2 compartilham a segmentação; falta regra de pareamento); (5) custo de
rodar o Treegraph em Wytham e ganho pequeno sobre a tese; (6) a nuvem bruta está nos zips de
nuvens e não se conferiu se `P` é completa; (7) diferença entre 876, 835 e 554 árvores;
(8) bytes transferidos eram ~4,5 MB, não ~3,5 MB; (9) remissão a uma seção que não existia;
(10) `UnmodRadius`: citar a v2.0.0 da tese e não generalizar para "2.3.x" sem fonte. Na (2),
o local da frase do RMSE do Treegraph foi corrigido para o cap. 5 (5.3.4) e o cap. 6.

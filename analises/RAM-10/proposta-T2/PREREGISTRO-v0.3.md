# Pré-registro: RAM-10, tentativa T2

> **PROPOSTA NÃO APROVADA. NÃO VALE COMO PRÉ-REGISTRO.** Nota de 03/12/2026:
> a versão 0.3 foi reprovada pela terceira auditoria cega (bloqueante B1: o piso
> de área P não está ligado ao número de bacias que existe de fato). As versões
> 0.1 e 0.2 já tinham sido reprovadas. A parte medida da RAM-10 (tentativa T2)
> está **pausada** e registrada como beco sem saída B1 em `entries/RAM-10.yaml`,
> com o que seria preciso para retomar. Os relatórios estão em `AUDITORIAS.md`,
> nesta pasta. O texto abaixo é a v0.3 como estava no branch
> `proposta/ram10-v0.3` (commit bf28e20); só mudaram esta nota e o caminho da
> `LITERATURA.md` (que fica na pasta acima). Por isso o texto ainda fala em
> "ainda não passou por auditoria".

Versão 0.3, 03/12/2026. Escrita **antes de baixar o HydroRIVERS, o HydroBASINS
ou qualquer dado de rio**, e antes de qualquer simulação. Nenhuma tentativa do
Faros (RAM-06, RAM-07, RAM-11, TETO-01) usou dados do HydroSHEDS; a T1 da RAM-10
foi só uma revisão teórica. Mudanças depois do commit deste arquivo entram como
desvios registrados, com data e motivo. **O hash do commit deste arquivo é
anotado no primeiro job, antes do primeiro download.**

As versões 0.1 e 0.2 foram reprovadas por duas auditorias cegas
independentes (viabilidade do estimador, algoritmo do nulo, definição de
afluente lateral); esta versão corrige os pontos apontados e ainda não passou
por auditoria.

O que já se sabe de antemão vem só da literatura (`LITERATURA.md`, na pasta acima).

## Pergunta (reformulada; a original fica registrada na entrada)

Original: "As razões de bifurcação de Horton em bacias do HydroRIVERS caem fora
da faixa produzida por redes de canais aleatórias?" Pela literatura, o R_b não
serve para isso (Kirchner 1993), e contra o nulo de Shreve o desvio já é
conhecido (R_b ≈ 4,6 contra 4; c ≈ 2,3–2,7 contra 2).

**Pergunta da T2:** no HydroRIVERS, o grau de ramificação lateral (parâmetro c
de Tokunaga) das bacias reais difere do de árvores de drenagem sem relevo
(percolação invasiva sobre ruído), com o mesmo contorno de bacia, a mesma saída,
a mesma grade de 15″ e o mesmo limiar de área?

As duas respostas contam: "difere" diz que o c do HydroRIVERS carrega sinal do
relevo além de a rede ser uma árvore que preenche um contorno numa grade;
"equivalente" diz que, nessa resolução, o c não serve de evidência sobre
processo (a crítica de Kirchner passa do R_b para o c).

**Previsão registrada agora, pela literatura: "equivalente".** Norris, Turcotte
e Rundle (Phys. Rev. E 89, 022119, 2014) acharam c = 2,64 numa árvore de
percolação invasiva **por ligações**, rede quadrada de 4 vizinhos, um
aglomerado sem contorno nem poda, contra c ≈ 2,5 em dois rios (valores de
Peckham 1995), sem teste estatístico. O nulo daqui é outro modelo (pesos nos
sítios, 8 vizinhos, contorno e poda); a previsão se apoia num parente, não no
mesmo modelo. A margem δ = 0,2 (abaixo) põe a diferença de Norris (0,14) dentro
da equivalência, o que puxa para "equivalente"; isso fica declarado. Um
"difere" contraria a previsão.

## Dados (fixados agora; SHA-256 anotados no download, antes de medir)

- **HydroRIVERS v1.0** (Lehner e Grill 2013, doi:10.1002/hyp.9740), arquivos
  regionais `HydroRIVERS_v10_{af,as,au,eu,na,sa}` em shapefile. Ficam fora `ar`,
  `gr` e `si` (acima de 60°N o DEM é o HYDRO1k, de qualidade muito inferior,
  segundo a documentação técnica).
- **HydroBASINS v1c, nível 12, sem lagos** (`hybas_{af,as,au,eu,na,sa}_lev12_v1c`).
- SHA-256 de cada arquivo em `dados.sha256`, gravados antes de qualquer
  cálculo. Os dados não entram no repositório (licença HydroSHEDS).

## Bacias (regra fixada antes de ver os dados)

1. **Candidatas:** trechos com `NEXT_DOWN = 0` e `ENDORHEIC = 0`, com
   `UPLAND_SKM` entre o **piso P e 1.000.000 km²**. P é fixado pela etapa 0
   (abaixo), antes do download; a estimativa pela literatura é da ordem de
   50.000 km², porque o estimador precisa de Ω ≥ 6 e, com razões de Horton de
   área ≈ 4,6 e limiar de 10 km², isso pede dezenas de milhares de km². Motivo do teto: custo de computação (grades de
   até ~7 milhões de células em latitudes médias) e bacias continentais que
   atravessam muitos climas.
2. Fica fora a bacia com qualquer vértice de trecho acima de 60°N ou abaixo de
   56°S.
3. **Ordenação cega:** h = SHA-256 (hexdigest minúsculo) do texto UTF-8
   `"RAM-10|" + str(int(HYRIV_ID))` do trecho de saída; ordem crescente de h.
   **As primeiras N_b = min(100, nº de candidatas) são a amostra.** Antes de
   qualquer outra conta, grava-se o número de candidatas. Nenhuma bacia é
   trocada depois.
4. As bacias são disjuntas (cada uma tem sua própria saída no mar).

## Rede real

- Trechos da bacia: todos com `MAIN_RIV` igual ao `HYRIV_ID` da saída.
- **Poda por área, igual para real e nulos:** fica o trecho com
  `UPLAND_SKM ≥ A`, **A = 10 km²** (principal) e A = 25 km² (sensibilidade,
  relatada, não decide). Isso tira os trechos que entraram só pelo critério de
  vazão (0,1 m³/s), que não existe no nulo.
- **Conferência de leitura:** sem poda, a ordem de Strahler recalculada pelo
  nosso código tem de bater com `ORD_STRA` em pelo menos 99% dos trechos de
  cada bacia. A bacia que falhar é inválida; se mais de 5% das bacias da
  amostra falharem, a execução para e isso vira desvio registrado antes de
  qualquer número de c. Divergências que ocorram só em trechos logo abaixo de
  confluências de 3 ou mais entradas são relatadas como diferença de convenção
  e não contam como falha.

## Nulo principal: percolação invasiva por sítios no contorno da bacia

Para cada bacia:

- **Grade:** 15″ alinhada à do HydroSHEDS (bordas em múltiplos de 15″). Área da
  célula pela latitude, em esfera de raio 6371,0072 km.
- **Contorno:** pega-se o polígono do HydroBASINS nível 12 com `HYBAS_ID` igual
  ao `HYBAS_L12` do trecho de saída e lê-se o `MAIN_BAS` dele; o contorno é a
  união de todos os polígonos com esse `MAIN_BAS`. Célula dentro = centro
  dentro do contorno ou sobre a borda (`covers`). Fica só o componente 8-conexo
  que contém a célula de saída.
- **Conferência de área:** a área do contorno rasterizado tem de ficar a até 5%
  do `UPLAND_SKM` da saída. Se não ficar, a bacia é inválida (não é trocada).
- **Saída:** dos dois extremos da linha do trecho de saída, o de jusante é o
  que não toca nenhum trecho a montante (`NEXT_DOWN` = id da saída); a célula
  de saída é a célula do contorno que o contém, ou, se nenhuma contiver, a de
  centro mais próximo dele (distância euclidiana em graus; empate pela menor
  (linha, coluna)).
- **Ruído:** `rng.random((nlin, ncol))` (float64, uniforme em [0, 1)) sobre o
  retângulo envolvente das células do componente 8-conexo final, linha 0 ao
  norte e coluna 0 a oeste; valores fora do contorno são ignorados.
- **Árvore:** a saída entra primeiro. Uma fila de prioridade guarda as células
  de fronteira com chave = (valor do ruído **da própria célula**, linha,
  coluna). A cada passo sai a de menor chave e entra na árvore; então os
  vizinhos dela (ordem N, NE, L, SE, S, SO, O, NO) que estão no contorno e
  ainda não foram vistos entram na fila, e **o pai de cada um é a célula que o
  viu primeiro**. A célula drena para o pai. Não há enchimento de depressões
  nem cotas preenchidas: a chave é o ruído bruto.
- **Área acumulada:** soma das áreas das células que drenam por ela,
  **incluindo a própria** (como `UPLAND_SKM`, medido na saída do trecho).
- **Canais:** células com área acumulada ≥ A.
- **M = 99 nulos por bacia.**

### Sensibilidade (relatada, não decide)

D8: superfície = o mesmo ruído, preenchida por enchimento prioritário com
acréscimo ε = 10⁻⁹ (Barnes, Lehman e Mulla 2014) a partir só da saída; cada
célula drena para o vizinho de maior declividade (queda / distância métrica,
diagonal pela latitude), empate pelo primeiro na ordem N, NE, …, NO. 20 nulos
por bacia. Se a categoria da resposta pelo D8 for diferente da principal, a
resposta é marcada **"frágil"** no resultado (a categoria não muda).

## Etapa 0: viabilidade e poder, antes do download (sem dados de rio)

Executada no GitHub Actions antes de qualquer download, só com o nulo
principal em domínios sintéticos: círculos na grade de 15″, centrados em 45° de
latitude, com 30.000, 50.000, 100.000 e 300.000 km², saída na borda sul, A =
10 km², 99 árvores por tamanho (`SeedSequence([20261203, 9999, 3, s, i])`,
s = índice do tamanho). Mede-se, por tamanho, P(c calculável) e o
desvio-padrão de c. Regras mecânicas, fixadas agora:

- **Piso de área** = o menor tamanho com P(c calculável) ≥ 0,9; se nenhum
  chegar a 0,9, a T2 não roda e fica registrado que o desenho não é viável no
  HydroRIVERS. O teto continua 1.000.000 km².
- **Poder:** com o desvio-padrão s de c no piso, a semi-largura esperada do
  intervalo de 90% da mediana com n bacias é aproximada por
  1,645 · 1,2533 · s · √2 / √n (diferença entre real e nulo, mediana). Se, com
  n = 100, ela passar de δ/2 = 0,1, **"equivalente" fica fora de alcance** e
  isso é registrado antes do download; a T2 ainda roda, mas a única resposta
  informativa possível passa a ser "difere".
- Os números da etapa 0 entram num arquivo próprio (`etapa0.json`) e num
  desvio registrado, antes do download.

## Nulo de referência: Shreve (não decide)

Para cada bacia, 999 árvores binárias uniformes com a mesma magnitude (nº de
nascentes) da rede real podada, pelo algoritmo de Rémy. Confere nestes dados o
que a literatura já diz (c > 2).

## Sementes

`numpy.random.default_rng(numpy.random.SeedSequence([20261203, j, t, i]))`,
com j = posição da bacia (0 a N_b − 1), t = 0 (nulo principal), 1 (D8),
2 (Shreve), i = índice do nulo. Bootstrap: `SeedSequence([20261205])`.

## Medidas (mesmo código para real e nulos)

A rede é uma árvore com raiz na saída; cada confluência pode ter 2 ou mais
entradas (D8 e percolação permitem até 7).

- **Ordem de Strahler:** nascente = 1. Num nó com entradas, seja m a maior
  ordem entre elas: se m aparece em duas ou mais entradas, a ordem do nó é
  m + 1; senão, é m.
- **Ramos:** um ramo de ordem i é um caminho máximo de ordem i. Num nó de ordem
  m em que **uma** entrada tem ordem m, o ramo dessa entrada continua. Num nó de
  ordem m + 1 (duas ou mais entradas de ordem m), os ramos de ordem m terminam
  ali e **começa** um ramo de ordem m + 1.
- **Afluente lateral:** entrada de um nó com ordem j menor que a ordem i do nó,
  **exceto as formadoras**: num nó de ordem m + 1, todas as entradas de ordem m
  (duas, três ou mais) formam o ramo novo e não são afluentes laterais. O ramo
  do afluente termina ali e conta como afluente lateral, de ordem j, do ramo de
  ordem i que continua ou começa naquele nó. Várias entradas de mesma ordem
  j < i no mesmo nó contam uma vez cada. Exemplos: (m, m, m) → nó m + 1, zero
  afluentes laterais; (m, m, j < m) → nó m + 1, um afluente lateral de ordem j
  do ramo novo. Esta convenção para confluências de 3 ou mais entradas difere da
  que se obteria resolvendo-as como binárias; vale igual para real e nulos, e
  os dois exemplos entram nos testes sintéticos.
- **N_i:** número de ramos de ordem i (N_Ω = 1).
- **T̂_k (Zanardo, Zaliapin e Foufoula-Georgiou 2013, eq. 16):** soma, sobre
  i = k+1, …, Ω−1, dos afluentes laterais de ordem i−k que chegam a ramos de
  ordem i, dividida por z_k = soma de N_i no mesmo intervalo. **O ramo de ordem
  Ω e os afluentes que chegam a ele ficam fora** (como em Zanardo et al. e em
  Li et al. 2026).
- **c e a:** minimiza-se Σ √z_k (log10 T̂_k − α − β(k−1))², só com os k em que
  z_k ≥ 10 e T̂_k > 0 (`numpy.polyfit(k−1, log10 T̂_k, 1, w=z_k**0.25)`);
  c = 10^β, a = 10^α. **Exige pelo menos 3 valores de k**; senão, c não é
  calculado naquela rede. Com N_{Ω−1} perto de 4,6, isso pede Ω ≥ 6.
- Também relatados, sem decidir: a, c − a (o modelo crítico de Tokunaga exige
  c − a = 1), R² do ajuste, Ω, magnitude, e R_b = exp(−inclinação) da regressão
  de ln N_k sobre k = 1, …, Ω (N_Ω incluído, como na RAM-06).

## Teste e regra de decisão

**Bacia válida:** passou na conferência de área, tem c no real e em pelo menos
80 dos 99 nulos. Nulos sem c são descartados; M' = nº de nulos com c (efeito
de seleção declarado: os que sobram tendem a ter Ω maior). Para cada bacia
válida j:

- Δ_j = c_real − mediana dos c nulos (`numpy.median`).
- p_j bilateral, como na RAM-07: min(1, 2·min(n_≤, n_≥)/(M' + 1)), com
  n_≤ = 1 + nº de nulos com c ≤ c_real e n_≥ = 1 + nº com c ≥ c_real.

Agregado: **Δ̃ = mediana dos Δ_j** (`numpy.median`; com número par, média dos
dois do meio) e intervalo de 90% por bootstrap sobre bacias (10.000
reamostragens, `rng.choice(D, size=(10000, n), replace=True)` e mediana em
cada linha; percentis 5 e 95,
`numpy.percentile`, método padrão). **Margem δ = 0,2** em c: menor que a
distância entre Shreve (c = 2) e rios medidos em DEM fino (c ≈ 2,3–2,7).

Resposta, nesta ordem de precedência:

1. **"Inconclusivo (inválido)"** se: menos de 50 bacias válidas; ou a
   conferência de `ORD_STRA` falhar sem desvio registrado que a resolva antes
   de qualquer número de c; ou o prazo estourar.
2. **"Sim, difere"** se o intervalo de 90% inteiro estiver acima de +δ ou
   inteiro abaixo de −δ (direção relatada).
3. **"Não difere (equivalente dentro de ±0,2)"** se o intervalo de 90% inteiro
   estiver dentro de (−δ; +δ).
4. **"Inconclusivo"** em qualquer outro caso. Se o intervalo excluir 0,
   relata-se como "diferença detectada, magnitude incerta".

(Os casos 2 e 3 não se sobrepõem.) Também relatado, sem decidir: teste do sinal
sobre os Δ_j ≠ 0; quantas bacias têm p_j < 0,05; Δ̃ por estrato de Ω (6, 7,
≥ 8); a mesma análise com A = 25 km² (poucas bacias devem ter c nesse caso); a
sensibilidade D8; a comparação com Shreve (fração das bacias com c_real acima
do percentil 97,5 do nulo de Shreve).

## Execução

GitHub Actions, workflow com matriz (blocos de bacias; cada job grava
`parte_*.json`; um job final agrega). Código em `analises/RAM-10/`. O código é
escrito e testado em árvores sintéticas pequenas (Tokunaga com a e c
conhecidos, e casos de confluência tripla) **antes** do primeiro download; os
testes ficam no repositório.

**Tempo máximo:** 24 horas de relógio entre o disparo e a agregação. Jobs que
falharem rodam de novo com as mesmas sementes. Nada é analisado com resultados
parciais. Se o prazo estourar, a tentativa fica registrada como não concluída.

## Limites conhecidos de antemão

- O HydroSHEDS usa rios cartografados para condicionar o DEM; parte da
  topologia real vem desses mapas, não só do relevo.
- "Difere" vale só contra este nulo (ruído branco, percolação por sítios).
  Ruído correlacionado muda as redes (Morris e Roberts 2025).
- **O estimador pode decidir:** com poucos k (3 ou 4), o c depende do viés das
  ordens extremas, e esse viés depende de Ω. Se Ω ou o R_b diferirem entre real
  e nulo, Δ_j pode refletir isso e não o c. Por isso o Δ̃ por estrato de Ω é
  relatado.
- Mesmo "difere" não diz por quê: não identifica o processo.
- A poda em 10 km² deixa só as ordens altas de uma rede de campo, o que tende
  a apagar diferenças: é um segundo empurrão para "equivalente", além do δ.
- O R_b é relatado, mas não decide nada: pela literatura, ele não discrimina.

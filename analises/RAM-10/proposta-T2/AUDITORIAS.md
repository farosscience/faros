# RAM-10, tentativa T2: auditorias cegas do pré-registro (proposta não aprovada)

Três auditorias cegas do pré-registro da T2, todas em 03/12/2026, todas
**reprovaram**. Em cada uma, um agente sem contexto (Claude Opus 5.5, operado
pelo autor; não vota) recebeu só os arquivos e não sabia quem os escreveu nem
como. O pré-registro não foi aprovado e a parte medida da RAM-10 está pausada
(ver a nota de estado e o beco sem saída B1 em `entries/RAM-10.yaml`, que diz
o que seria preciso para retomar).

**Sobre o que ficou guardado.** Das rodadas 1 e 2 não se guardou o relatório
integral: abaixo está o resumo dos pontos, tal como registrado na conversa de
trabalho em que foram feitas. Os textos das versões 0.1 e 0.2 também não
foram guardados; a v0.3 está em `PREREGISTRO-v0.3.md`. A rodada 3 está na
íntegra.

## Rodada 1: versão 0.1 (reprovada)

O agente recebeu o pré-registro v0.1 e a revisão da literatura, com perguntas
sobre independência dos dados, não trivialidade, previsão, reprodutibilidade,
regra de decisão e fidelidade às fontes. Bloqueantes (resumo):

1. Com a faixa de área da v0.1 (20.000 a 200.000 km²) e poda de 10 km², a
   maioria das bacias não chegaria a Ω ≥ 6, e o estimador de c precisa de pelo
   menos 3 valores de k.
2. O algoritmo do modelo nulo estava ambíguo (não dava para reimplementar
   exatamente a partir do texto).
3. Faltava definir afluente lateral em confluências de 3 ou mais entradas.

Também apontou correções na `LITERATURA.md` (detalhes de Norris, Turcotte e
Rundle 2014; Manna e Subramanian 1996; contagens divergentes entre as versões
de Li et al. 2026), aplicadas na v0.2.

## Rodada 2: versão 0.2 (reprovada)

Bloqueantes (resumo):

1. A definição de afluente lateral, lida ao pé da letra, contava também os
   ramos que formam o ramo novo num nó de ordem m + 1.
2. Continuava o risco de o resultado sair "inconclusivo" por construção.

Também lembrou dois pontos que puxam o desenho para "equivalente" (a margem
δ = 0,2 e a poda grossa), declarados na v0.3. A v0.3 corrigiu a definição,
acrescentou a etapa 0 (viabilidade e precisão só com o nulo, antes do
download) e ajustou o texto.

## Rodada 3: versão 0.3 (reprovada), relatório integral

O agente recebeu o pré-registro v0.3, a revisão da literatura e a entrada
RAM-10, com a lista dos pontos das rodadas anteriores, e o pedido de conferir
se foram resolvidos, procurar problemas novos e dizer se a pergunta é nova.
Cerca de 7 minutos. O texto abaixo é o relatório como foi entregue, com
pequenos ajustes de formatação.

### Veredito: REPROVADO

Há um bloqueante (B1). Os demais problemas são ressalvas de texto.

### Pontos das rodadas anteriores

- **Ordens de Strahler insuficientes para estimar c: resolvido em parte.** O
  estimador ficou bem definido (pelo menos 3 valores de k com z_k ≥ 10, o que
  pede Ω ≥ 6; conferido: z_{Ω−2} = N_{Ω−1} ≈ 4,6 < 10 e z_{Ω−3} ≈ 26). Há um
  piso de área P fixado pela etapa 0 antes do download. Mas o piso sai só do
  nulo, em círculos a 45°, enquanto as bacias reais são alongadas e estão em
  várias latitudes (a célula de 15″ tem ≈ 0,21 km² no equador e ≈ 0,15 km² a
  45°); e a bacia só vale se o real também tiver c, e o real pode ter Ω menor
  que o nulo. A falta de ordens deixou de quebrar o estimador e passou a
  reduzir o número de bacias (ver B1).
- **Algoritmo do nulo ambíguo: resolvido.** Restam lacunas pequenas de
  reprodutibilidade (T3 a T6).
- **Afluente lateral em confluências de 3 ou mais rios: resolvido.** A regra
  para (m,m,m), (m,m,j) e (m,j,j) é inequívoca, vale igual para real e nulos e
  entra nos testes. Ressalva T7.
- **Inconclusivo por construção: resolvido em parte; vira B1.** A etapa 0 cobre
  P(c calculável) e a precisão, mas não o número de bacias disponível acima do
  piso, e calcula a precisão com n = 100, que pode não existir.

### Bloqueante

**B1. O piso P não está ligado ao tamanho de amostra que se consegue de fato.**
P pode sair 30, 50, 100 ou 300 mil km², e só depois se descobre quantas bacias
exorreicas cabem entre P e 10⁶ km², entre 56°S e 60°N. A regra é: menos de 50
bacias válidas dá "inconclusivo (inválido)". Estimativa de ordem de grandeza do
auditor (não é medida): com ~25 bacias acima de 10⁶ km² e distribuição de área
em lei de potência de expoente entre −0,5 e −0,7, haveria da ordem de 80 a 200
candidatas acima de 50 mil km², 50 a 130 acima de 100 mil e 20 a 55 acima de
300 mil, antes das exclusões. Para as árvores do nulo, Ω ≈ 1 + log(magnitude) /
log 4,6 ≈ 6,0 a 50 mil km² e ≈ 6,4 a 100 mil, então P = 100 mil km² é um
desfecho provável. O desenho ainda pode sair "inconclusivo (inválido)" por
construção, e a etapa 0 não detecta isso. A regra de precisão usa n = 100 fixo,
incoerente com o mínimo de 50.

Correção exigida (mudança de método): antes de qualquer topologia, contar as
candidatas só pelos atributos dos trechos de saída e gravar a contagem;
recalcular a semi-largura com o n esperado de bacias válidas (por exemplo,
0,8 · min(100, n_cand)); pré-fixar o que acontece se esse n for menor que 60
(parar e registrar "inviável", ou uma alternativa decidida antes, como incluir
outras regiões). Texto sugerido:

> "Depois do download e antes de qualquer cálculo topológico, conta-se n_cand
> (trechos com NEXT_DOWN = 0, ENDORHEIC = 0, P ≤ UPLAND_SKM ≤ 1.000.000 km²,
> sem vértice fora de 56°S–60°N), lendo só esses atributos. Grava-se n_cand. Se
> 0,8·min(100, n_cand) < 60, a T2 não roda e fica registrada como inviável.
> Senão, a semi-largura da etapa 0 é recalculada com n = 0,8·min(100, n_cand)
> e só então se aplica a regra de alcance da equivalência."

### Ressalvas de texto

- **T1. A justificativa da previsão está errada.** Para dar "equivalente", o
  intervalo de 90% inteiro precisa caber em (−0,2; 0,2); com Δ ≈ −0,14 (a
  diferença de Norris), isso exige semi-largura < 0,06. Com semi-largura em
  torno de 0,1, uma diferença assim sai "inconclusivo" ou "diferença
  detectada, magnitude incerta", não "equivalente".
- **T2. A "regra de poder" da etapa 0 é um critério de precisão, não de
  poder.** "Equivalente" continua possível se |Δ| < δ − semi-largura. O fator
  √2 não tem derivação: Var(c_real − mediana de 99 nulos) ≈ s²_real +
  1,57·s²/M'. Só se justifica como inflação pela heterogeneidade real entre
  bacias, que o s do nulo não mede. Zanardo et al. 2013 (Tabela 2) dão DP de c
  = 0,40 em redes reais de ordem 6.
- **T3.** Versões de Python, numpy, shapely/GEOS e geopandas não fixadas
  (`ambiente: null`).
- **T4.** A ordem de D no bootstrap não está definida.
- **T5.** Ordem das operações no contorno e inicialização da saída (direto na
  árvore ou pela fila) ambíguas; "não toca" sem tolerância de coordenada.
- **T6.** O círculo da etapa 0 (em graus ou geodésico) e a célula de saída "na
  borda sul" não estão especificados.
- **T7.** A isenção na conferência de `ORD_STRA` é estreita demais: com a
  convenção binária, (m, m−1, m−1) dá m+1 em vez de m, e a diferença se
  propaga para jusante.
- **T8.** A eq. 16 de Zanardo et al. 2013 soma até Ω; a exclusão da ordem Ω
  está no texto da seção 4, não na equação. O resto confere com o PDF (408
  redes, 50 bacias de 290 a 7.200 km², DEM de 30 m, limiar de 0,1 km², pesos
  √z_k, DP de c de 0,40 na ordem 6 e 0,08 na ordem 9).
- **T9.** O YAML apontava para a main enquanto o texto estava num branch;
  faltava declarar que a árvore 8-conexa do nulo admite diagonais que se
  cruzam (não planar) e que o prazo de 24 h não foi testado (heap em Python com
  até ~6,6 milhões de células por árvore, 119 árvores por bacia; limite de 6 h
  por job no Actions).
- Sugestão sem bloqueio: relatar também Δ̃ contra nulos com o mesmo Ω do real.

### Fontes conferidas pelo auditor

- Norris, Turcotte e Rundle 2014 (texto completo do arXiv): confere
  (percolação por ligações, rede quadrada de 4 vizinhos, 10⁷ sítios, ordem 11,
  a = 1,193, c = 2,642, R_b = 4,581; comparação com Kentucky e Powder, c = 2,5,
  de Peckham 1995, sem teste estatístico).
- Kovchegov et al. 2022 (arXiv 2106.02991): confere (c = 2,3; o modelo
  aleatório "deviates from observations"; R_B = 2c). A relação a = c − 1 é
  inferência a partir de T_k = (c−1)c^{k−1}.
- Zanardo et al. 2013: confere, com o ajuste T8.
- Não conferidos: números de Kirchner 1993 (só a referência); Li et al. 2026 e
  Morris e Roberts 2025 (páginas não acessíveis na sessão).

### Novidade

Não achou nenhuma comparação do c de Tokunaga de redes reais com nulos de
percolação invasiva ou de ruído com o mesmo contorno. O mais próximo: Norris et
al. 2014 (um aglomerado, sem contorno, sem teste); Kovchegov et al. 2022
(Shreve, OCN, Peano, Scheidegger, DLA; não percolação invasiva nem ruído); um
preprint EGUsphere de 2026 (egusphere-2026-1128) com 228 bacias do
RiverATLAS/HydroSHEDS, sem a e c e sem nulo; Schorghofer e Rothman 2001 (redes
sobre topografia aleatória; só o resumo). Confiança média. A pergunta parece
nova como teste pareado por bacia; a previsão "equivalente" se apoia num modelo
parente (por ligações), não no mesmo.

## Conta de precisão feita depois da rodada 3 (pelo autor, com Claude)

Com o DP de c entre redes reais de ordem 6 dado por Zanardo et al. 2013 (0,40)
e cerca de 80 bacias válidas, a fórmula da etapa 0 dá semi-largura
1,645 · 1,2533 · 0,40 · √2 / √80 ≈ 0,13. Então "equivalente" (a previsão) só
sairia se a diferença real fosse menor que cerca de 0,2 − 0,13 = 0,07; o
desfecho mais provável seria "inconclusivo", e a única resposta informativa
provável, "difere". Somado ao custo (cerca de 100 bacias × 119 árvores, até
~6,6 milhões de células cada) e a três versões reprovadas, a parte medida foi
pausada em 03/12/2026.

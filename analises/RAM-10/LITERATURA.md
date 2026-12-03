# RAM-10: revisão da literatura (antes de medir)

03/12/2026. Feita antes de baixar qualquer dado. Três agentes independentes e
sem contexto, que não viram o trabalho uns dos outros (A: fontes primárias;
B: advogado do diabo; C: modelos nulos), mais leituras do autor da síntese
(marcadas [síntese]). Cada fonte diz como foi lida: **[lido]** texto ou trechos
substanciais; **[resumo]** só resumo ou extração automática; **[citação]** só a
referência, vista em outro texto. Nenhum artigo foi lido do começo ao fim por
uma pessoa.

**Auditoria cega das fontes (03/12/2026, para a afirmação A2):** agente sem
contexto, aprovou com ressalvas de texto, aplicadas nesta versão (marcadas
"[auditoria A2]"). Relatório em `AUDITORIA-A2.md`, nesta pasta. A parte medida
da RAM-10 está pausada; o pré-registro que esta revisão embasava não foi
aprovado (`proposta-T2/`).

## 1. O que a literatura já responde

**O R_b de uma bacia isolada não a separa de uma rede aleatória** (com objeções;
ver o item 3 da seção 2).
- Kirchner 1993, *Geology* 21:591–594,
  doi:10.1130/0091-7613(1993)021<0591:SIOHSL>2.3.CO;2 [lido no PDF pelo agente
  A; os números abaixo **não foram conferidos** pelo auditor, que só achou o
  resumo; a auditoria A2 também só achou o resumo (OpenAlex), que confere com a
  conclusão abaixo; os números continuam sem segundo leitor]. Em
  9.800 redes topologicamente aleatórias (N₁ de 20 a 1.000), R_B = 3,8 ± 0,4,
  cobrindo a faixa natural de 3 a 5. Subconjuntos "não aleatórios" (cortes
  topológicos do próprio conjunto aleatório) têm médias de 3,6 a 3,9; detectar
  a diferença exigiria de 140 a 190 redes por grupo. Conclusão dele: as leis de
  Horton são em grande parte efeito da ordenação de Strahler e não indicam nem
  origem nem aleatoriedade.
- Tarboton 1996, *J. Hydrol.* 187:105–117 [lido, A e B; texto completo,
  auditoria A2]: cita a conclusão de Kirchner; não faz teste próprio do R_b
  contra a aleatoriedade e não trata de cis/trans nem de comprimento de links.
  Dá Buck Creek com R_B = 3,67 e K (c de Tokunaga) = 2,89, fora das faixas
  típicas citadas abaixo. [auditoria A2]
- Smart 1978, *Earth Surf. Proc.* 3:129–170 [lido parcial, A, B e auditoria
  A2]: os desvios da aleatoriedade aparecem em comprimento de links
  interior/exterior, links cis/trans (38,3% cis) e elongação; ele também
  rejeita o modelo aleatório, a 5%, na distribuição de magnitudes de sub-redes
  em Kentucky. [auditoria A2] Smart 1968 [citação; referência completa não
  conferida].
- Werner 1975, *Can. Geogr.* 19(4) [lido, A e auditoria A2]: sequência
  esperada com fator que tende a 4; diz que a amostra (8 redes) não permite
  análise estatística; não chega a conclusão forte sobre o R_b.
- Costa-Cabral e Burges 1997, *WRR* 33(9):2179–2197, doi:10.1029/97WR01503
  [resumo]: estendem o teste de Kirchner a todas as leis de planta e mostram
  que os coeficientes variam com o parâmetro Q de crescimento. Concluem que o
  sucesso do modelo aleatório "may not be due to the insensitivity of these
  laws" e que isso continua sem explicação. É uma objeção parcial a Kirchner.
  A ideia de que preencher o espaço gera aparência de aleatoriedade está na
  tese de doutorado de Costa-Cabral (Univ. Washington, 1997), não no artigo.
  [auditoria A2: a versão anterior atribuía a ideia ao artigo]

**Com muitas bacias e redes extraídas de DEM fino, os rios se afastam do
modelo de Shreve.**
- Modelo de Shreve = árvore de Galton–Watson binária crítica: R_b → 4,
  Tokunaga (a, c) = (1, 2) (Burd, Waymire e Winn 2000 [citação]; Kovchegov e
  Zaliapin, *Probability Surveys* [lido parcial, A e C]).
- Peckham 1995, *WRR* 31:1023–1029 [resumo]: grandes discrepâncias entre Shreve
  e redes grandes; outras árvores auto-similares se ajustam bem.
- Zanardo, Zaliapin e Foufoula-Georgiou 2013, *JGR Earth Surface* 118:166–183,
  doi:10.1029/2012JF002392 [lido via extração, A, B, C, síntese e auditor]: 408
  redes de ordem ≥ 6, 50 bacias dos EUA de 290 a 7.200 km², DEM de 30 m, limiar
  de 0,1 km². O estimador T̂_k (eq. 16), os pesos √z_k (eq. 18) e a exclusão da
  ordem Ω vêm daqui. a ≈ 1,1;
  c ≈ 2,6–2,7 (desvio-padrão 0,40 na ordem 6, 0,08 na ordem 9); R_B = 4,64 ±
  0,19 sem a ordem 6 (R_B = R_M derivado de (a, c), só nas ordens 7 a 9; com a
  ordem 6, de 3,7 a 5,7); não comparam diretamente com Shreve (dizem que o
  modelo aleatório exige c − a = 1 e observam cerca de 1,55) [auditoria A2].
  c correlaciona com o clima (r ≈ 0,4–0,6); a correlação some
  com limiares acima de ~0,3 km².
- Kovchegov, Zaliapin e Foufoula-Georgiou 2022, *Phys. Rev. E* 105:014301,
  doi:10.1103/PhysRevE.105.014301 [lido parcial]: o modelo aleatório "deviates
  from observations"; modelo crítico de Tokunaga com c ≈ 2,3 (R_B = 2c ≈ 4,6),
  c ajustado a **uma única rede** (Beaver Creek, KY) [auditoria A2].
- Li, Seybold, Fu, Wu, Raymond, Kirchner et al., "Climate's influence on
  topography encoded in stream network topology and geometry", *Nature
  Communications* 17:3426 (2026), https://www.nature.com/articles/s41467-026-70200-0
  [extração automática da página publicada, síntese; conferido pela auditoria
  A2 na página publicada, no preprint e no resumo EGU24]: redes de ordem 5 nos EUA (NHDPlus-HR, DEM de 10 m); a
  contagem varia entre versões: 16.322 (resumo publicado), 16.332 (resultados
  publicados), 17.021 (preprint Research Square rs-7474558, segundo o auditor),
  18.030 (resumo EGU24-6811). 73% auto-similares de Tokunaga. c com a aridez:
  ρ = 0,12 bruto e cerca de −0,06 parcial na ordem 5 (página publicada); o
  auditor leu −0,002 parcial no preprint (a ordem 6 não foi confirmada). Sem
  modelo nulo nem comparação com Shreve; sem valores numéricos de a e c no
  texto (só em figuras). O resumo EGU24 enquadrava a relação ao contrário
  (mais ramos laterais em climas úmidos); a versão final a trata como efeito
  mediado pela geometria. [auditoria A2]

**O desvio em c também aparece em árvores sem erosão nenhuma.** [síntese]
- Norris, Turcotte e Rundle, "Loopless non-trapping invasion percolation model
  for fracking", *Phys. Rev. E* 89, 022119 (2014), arXiv:1405.2287 [lido via
  extração; referência conferida pelo auditor]: percolação invasiva **por
  ligações** sem laços, rede quadrada de 4 vizinhos (equivale ao algoritmo de
  Prim com pesos nas ligações), um aglomerado de 10⁷ sítios a partir de um
  ponto, ordem 11: a = 1,193, c = 2,642, R_b = 4,581. Comparam com dois rios
  de ordem 8 (Kentucky e Powder, c = 2,5, valores de Peckham 1995) e dizem que
  são quantitativamente parecidos; sem teste estatístico.
- Manna e Subramanian 1996, "A quasi-random spanning tree model for the early
  river network", *PRL* 76:3460, arXiv:cond-mat/9601139 [extração, auditor]:
  árvore geradora quase aleatória com r_b = 4,39 e r_l = 2,44; sem Tokunaga.
- Stark 1991, *Nature* 352:423–425, doi:10.1038/352423a0 [resumo]: modelo de
  rede de drenagem por percolação invasiva autoevitante, que reproduz as leis
  de escala conhecidas.
- Masek e Turcotte 1993 (DLA modificada), via Turcotte et al. 1998 [lido, A]:
  a = 1,2 e c = 2,5. Scheidegger (passeio aleatório dirigido): a ≈ 1,35,
  c ≈ 3,0, R_n ≈ 5,2 (Dodds e Rothman 2001 [lido parcial, C]; a fórmula de
  Tokunaga com esses a e c dá 5,2, coerente).
- Morris e Roberts 2025, *Earth Surface Dynamics* 13:1003,
  doi:10.5194/esurf-13-1003-2025 [lido parcial, C e auditoria A2]: a
  disposição do ruído (branco, vermelho ou azul; inicial, congelado ou
  espaço-temporal) gera incerteza grande nas métricas de paisagem e de
  drenagem simuladas (hipsometria, comprimento–área, Hack, χ,
  declividade–área), não em métricas de Strahler ou Tokunaga; recomendam
  centenas a milhares de realizações. [auditoria A2]

## 2. Onde os três agentes discordam

1. **O R_b contra Shreve tem ou não tem poder?** B: não; a pergunta como está é
   "fatal". A: com centenas de bacias, sim (o próprio Kirchner dá o tamanho de
   amostra); o desvio médio para cima é detectável. C: contra Shreve, sim, com
   amostra grande; contra os outros nulos, não. *Resolução:* contra Shreve o
   desvio é detectável **e já previsto** (4,6 contra 4); não traz informação
   nova.
2. **Qual versão vale a pena?** B: c global no HydroRIVERS e c contra clima. A:
   percentil de cada bacia contra Shreve com o mesmo N₁; poder do R_b contra o
   do c; dependência da resolução (HydroRIVERS contra rede fina). C: modelo
   crítico de Tokunaga (testar a = c − 1) e, como controle, nulos espaciais
   (ruído + drenagem na mesma máscara). *Resolução:* fica o nulo espacial do C
   (ver item 3). O clima sai: com Li et al. 2026 a relação é fraca mesmo em
   rede fina, e Zanardo et al. a viram sumir com limiar grosso; no HydroRIVERS
   (10 km²) o teste nasceria sem poder. O a = c − 1 fica como medida relatada.
3. **Kirchner 1993 vale para rios reais?** B trata como decisivo. A traz a
   crítica de Dodds e Rothman 2000 (*Annu. Rev. Earth Planet. Sci.* 28:571–610
   [lido via extração]): Kirchner usou sub-redes de árvores binárias, então
   nada se conclui sobre rios reais a partir dele; e a de Peckham e Gupta 1999
   (as leis não decorrem automaticamente da ordenação). As réplicas de Kirchner
   em *Geology* 22 (1994) a Masek e Turcotte e a Troutman e Karlinger **não
   foram lidas por ninguém**.
4. **Valores para nulos espaciais.** C não achou valores publicados de c para
   redes extraídas de ruído. A síntese achou Norris et al. (acima), que sugere a
   resposta para a percolação invasiva **por ligações, sem contorno nem poda**;
   o nulo da T2 é por sítios, com 8 vizinhos, contorno e poda. O auditor cego
   também não achou comparação com o mesmo contorno e a mesma poda.

## 3. Em que forma a pergunta ainda traz informação

A RAM-10 original (R_b do HydroRIVERS contra "redes aleatórias") está
respondida pela literatura: R_b não discrimina por bacia, e contra Shreve o
desvio é conhecido.

O que fica aberto, e não é previsível com segurança:

- **c do HydroRIVERS contra árvores de drenagem sem relevo, com o mesmo
  contorno de bacia, a mesma saída e a mesma poda (10 km²).** A literatura
  sugere "iguais" (Norris et al.: c = 2,64 contra 2,5 nos rios), mas com **um**
  aglomerado sem contorno, **dois** rios e nenhum teste estatístico. Se der
  "iguais" em 100 bacias, o c do HydroRIVERS não serve de evidência de processo
  erosivo (a crítica de Kirchner passa do R_b para o c). Se der "diferente",
  isso contraria a única comparação publicada.
- Lacunas que ficam fora desta tentativa, registradas para depois: dependência
  da resolução (HydroRIVERS contra MERIT-Hydro ou DEM fino, agente A); medidas
  geométricas (Hack, expoente de área), que segundo Rinaldo et al. 2014 (PNAS
  [lido parcial, C]) discriminam melhor que a topologia.

## 4. O que ninguém conferiu

- Réplicas de Kirchner (1994) e os comentários a que respondem.
- Burd, Waymire e Winn 2000 (lido só como citação; o conteúdo atribuído
  confere em Kovchegov e Zaliapin).
- Conteúdo de Stark 1991 e de Rinaldo et al. 2014 (a auditoria A2 só viu
  metadados).
- Os números de Kirchner 1993, inclusive o tamanho de amostra de 140 a 190
  redes (lidos só pelo agente A; a auditoria A2 só achou o resumo).
- Valores de c para árvore geradora uniforme e para OCN.

# RAM-10: revisão da literatura (antes de medir)

03/12/2026. Feita antes de baixar qualquer dado. Três agentes independentes e
sem contexto, que não viram o trabalho uns dos outros (A: fontes primárias;
B: advogado do diabo; C: modelos nulos), mais leituras do autor da síntese
(marcadas [síntese]). Cada fonte diz como foi lida: **[lido]** texto ou trechos
substanciais; **[resumo]** só resumo ou extração automática; **[citação]** só a
referência, vista em outro texto. Nenhum artigo foi lido do começo ao fim por
uma pessoa.

## 1. O que a literatura já responde

**O R_b não separa uma bacia real de uma rede aleatória.**
- Kirchner 1993, *Geology* 21:591–594,
  doi:10.1130/0091-7613(1993)021<0591:SIOHSL>2.3.CO;2 [lido no PDF pelo agente
  A; os números abaixo **não foram conferidos** pelo auditor, que só achou o
  resumo]. Em
  9.800 redes topologicamente aleatórias (N₁ de 20 a 1.000), R_B = 3,8 ± 0,4,
  cobrindo a faixa natural de 3 a 5. Subconjuntos "não aleatórios" (cortes
  topológicos do próprio conjunto aleatório) têm médias de 3,6 a 3,9; detectar
  a diferença exigiria de 140 a 190 redes por grupo. Conclusão dele: as leis de
  Horton são em grande parte efeito da ordenação de Strahler e não indicam nem
  origem nem aleatoriedade.
- Tarboton 1996, *J. Hydrol.* 187:105–117 [lido, A e B]; Smart 1968 e 1978
  [lido parcial, A e B]; Werner 1975 [lido, A]: mesma conclusão sobre o R_b;
  os desvios da aleatoriedade aparecem em outras medidas (comprimento de links,
  links cis/trans, ramificação lateral).
- Costa-Cabral e Burges 1997, *WRR* 33:2179–2197, doi:10.1029/97WR01503
  [resumo, A, B e C]: preencher o espaço já produz aparência de topologia
  aleatória.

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
  0,19 sem a ordem 6. c correlaciona com o clima (r ≈ 0,4–0,6); a correlação some
  com limiares acima de ~0,3 km².
- Kovchegov, Zaliapin e Foufoula-Georgiou 2022, *Phys. Rev. E* 105:014301,
  doi:10.1103/PhysRevE.105.014301 [lido parcial]: o modelo aleatório "deviates
  from observations"; modelo crítico de Tokunaga com c ≈ 2,3 (R_B = 2c ≈ 4,6).
- Li, Seybold, Fu, Wu, Raymond, Kirchner et al., "Climate's influence on
  topography encoded in stream network topology and geometry", *Nature
  Communications* 17:3426 (2026), https://www.nature.com/articles/s41467-026-70200-0
  [extração automática da página publicada, síntese; **não conferido por um
  segundo leitor**]: redes de ordem 5 nos EUA (NHDPlus-HR, DEM de 10 m); a
  contagem varia entre versões: 16.322 (resumo publicado), 16.332 (resultados
  publicados), 17.021 (preprint Research Square rs-7474558, segundo o auditor),
  18.030 (resumo EGU24-6811). 73% auto-similares de Tokunaga. c com a aridez:
  ρ = 0,12 bruto e cerca de −0,06 parcial na ordem 5 (página publicada); o
  auditor leu −0,002 parcial na ordem 6 no preprint. Sem modelo nulo.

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
  doi:10.5194/esurf-13-1003-2025 [lido parcial, C]: a disposição do ruído
  inicial gera incerteza grande nas métricas de redes simuladas; recomendam
  centenas a milhares de realizações.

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
- Burd, Waymire e Winn 2000 (lido só como citação).
- Texto completo de Stark 1991.
- Os números de Kirchner 1993 (lidos só pelo agente A).
- Os coeficientes de Li et al. 2026 (lidos só por extração automática).
- Valores de c para árvore geradora uniforme e para OCN.

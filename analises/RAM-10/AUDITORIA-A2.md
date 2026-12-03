# RAM-10, afirmação A2: auditoria cega das fontes (03/12/2026)

Agente sem contexto (Claude Opus 5.5, operado pelo autor; não vota). Recebeu só
a pergunta original e o texto da A2 tal como estava, mais a `LITERATURA.md`
como estava; não sabia quem os escreveu nem como. Pedido: conferir cada fonte
nas fontes primárias, com atenção a três que ninguém tinha conferido (Kirchner
1993, Li et al. 2026, Morris e Roberts 2025), dizer se a afirmação se sustenta
e dar um veredito. Cerca de 10 minutos, só com busca e leitura na web
(WebSearch e WebFetch); uma página (Rinaldo et al. 2014, no PMC) não abriu.

**Veredito: APROVADO COM RESSALVAS DE TEXTO.** Todas as ressalvas foram
aplicadas no texto da A2 (`entries/RAM-10.yaml`) e na `LITERATURA.md` antes do
commit. Abaixo, o relatório em forma resumida, com os pontos que mudaram o texto.

## As três fontes que faltavam

- **Kirchner 1993**, *Geology* 21(7):591–594. Referência confere (OpenAlex,
  CrossRef). Acesso fechado; só o resumo foi lido. A conclusão confere: as
  relações de Horton descrevem praticamente todas as redes possíveis e não
  permitem concluir nada sobre origem ou estrutura (Tarboton 1996 resume do
  mesmo jeito). **Os números** (9.800 redes, R_B = 3,8 ± 0,4, 140 a 190 redes
  por grupo) **não são verificáveis**: não estão no resumo nem em trabalhos que
  o citam. As réplicas de 1994 não foram achadas; o debate é confirmado por
  Peckham e Gupta 1999, que citam Kirchner 1993 e Troutman e Karlinger 1994.
  Status: confere em parte.
- **Li et al. 2026**, *Nat. Commun.* 17:3426. Lidos a página publicada (em
  parte), o preprint rs-7474558 v1 e o resumo EGU24-6811. Contagens conferem
  (16.322 no resumo, 16.332 nos resultados, 73% auto-similares; 17.021 no
  preprint; 18.030 no EGU24; ordem 6: 3.454, das quais 2.417 auto-similares).
  ρ = 0,12 bruto e −0,06 parcial na ordem 5 conferem; −0,002 parcial no
  preprint, ordem não confirmada. Sem modelo nulo nem Shreve; sem valores
  numéricos de a e c no texto. Status: confere.
- **Morris e Roberts 2025**, *ESurf* 13(5):1003–1038. Texto lido em parte.
  Ruído por cor (branco, vermelho, azul) e modo de inserção; recomendam
  centenas a milhares de modelos. As métricas são de paisagem e drenagem
  (hipsometria, comprimento–área, Hack, χ, declividade–área), **não** de
  Strahler ou Tokunaga. Status: confere em parte.

## Outras fontes

| Fonte | Como foi lida | Status |
|---|---|---|
| Zanardo et al. 2013 | texto completo | confere (R_B 4,64 ± 0,19 só nas ordens 7–9, derivado de (a, c); não compara diretamente com Shreve) |
| Kovchegov et al. 2022 | texto parcial | confere em parte (c = 2,3 ajustado a uma única rede, Beaver Creek) |
| Peckham 1995 | resumo | confere |
| Peckham e Gupta 1999 | texto completo | confere |
| Dodds e Rothman 2000 | texto completo | confere |
| Tarboton 1996 | texto completo | confere em parte (não trata de cis/trans nem de links; Buck Creek R_B = 3,67, c = 2,89) |
| Smart 1978 | texto parcial | confere, com nuance (também rejeita o aleatório em magnitudes de sub-redes) |
| Smart 1968 | metadados | não verificável |
| Werner 1975 | texto completo | confere em parte (8 redes, sem análise estatística) |
| Costa-Cabral e Burges 1997 | resumo | **não confere**: o artigo é uma objeção parcial a Kirchner; a frase sobre preencher o espaço é da tese de Costa-Cabral |
| Burd, Waymire e Winn 2000 | metadados; conteúdo via Kovchegov e Zaliapin | confere em parte |
| Kovchegov e Zaliapin (Prob. Surveys) | texto parcial | confere |
| Norris, Turcotte e Rundle 2014 | texto completo | confere |
| Manna e Subramanian 1996 | texto completo | confere |
| Stark 1991 | metadados | confere em parte (só a referência) |
| Masek e Turcotte 1993, via Turcotte et al. 1998 | texto completo | confere |
| Scheidegger, via Dodds e Rothman 2001 | texto | confere |
| Rinaldo et al. 2014 | metadados | não verificável (conteúdo) |

## A afirmação

- "O R_b de uma bacia não a separa de redes aleatórias": sustentada em parte,
  **forte demais**. A favor: Kirchner (resumo), Tarboton, Smart 1978. Contra:
  Dodds e Rothman 2000, Costa-Cabral e Burges 1997, Peckham e Gupta 1999, e
  Smart 1978 em magnitudes de sub-redes. "Não separa" vale para uma bacia
  isolada; o desvio médio é efeito de conjunto.
- "R_b perto de 4,6 contra 4": sustentada, com escopo mais estreito (ordens 7
  a 9 em Zanardo; uma rede em Kovchegov; Buck Creek com 3,67; o 4 de Shreve é
  assintótico).
- "c perto de 2,3 a 2,7 contra 2, em DEM fino": sustentada em parte (2,6–2,7
  de Zanardo; 2,3 de uma rede; 2,5 de duas; Buck Creek com 2,89).
- Para o HydroRIVERS (limiar de ~10 km²) é extrapolação: Zanardo mostra que
  propriedades ligadas a c mudam com o limiar.

O texto novo da A2 é o texto substituto proposto pelo auditor, sem mudança de
sentido.

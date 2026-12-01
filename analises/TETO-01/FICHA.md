# TETO-01 — Teto de acerto de uma estimativa contínua julgada em faixas

**Status:** aberta · **Área:** probabilidade aplicada / previsão / metrologia
**Autor:** Leonardo Zuim Cantero · **Agente:** Claude (Anthropic) · **Desde:** out/2026
**Origem:** Projeto Celsius

## A pergunta
Qual é a equação mais geral para a probabilidade de uma estimativa contínua com erro cair
na mesma faixa discreta que o valor real? E qual família de casos ela cobre (faixas
desiguais, várias dimensões, tolerância de ±k faixas)?

## Forma geral (compilada em Lean, ver "Verificação formal"; caso gaussiano e forma espectral ainda não)
Com o erro e = estimativa − real (viés incluído), a faixa de largura Δ e o valor real
em posição uniforme dentro da faixa:

    P = E[ max(0, 1 − |e|/Δ) ] = ∫ p(e) · max(0, 1 − |e|/Δ) de   (p = densidade do erro, se houver)

Leitura: a média de um "triângulo" aplicado ao erro.
(Na fórmula gaussiana abaixo, f é a posição normalizada do valor real dentro da faixa, em [0, 1],
e Φ é a função de distribuição da normal padrão.)
- Caso gaussiano (e ~ N(β, σ²), ρ = σ/Δ, b = β/Δ):
      P*(ρ, b) = ∫₀¹ [ Φ((1 − f − b)/ρ) − Φ((−f − b)/ρ) ] df
- Forma espectral (φ = função característica do erro):
      P = (Δ/2π) ∫ φ(ω) · sinc²(ωΔ/2) dω,  com sinc(x) = sin(x)/x
- Hipóteses: posição do valor real uniforme dentro da faixa (razoável quando a variação
  do fenômeno é muito maior que Δ) e erro independente dessa posição. Sem a
  independência, P = E[...] não vale em geral.

## O que já é conhecido (beco sem saída registrado: originalidade)
A matemática de base não é nova:
- Probabilidade de má classificação perto de limites com erro de medição gaussiano:
  Burdick, Borror & Montgomery (2003), J. Quality Technology 35(4):342–354,
  doi:10.1080/00224065.2003.11980232.
- Arredondamento / dados agrupados: Sheppard (1897), Proc. London Math. Soc. 29:353–380,
  doi:10.1112/plms/s1-29.1.353.
- Avaliação de previsões em categorias ordenadas: Epstein (1969), J. Applied Meteorology
  8(6):985–987.
- Ideia irmã (falha de agregação: R² < 0 ⟺ MSE > Var(y); viés comum não se cancela na
  média): Bates & Granger (1969), doi:10.1057/jors.1969.103; Smith & Wallis (2009),
  doi:10.1111/j.1468-0084.2008.00541.x; Wang et al. (2023), doi:10.1016/j.ijforecast.2022.11.005;
  Welch & Goyal (2008), doi:10.1093/rfs/hhm014.

## O que foi verificado (pré-registro + reprodução independente)
Laboratório: temperatura máxima diária de 9 cidades, mar–out/2026 (~1.700 dias).
Previsões: Open-Meteo (ECMWF, GFS, ICON). Faixa real: mercados de previsão com faixas
de 1 °C (Polymarket). Previsões escritas e datadas antes de ver os dados (22–23/10/2026);
os dois testes foram refeitos do zero por um segundo programa em 26/10/2026, com as
mesmas classificações em todas as cidades.
- Teto gaussiano: 7 de 9 cidades compatíveis; ordem entre acerto previsto e observado
  com Spearman 0,967.
- Falha de agregação prevista ex ante pela variação natural: Singapura e Kuala Lumpur
  com R² negativo (IC 95% acima de 1); ordem entre variação e R² com Spearman −0,967.
- O teto gaussiano NÃO é um teto com caudas pesadas: Madrid, São Paulo e Tóquio o
  ultrapassaram depois da correção de viés (curtose de Madrid ≈ 6,8).

## Verificação formal em Lean (30/11/2026)

Arquivo: `analises/TETO-01/lean/Faros/Teto01.lean` (Lean v4.37.0-rc1, Mathlib
`cdb08df4ae069b7f33b0993a5042c7fb4d32b502`). Compilação verde no GitHub Actions:
https://github.com/zuimleo/faros/actions/runs/46549155094 (commit `3c05c7a`). O workflow recusa `sorry`, `admit`, `native_decide`, `axiom`, `skipKernelTC`,
`implemented_by`, `extern` e `unsafe`, e exige
que cada teorema listado dependa só de `propext`, `Classical.choice` e `Quot.sound`.

Modelo formalizado: o valor real `x` está numa faixa `[nΔ, nΔ+Δ)` (`n` inteiro qualquer,
`Δ > 0`), com posição uniforme dentro dela; a estimativa é `x + e`; acerto é
`⌊(x+e)/Δ⌋ = ⌊x/Δ⌋`. O erro `e` tem lei `μ` (no Lean, qualquer medida s-finita; o resultado só é uma probabilidade quando `μ` é de probabilidade) e é **independente da
posição** (no Lean, medida produto). Sem essa hipótese a fórmula não vale em geral (observação informal, fora do Lean); ela agora
consta do texto da A1.

| Teorema | O que prova |
|---|---|
| `lema_central` | Largura 1, faixa `[0,1)`, erro fixo `e`: medida do acerto = `max(0, 1−|e|)` |
| `lema_central_Δ` | Largura `Δ`, faixa `[0,Δ)`, erro fixo: medida = `max(0, Δ−|e|)` |
| `forma_geral` | Largura 1, faixa `[0,1)`, erro com lei `μ`: `P = ∫⁻ ofReal(max(0, 1−|e|)) dμ` |
| `acerto_qualquer_x` | Largura 1, redução determinística (sem medida): para todo real `x`, acertar a partir de `x` ⟺ acertar a partir de `frac(x) ∈ [0,1)` |
| `lema_central_faixa`, `forma_geral_faixa` | Igual aos anteriores, na faixa `[n, n+1)` com `n` inteiro qualquer |
| `lema_central_Δ_faixa` | Largura `Δ`, faixa `[nΔ, nΔ+Δ)`, erro fixo: medida = `max(0, Δ−|e|)` |
| `unifΔ_prob`, `unifΔFaixa_prob` | A uniforme normalizada em `[0,Δ)` e em `[nΔ, nΔ+Δ)` tem massa total 1 |
| `prob_acertoΔ`, `prob_acertoΔ_faixa` | Largura `Δ`, erro fixo: probabilidade = `max(0, 1−|e|/Δ)` |
| `forma_geral_Δ`, `forma_geral_Δ_faixa` | Largura `Δ`, qualquer faixa, erro com lei `μ`: `P = ∫⁻ ofReal(max(0, 1−|e|/Δ)) dμ` |

Passos que NÃO estão no Lean (padrão, mas informais aqui):
- o Lean dá o valor como `∫⁻ ofReal(max(0, 1−|e|/Δ)) dμ` (integral de Lebesgue com valores
  em [0, ∞]); a igualdade com a esperança `E[max(0, 1−|e|/Δ)]` (integral de Bochner, para
  `μ` de probabilidade e integrando entre 0 e 1) não foi formalizada;
- a passagem de uma lei `μ` qualquer para a forma com densidade `∫ p(e)·… de` não foi
  formalizada (o Lean é mais geral: não exige densidade);
- só a grade alinhada em 0 está coberta: faixas `[nΔ, nΔ+Δ)`. Grades deslocadas (por
  exemplo `[20,5; 21,5)`) não estão formalizadas literalmente.

### O que o Lean cobre em cada afirmação
- **A1: coberta em parte.** Coberta: a forma geral, na forma `P = ∫⁻ ofReal(max(0, 1 − |e|/Δ)) dμ`, para qualquer
  faixa `[nΔ, nΔ+Δ)`, qualquer largura `Δ > 0` e qualquer lei `μ` do erro (medida s-finita) independente da
  posição. Não coberto: o caso gaussiano `P*(ρ, b)`, a forma espectral com `sinc²` e os
  três passos informais listados acima.
- **A2: não coberta.** É empírica (dados de 9 cidades). Além disso, compara com o teto
  gaussiano, que não está formalizado.
- **A3: não coberta.** É empírica (falha de agregação em Singapura e Kuala Lumpur).
- **A4: não coberta.** É empírica (caudas pesadas em Madrid, São Paulo e Tóquio).

**Nível de verificação:** todas seguem em **V0**. Pelo protocolo, V1 exige um auditor que
reproduza o resultado, V2 exige quórum e V3 vem depois disso. Além do mais, a prova em Lean
cobre só uma parte da A1. O Lean entra como evidência da forma geral, à espera de auditoria.

## Perguntas em aberto
1. Demonstrar formalmente o caso gaussiano e a forma espectral. A forma geral já está
   compilada em Lean (seção acima).
2. Generalizar para faixas desiguais, posição não uniforme, d dimensões e tolerância ±k.
3. Caudas pesadas: só com σ não existe teto (erros concentrados perto de zero com raros
   erros enormes acertam quase sempre). Qual é o parâmetro de forma mínimo (curtose?
   família Student-t?) que devolve um teto útil?
4. O que pode ser contribuição real: prever ex ante, pela variação natural, onde a
   agregação falha. Já existe na literatura?

## Onde essas ideias já existiam (encontrado em 23/11/2026)

A matemática das duas ideias já estava formalizada, com outros nomes, em áreas que não
conversam entre si:

| Área | Nome lá | O que corresponde |
|---|---|---|
| Engenharia de qualidade | Análise de sistemas de medição (Gage R&R); probabilidade de má classificação perto do limite de tolerância | Ideia 1: a chance de uma peça medida com erro ser aprovada ou reprovada por engano é a mesma conta do teto. Nossa integral só faz a média sobre todas as posições dentro da faixa (Burdick, Borror & Montgomery, 2003) |
| Estatística clássica | Correções de Sheppard para dados agrupados | Ideia 1: efeito de arredondar uma variável contínua em classes de largura fixa (Sheppard, 1897) |
| Meteorologia | Skill score; Ranked Probability Score | Ideia 2: comparar a previsão com a climatologia (a média). Ideia 1: avaliar previsões em categorias ordenadas (Epstein, 1969) |
| Mercado financeiro | R² fora da amostra; "forecast combination puzzle" | Ideia 2: previsores do retorno da bolsa perdem para a média histórica (Welch & Goyal, 2008); a média simples de previsões costuma vencer combinações sofisticadas (Smith & Wallis, 2009) |
| Econometria | Combinação de previsões | Ideia 2: o viés comum não se cancela na média (Bates & Granger, 1969; revisão em Wang et al., 2023) |
| Aprendizado de máquina | Decomposição de ambiguidade de ensembles | Ideia 2: o erro do conjunto é o erro médio menos a diversidade; sem diversidade, juntar não ajuda (Krogh & Vedelsby, 1995) |
| Epistemologia social | Teoremas do júri com votantes correlacionados | Ideia 2: juntar opiniões que erram para o mesmo lado não converge para a verdade (Dietrich & Spiekermann, 2019) |

### Onde mais pode se aplicar (proposto, ainda não testado)
Qualquer medida contínua, com erro, julgada contra faixas ou limites fixos:
- Ambiente: classes de qualidade da água, balneabilidade de praias, alertas de
  branqueamento de corais, limiares em metodologias de crédito de carbono
  (cobertura de dossel, por exemplo).
- Sensores de baixo custo: qual a faixa mais fina que um sensor com erro σ consegue
  sustentar ("por que essa resolução e não outra?").
- Saúde: pontos de corte diagnósticos (pressão, glicemia) medidos com erro.
- Mercados com faixas ou ticks: mercados de previsão, opções binárias.
- Ideia 2 em qualquer lugar que junte modelos calibrados fora do seu domínio (por
  exemplo, "tropicalizar" modelos estrangeiros).

## Como chegamos até aqui
1. **O laboratório (2026).** Um robô que previa a faixa de 1 °C da temperatura máxima
   diária em mercados de previsão, juntando várias fontes meteorológicas e corrigindo
   o viés por cidade.
2. **As observações.** O acerto parecia ter um limite que não subia com fontes melhores.
   E em Singapura, onde a temperatura quase não varia, juntar mais fontes piorava.
3. **A formalização (com Claude).** Ideia 1: o teto de acerto depende só de ρ = σ/Δ
   (erro sobre largura da faixa) e do viés. Ideia 2: a média de previsões perde para
   "chutar a média" quando o erro quadrático passa da variação natural do lugar.
4. **O teste honesto (22–26/10/2026).** Previsões escritas e datadas por e-mail antes de
   ver os dados; teste com 7 meses de dados arquivados de 9 cidades; reprodução do zero
   por um segundo programa. A maior parte se confirmou, e as falhas foram registradas
   (Panamá; caudas pesadas em Madrid, São Paulo e Tóquio).
5. **A busca na literatura (23/11/2026).** Uma busca sistemática mostrou que a matemática
   de base já existia. Por que não achamos antes: procurávamos com o nosso vocabulário
   (teto, discretização, faixas), e os resultados moravam em áreas com outros nomes
   (Gage R&R, combinação de previsões, skill score). Lição registrada: buscar pelo
   mecanismo ("quem mais mede com erro e classifica em categorias?"), não pelo nome.
6. **A nova direção (30/11/2026).** Por sugestão de um professor de matemática aplicada:
   chegar à equação mais geral possível, com a gaussiana como caso particular. Esta
   pergunta (TETO-01) é esse passo.

## Arquivos de apoio
- `LEIA-ME_auditoria.md` — liga cada teste ao seu pré-registro e às evidências, com SHA-256.
- `teto_discretizacao_atualizado_v3.docx` — explicação completa, resultados e referências.
- `retrospectivo_T1_T2.py` — refaz os dois testes do zero (Python, só biblioteca padrão).
- `Pre-registro_Teorema2_2026-10-22.pdf` — a última seção é o pré-registro do teste retrospectivo
  do Teorema 2 (22/10/2026); a parte de cima é o da coleta prospectiva, que ainda não começou.
- `Pre-registro_Teorema1_2026-10-23.pdf` — e-mail de 23/10/2026 (a exportar e incluir).
- `celsius_resultados_retrospectivos_2026-10.xlsx` — só as abas Resultados_retrospectivo e Resultados_T1, valores idênticos aos da planilha original v13 (23/10/2026), sem fórmulas. A v13 completa fica com o autor, fora do repositório; o hash dela está no LEIA-ME.
- `lean/Faros/Teto01.lean` — prova em Lean da forma geral (ver seção "Verificação formal").
- `dados_retrospectivo.csv` / `resultados_retrospectivo.json` — gerados pelo script em 26/10/2026.

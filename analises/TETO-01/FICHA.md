# TETO-01 — Teto de acerto de uma estimativa contínua julgada em faixas

**Status:** aberta · **Área:** probabilidade aplicada / previsão / metrologia
**Autor:** L. Z. C. · **Agente:** Claude (Anthropic) · **Desde:** out/2026
**Origem:** Projeto Celsius

## A pergunta
Qual é a equação mais geral para a probabilidade de uma estimativa contínua com erro cair
na mesma faixa discreta que o valor real? E qual família de casos ela cobre (faixas
desiguais, várias dimensões, tolerância de ±k faixas)?

## Forma geral (compilada em Lean; caso gaussiano compilado em 03/12/2026; forma espectral ainda não; ver "Verificação formal")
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

## O que foi testado (pré-registro + reprodução independente)
Laboratório: temperatura máxima diária de 9 cidades, fev–out/2026 (~1.700 dias).
Previsões: Open-Meteo (ECMWF, GFS, ICON). Faixa real: mercados de previsão com faixas de 1 °C
(Polymarket). Pré-registros por e-mail (T2: 22/10; T1: 23/10, fora do repositório, escrito já
conhecendo viés e RMSE por cidade, não as taxas de acerto); refeitos por outro programa em 26/10.
- Teto gaussiano: 7 de 9 cidades compatíveis; Spearman 0,967 entre acerto e P*.
- Agregação: a ordem pré-registrada (Spearman negativo entre σ_sys e a razão RMSE²/σ²_sys)
  saiu com −0,967 (ou seja, +0,967 entre σ_sys e R²). Singapura e Kuala Lumpur deram R²
  negativo (IC 95% da razão acima de 1); o pré-registro esperava "perto de 1", não negativo.
- Caudas pesadas: Madrid (curtose em excesso 6,76) ultrapassou o teto depois da correção de
  viés; São Paulo e Tóquio também, mas conforme as convenções (LEIA-ME §4; Tóquio
  tem curtose em excesso 0,85, abaixo do critério H4 > 1).

## Verificação formal em Lean (30/11/2026)

Arquivo: `analises/TETO-01/lean/Faros/Teto01.lean` (Lean v4.37.0-rc1, Mathlib
`cdb08df4ae069b7f33b0993a5042c7fb4d32b502`). Compilação verde no GitHub Actions:
https://github.com/farosscience/faros/actions/runs/46549155094 (commit `3c05c7a`) [SUPERADO: desde 07/12/2026, execução 47906672986 no commit `d4ada26`, ver a última nota deste parágrafo]. Nota de 07/12/2026: o `3c05c7a` ficou fora da `main` com a reescrita do histórico; o mesmo `Teto01.lean` (blob `1231ee27`, e a mesma árvore `analises/TETO-01/lean`) está na `main` em `d4ada26`, e a execução verde mais próxima na `main` é [SUPERADO: o próprio `d4ada26` tem execução desde 07/12/2026] https://github.com/farosscience/faros/actions/runs/46792659095 (commit `8300dd2`, mesma árvore e mesmo workflow). O `enunciado_formal` da A5 continua em `3c05c7a` [SUPERADO]; ver a nota datada na evidência da A5. Nota de 07/12/2026, escrita por volta das 17h10: o Lean rodou no próprio `d4ada26` (execução #14, 20:02–20:04 UTC, https://github.com/farosscience/faros/actions/runs/47906672986, 13/13 axiomas padrão), e o `enunciado_formal` da A5 passou para `d4ada26`. Trechos dos logs em `execucoes-lean/`. O workflow recusa `sorry`, `admit`, `native_decide`, `axiom`, `skipKernelTC`,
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

A tabela é um recorte: o arquivo tem também lemas auxiliares (por exemplo `acerto_eq_Ico`,
`comprimento`) e os teoremas do caso gaussiano, na seção abaixo.

Passos que NÃO estão no Lean (padrão, mas informais aqui):
- o Lean dá o valor como `∫⁻ ofReal(max(0, 1−|e|/Δ)) dμ` (integral de Lebesgue com valores
  em [0, ∞]); a igualdade com a esperança `E[max(0, 1−|e|/Δ)]` (integral de Bochner, para
  `μ` de probabilidade e integrando entre 0 e 1) não foi formalizada;
- a passagem de uma lei `μ` qualquer para a forma com densidade `∫ p(e)·… de` não foi
  formalizada (o Lean é mais geral: não exige densidade);
- só a grade alinhada em 0 está coberta: faixas `[nΔ, nΔ+Δ)`. Grades deslocadas (por
  exemplo `[20,5; 21,5)`) não estão formalizadas literalmente.

### Caso gaussiano (03/12/2026)

No mesmo arquivo, com os mesmos controles do workflow (sem `sorry`, `#print axioms` para cada
teorema novo, só `propext`, `Classical.choice` e `Quot.sound`). Compilação verde no GitHub
Actions: https://github.com/farosscience/faros/actions/runs/47034296473 (commit `53971a4`, main).

Definições: `Φ x = cdf (gaussianReal 0 1) x`, a função de distribuição da normal padrão da
Mathlib (a `gaussianReal` da Mathlib é definida pela densidade gaussiana); e
`Pstar ρ b = ∫ f in 0..1, (Φ((1 − f − b)/ρ) − Φ((−f − b)/ρ))`, integral real (intervalar) da
Mathlib. A variância entra na `gaussianReal` como `σ²`, então `σ` é o desvio-padrão.

| Teorema | O que prova |
|---|---|
| `forma_geral_Δ_fatias` | Faixa `[0,Δ)`, erro com qualquer medida s-finita `μ`: a medida produto do acerto é `∫⁻ f ∈ [0,1), μ([−fΔ, (1−f)Δ)) df` (forma intermediária, sem gaussiana) |
| `gauss_Ico` | `e ~ N(β, σ²)`, `σ > 0`: `P(a ≤ e < c) = Φ((c−β)/σ) − Φ((a−β)/σ)` (em `[0, ∞]`, via `ofReal`) |
| `acerto_gaussiano_lintegral` | Faixa `[0,Δ)`, erro `N(β, σ²)`: a medida produto do acerto é `∫⁻ f ∈ [0,1), ofReal(Φ((1−f−b)/ρ) − Φ((−f−b)/ρ))`, com `ρ = σ/Δ`, `b = β/Δ` |
| `acerto_gaussiano`, `acerto_gaussiano_faixa` | Faixa `[0,Δ)` e faixa `[nΔ, nΔ+Δ)`: a medida produto do acerto é `ofReal(Pstar (σ/Δ) (β/Δ))` |
| `acerto_gaussiano_real`, `acerto_gaussiano_faixa_real` | O mesmo como número real: `(medida do acerto).toReal = Pstar (σ/Δ) (β/Δ)` |

Hipóteses dos teoremas `acerto_gaussiano*`: `Δ > 0`, `σ > 0`, `β` real (e `n` inteiro nas
versões `_faixa`); posição com a uniforme normalizada da faixa; erro independente da posição
no sentido da medida produto; acerto por `⌊(x+e)/Δ⌋ = ⌊x/Δ⌋`. `forma_geral_Δ_fatias` vale
para qualquer medida s-finita `μ` (sem `σ` nem `β`); `gauss_Ico` é só sobre a gaussiana. Auxiliares: `measurableSet_acerto`, `acerto_div_iff`, `fatia_acerto`,
`acertoPar`, `measurableSet_acertoPar`, `measurable_acerto_par`, `Φ_mono`, `gauss_preimage`,
`preimage_afim_Ico`, `gauss01_Ico`, `integrando_nonneg`, `Pstar_nonneg`.

O que esses teoremas **não** dizem:
- nada sobre `σ = 0` (erro sem dispersão), que fica de fora;
- que `f` é a posição normalizada do valor real dentro da faixa: no enunciado, `f` é só a
  variável de integração (a leitura vem da prova, via `lema_central`, e da fórmula da A1);
- uma fórmula explícita para `Φ` (integral de `e^{−t²/2}/√(2π)`): o arquivo usa a cdf da
  normal padrão da Mathlib;
- que a medida produto tem massa 1 (não é enunciado; as duas medidas são de probabilidade
  pela Mathlib e por `unifΔFaixa_prob`, mas nenhum teorema do arquivo diz isso do produto);
- a passagem de variáveis aleatórias independentes para a medida produto, faixa aleatória,
  grades deslocadas e outra convenção de fronteira (as mesmas lacunas da forma geral);
- que `P*` é um "teto" (cota máxima do acerto de qualquer estimador): o Lean só dá o valor
  do acerto neste modelo;
- nada sobre o cálculo numérico de `P*` no script da T1 nem sobre como `β` e `σ` são
  estimados dos dados (o script usa viés e desvio-padrão do erro, com Δ = 1 °C).

No caso gaussiano o valor sai como integral real em `f` (`Pstar`, e `toReal` da medida igual
a ela). A identificação com `E[max(0, 1 − |e|/Δ)]` como integral de Bochner em `e`, que falta
na forma geral, continua não formalizada também aqui.

A parte formal do caso gaussiano tem afirmação própria desde 03/12/2026, a **A6** (texto em
`entries/TETO-01.yaml`, `enunciado_formal` no commit `53971a4`), com kit de leitura em
`kit-auditoria-A6/`, no molde da A5. Em V0, 0 votos.

### O que o Lean cobre em cada afirmação
- **A1: coberta em parte.** Coberta: a forma geral, na forma `P = ∫⁻ ofReal(max(0, 1 − |e|/Δ)) dμ`, para qualquer
  faixa `[nΔ, nΔ+Δ)`, qualquer largura `Δ > 0` e qualquer lei `μ` do erro (medida s-finita) independente da
  posição. Coberto também (03/12/2026): o caso gaussiano `P*(ρ, b)`, como número real, para
  `σ > 0` e qualquer faixa `[nΔ, nΔ+Δ)`, no modelo da medida produto, com as ressalvas da
  seção "Caso gaussiano". Não coberto: a forma espectral com `sinc²`, os três passos
  informais listados acima (para a forma geral) e as ressalvas do caso gaussiano.
- **A2: não coberta.** É empírica (dados de 9 cidades). A fórmula do teto gaussiano `P*`
  está provada em Lean desde 03/12/2026, mas a comparação com os dados não é matemática.
- **A3: não coberta.** É empírica (falha de agregação em Singapura e Kuala Lumpur).
- **A4: não coberta.** É empírica (caudas pesadas em Madrid, São Paulo e Tóquio).

**Nível de verificação:** a **A5** está em **V1** desde 04/12/2026 (compilação no Actions mais a AU3, leitura cega que confirma); desde 09/12/2026, com a AU4, 2 de 3 leituras cegas, todas confirmando; desde 10/12/2026, com a AU6 (Claude Sonnet 5.5, confirma), 3 de 3 leituras cegas que confirmam: quórum cumprido, e a A5 passou a **V2** e a confirmada em 10/12/2026 (primeira V2 do Faros; PROTOCOLO, "Regras de decisão" e "Afirmações provadas em Lean"). **Acréscimo de 15/12/2026** (decisão do autor às 9h34, aplicada na main por volta das 15h35): a AU6 deixou de contar pela regra uniforme do AUDITAR, item 3a (tentativa refeita depois de ver a etapa 2 de uma tentativa anterior não conta), depois da auditoria externa do GPT (B1, `analises/AUDITORIA-PROJETO-2026-12-15.md`); a A5 voltou a **V1** e a registrada, com 2 de 3 (AU3 e AU4). O registro da AU6 fica inteiro. A V3 não foi pedida; a **A6** está em **V1** desde 10/12/2026 (compilação no Actions 47034296473 no commit 53971a4 mais a AU5, leitura cega que confirma, feita com a versão em inglês do kit; 1 de 3 leituras cegas; desde 10/12/2026, com a AU7, GPT, kit em português, com ressalvas, 2 de 3, ambas GPT, e continua em V1 até o quórum); as outras seguem em **V0**. A AU5 apontou, como observação, que o comentário de gauss_Ico omite a condição a ≤ c (o enunciado formal não precisa dela, por causa do ofReal); o .lean não mudou. Pelo protocolo, V1 exige um auditor que
reproduza o resultado, V2 exige quórum e V3 vem depois disso. Além do mais, a prova em Lean
cobre só uma parte da A1 (falta a forma espectral). O Lean entra como evidência da forma geral
e do caso gaussiano, à espera de auditoria externa; a prova do caso gaussiano ainda não foi
lida por ninguém de fora, e nenhum nível mudou com ela.

## Perguntas em aberto
1. Demonstrar formalmente a forma espectral. A forma geral e o caso gaussiano já estão
   compilados em Lean (seção acima).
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

### Onde mais a conta poderia valer (hipótese, nada testado)
Casos com a mesma estrutura (medida contínua, com erro, julgada contra faixas ou limites fixos):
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
4. **Teste retrospectivo pré-registrado (22–26/10/2026).** Pré-registros por e-mail; teste
   com dados arquivados de 9 cidades; reprodução do zero por um segundo programa. Resultados
   e falhas na seção "O que foi testado" (Panamá; Singapura e Kuala Lumpur fora do previsto;
   tetos ultrapassados em Madrid e, na borda, em São Paulo e Tóquio).
5. **A busca na literatura (23/11/2026).** Uma busca sistemática mostrou que a matemática
   de base já existia. Por que não foi achada antes: a busca usava o vocabulário do projeto
   (teto, discretização, faixas), e os resultados moravam em áreas com outros nomes
   (Gage R&R, combinação de previsões, skill score). Lição registrada: buscar pelo
   mecanismo ("quem mais mede com erro e classifica em categorias?"), não pelo nome.
6. **A nova direção (30/11/2026).** Por sugestão de um professor de matemática aplicada:
   chegar à equação mais geral possível, com a gaussiana como caso particular. Esta
   pergunta (TETO-01) é esse passo.

## Arquivos de apoio
- `LEIA-ME_auditoria.md` — liga cada teste ao seu pré-registro e às evidências, com SHA-256.
- `teto_discretizacao_atualizado_v3.docx` — explicação completa (fica com o autor, fora do repositório; hash no LEIA-ME).
- `retrospectivo_T1_T2.py` — refaz os dois testes do zero (Python, só biblioteca padrão).
- `Pre-registro_Teorema2_2026-10-22.pdf` — a última seção é o pré-registro do teste retrospectivo
  do Teorema 2 (22/10/2026); a parte de cima é o da coleta prospectiva, que ainda não começou.
- `Pre-registro_Teorema1_2026-10-23.pdf` — e-mail de 23/10/2026: AINDA NÃO ESTÁ no repositório.
- `celsius_resultados_retrospectivos_2026-10.xlsx` — só as abas Resultados_retrospectivo e Resultados_T1, valores idênticos aos da planilha original v13 (23/10/2026), sem fórmulas. A v13 completa fica com o autor, fora do repositório; o hash dela está no LEIA-ME.
- `lean/Faros/Teto01.lean` — prova em Lean da forma geral e do caso gaussiano (ver seção "Verificação formal").
- `reexecucao/dados_retrospectivo.csv` / `reexecucao/resultados_retrospectivo.json` — regerados pelo script no GitHub Actions em 30/11/2026 (ver `reexecucao/LEIA.md`).

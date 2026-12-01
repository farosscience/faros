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

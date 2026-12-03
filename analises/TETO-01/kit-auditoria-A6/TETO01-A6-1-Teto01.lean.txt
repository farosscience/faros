import Mathlib

/-!
# TETO-01 — lema central e forma geral (Faros)

Normalização: faixas de largura 1. A faixa de um real `x` é `⌊x⌋`.
O caso de largura `Δ > 0` sai trocando `e` por `e / Δ` (ver `lema_central_Δ`).

Modelo:
* o valor real tem posição `u` uniforme em `[0,1)` dentro da sua faixa;
* a estimativa é `u + e`, com erro `e`;
* acerto = a estimativa cai na mesma faixa: `⌊u + e⌋ = ⌊u⌋`.

Afirmações formalizadas:
1. `lema_central`: para erro fixo `e`, a probabilidade de acerto é `max 0 (1 - |e|)`.
2. `forma_geral`: se o erro tem lei `μ`, independente da posição, a probabilidade de
   acerto é `∫⁻ e, max 0 (1 - |e|) ∂μ` (Tonelli via `Measure.prod_apply_symm`).
3. Qualquer faixa (`acerto_qualquer_x`, `lema_central_faixa`, `forma_geral_faixa`,
   `lema_central_Δ_faixa`): deslocar por um inteiro não muda o acerto.
4. Largura `Δ` em probabilidade (`unifΔ_prob`, `prob_acertoΔ`, `forma_geral_Δ`), com a lei
   uniforme normalizada em `[0,Δ)`, e em qualquer faixa `[nΔ, nΔ+Δ)` (`unifΔFaixa_prob`,
   `prob_acertoΔ_faixa`, `forma_geral_Δ_faixa`).
5. Corolário gaussiano (03/12/2026): forma intermediária para qualquer lei
   (`forma_geral_Δ_fatias`) e, com erro `gaussianReal β σ²` e `σ > 0`, o valor
   `P*(σ/Δ, β/Δ)` (`acerto_gaussiano`, `acerto_gaussiano_real`, `acerto_gaussiano_faixa`,
   `acerto_gaussiano_faixa_real`). Como nas formas gerais, o enunciado é sobre a medida
   produto do conjunto de acerto.
-/

open MeasureTheory Set

namespace Faros.Teto01

/-- Posições `u ∈ [0,1)` para as quais a estimativa `u + e` cai na mesma faixa de `u`. -/
def acerto (e : ℝ) : Set ℝ := {u | u ∈ Ico (0 : ℝ) 1 ∧ ⌊u + e⌋ = ⌊u⌋}

/-- O conjunto de acerto é um intervalo. -/
theorem acerto_eq_Ico (e : ℝ) : acerto e = Ico (max 0 (-e)) (min 1 (1 - e)) := by
  ext u
  simp only [acerto, mem_ofPred_eq, mem_Ico, max_le_iff, lt_min_iff]
  constructor
  · rintro ⟨⟨h0, h1⟩, hf⟩
    rw [Int.floor_eq_zero_iff.mpr (mem_Ico.mpr ⟨h0, h1⟩), Int.floor_eq_zero_iff,
      mem_Ico] at hf
    exact ⟨⟨h0, by linarith [hf.1]⟩, h1, by linarith [hf.2]⟩
  · rintro ⟨⟨h0, he⟩, h1, he'⟩
    refine ⟨⟨h0, h1⟩, ?_⟩
    rw [Int.floor_eq_zero_iff.mpr (mem_Ico.mpr ⟨h0, h1⟩), Int.floor_eq_zero_iff, mem_Ico]
    constructor <;> linarith

/-- O comprimento do intervalo de acerto é `1 - |e|` (pode ser negativo). -/
theorem comprimento (e : ℝ) : min 1 (1 - e) - max 0 (-e) = 1 - |e| := by
  rcases le_total 0 e with h | h
  · have h1 : min 1 (1 - e) = 1 - e := min_eq_right (by linarith)
    have h2 : max 0 (-e) = 0 := max_eq_left (by linarith)
    have h3 : |e| = e := abs_of_nonneg h
    linarith
  · have h1 : min 1 (1 - e) = 1 := min_eq_left (by linarith)
    have h2 : max 0 (-e) = -e := max_eq_right (by linarith)
    have h3 : |e| = -e := abs_of_nonpos h
    linarith

/-- **Lema central.** Com posição uniforme em `[0,1)` e erro fixo `e`,
a medida do conjunto de acerto é `max 0 (1 - |e|)`. -/
theorem lema_central (e : ℝ) :
    volume (acerto e) = ENNReal.ofReal (max 0 (1 - |e|)) := by
  rw [acerto_eq_Ico, Real.volume_Ico, comprimento]
  rcases le_total 0 (1 - |e|) with h | h
  · rw [max_eq_right h]
  · rw [max_eq_left h, ENNReal.ofReal_zero, ENNReal.ofReal_of_nonpos h]

/-- A mesma afirmação escrita com a lei uniforme em `[0,1)` (uma medida de probabilidade). -/
theorem prob_acerto (e : ℝ) :
    (volume.restrict (Ico (0 : ℝ) 1)) {u | ⌊u + e⌋ = ⌊u⌋}
      = ENNReal.ofReal (max 0 (1 - |e|)) := by
  rw [Measure.restrict_apply' measurableSet_Ico]
  have hset : {u : ℝ | ⌊u + e⌋ = ⌊u⌋} ∩ Ico 0 1 = acerto e := by
    ext u
    simp only [acerto, mem_inter_iff, mem_ofPred_eq]
    exact and_comm
  rw [hset, lema_central]

/-! ## Faixas de largura `Δ > 0` (enunciado direto, sem normalizar)

A faixa de `x` é `⌊x / Δ⌋`; a posição `v` é uniforme em `[0, Δ)`.
A lei uniforme em `[0, Δ)` tem densidade `1/Δ`, então a probabilidade de acerto é
`max 0 (Δ - |e|) / Δ = max 0 (1 - |e|/Δ)`. -/

/-- Posições `v ∈ [0,Δ)` em que a estimativa `v + e` cai na mesma faixa de largura `Δ`. -/
def acertoΔ (Δ e : ℝ) : Set ℝ := {v | v ∈ Ico (0 : ℝ) Δ ∧ ⌊(v + e) / Δ⌋ = ⌊v / Δ⌋}

theorem floor_div_eq_zero_iff {Δ : ℝ} (hΔ : 0 < Δ) (x : ℝ) :
    ⌊x / Δ⌋ = 0 ↔ 0 ≤ x ∧ x < Δ := by
  rw [Int.floor_eq_zero_iff, mem_Ico, div_lt_one hΔ]
  constructor
  · rintro ⟨h1, h2⟩
    refine ⟨?_, h2⟩
    by_contra hx
    push Not at hx
    have := div_neg_of_neg_of_pos hx hΔ
    linarith
  · rintro ⟨h1, h2⟩
    exact ⟨div_nonneg h1 hΔ.le, h2⟩

theorem acertoΔ_eq_Ico {Δ : ℝ} (hΔ : 0 < Δ) (e : ℝ) :
    acertoΔ Δ e = Ico (max 0 (-e)) (min Δ (Δ - e)) := by
  have key := floor_div_eq_zero_iff hΔ
  ext v
  simp only [acertoΔ, mem_ofPred_eq, mem_Ico, max_le_iff, lt_min_iff]
  constructor
  · rintro ⟨⟨h0, h1⟩, hf⟩
    rw [(key v).mpr ⟨h0, h1⟩, key] at hf
    exact ⟨⟨h0, by linarith [hf.1]⟩, h1, by linarith [hf.2]⟩
  · rintro ⟨⟨h0, he⟩, h1, he'⟩
    refine ⟨⟨h0, h1⟩, ?_⟩
    rw [(key v).mpr ⟨h0, h1⟩, key]
    constructor <;> linarith

theorem comprimentoΔ (Δ e : ℝ) : min Δ (Δ - e) - max 0 (-e) = Δ - |e| := by
  rcases le_total 0 e with h | h
  · have h1 : min Δ (Δ - e) = Δ - e := min_eq_right (by linarith)
    have h2 : max 0 (-e) = 0 := max_eq_left (by linarith)
    have h3 : |e| = e := abs_of_nonneg h
    linarith
  · have h1 : min Δ (Δ - e) = Δ := min_eq_left (by linarith)
    have h2 : max 0 (-e) = -e := max_eq_right (by linarith)
    have h3 : |e| = -e := abs_of_nonpos h
    linarith

/-- **Lema central, largura `Δ`.** A medida do conjunto de acerto em `[0,Δ)` é
`max 0 (Δ - |e|)`; dividida por `Δ`, dá a probabilidade `max 0 (1 - |e|/Δ)`. -/
theorem lema_central_Δ {Δ : ℝ} (hΔ : 0 < Δ) (e : ℝ) :
    volume (acertoΔ Δ e) = ENNReal.ofReal (max 0 (Δ - |e|)) := by
  rw [acertoΔ_eq_Ico hΔ, Real.volume_Ico, comprimentoΔ]
  rcases le_total 0 (Δ - |e|) with h | h
  · rw [max_eq_right h]
  · rw [max_eq_left h, ENNReal.ofReal_zero, ENNReal.ofReal_of_nonpos h]

/-- **Forma geral.** Posição uniforme em `[0,1)` e erro com lei `μ`, independentes
(medida produto): a probabilidade de acerto é `E[max 0 (1 - |e|)]`. -/
theorem forma_geral (μ : Measure ℝ) [SFinite μ] :
    ((volume.restrict (Ico (0 : ℝ) 1)).prod μ) {p : ℝ × ℝ | ⌊p.1 + p.2⌋ = ⌊p.1⌋}
      = ∫⁻ e, ENNReal.ofReal (max 0 (1 - |e|)) ∂μ := by
  have hf : Measurable fun p : ℝ × ℝ => ⌊p.1 + p.2⌋ :=
    Int.measurable_floor.comp (measurable_fst.add measurable_snd)
  have hg : Measurable fun p : ℝ × ℝ => ⌊p.1⌋ := Int.measurable_floor.comp measurable_fst
  -- O conjunto de acerto é a união enumerável, sobre as faixas n ∈ ℤ, de {faixa(u+e) = n = faixa(u)}.
  have hS : MeasurableSet {p : ℝ × ℝ | ⌊p.1 + p.2⌋ = ⌊p.1⌋} := by
    have h : {p : ℝ × ℝ | ⌊p.1 + p.2⌋ = ⌊p.1⌋} = ⋃ n : ℤ,
        ((fun p : ℝ × ℝ => ⌊p.1 + p.2⌋) ⁻¹' {n} ∩ (fun p : ℝ × ℝ => ⌊p.1⌋) ⁻¹' {n}) := by
      ext p
      simp only [mem_ofPred_eq, mem_iUnion, mem_inter_iff, mem_preimage, mem_singleton_iff]
      exact ⟨fun h => ⟨⌊p.1⌋, h, rfl⟩, fun ⟨n, h1, h2⟩ => h1.trans h2.symm⟩
    rw [h]
    exact MeasurableSet.iUnion fun n =>
      (hf (measurableSet_singleton n)).inter (hg (measurableSet_singleton n))
  rw [Measure.prod_apply_symm hS]
  exact lintegral_congr fun e => prob_acerto e

/-! ## Qualquer posição: deslocar por um inteiro não muda o acerto

Até aqui a faixa era `[0,1)` (ou `[0,Δ)`). Os teoremas abaixo mostram que nada muda
para a faixa `[n, n+1)` (ou `[nΔ, nΔ+Δ)`) com `n ∈ ℤ` qualquer, e que todo real `x` se
reduz à sua posição `Int.fract x ∈ [0,1)` dentro da própria faixa. -/

/-- Deslocar posição e estimativa pelo mesmo inteiro `n` não muda o acerto. -/
theorem acerto_desloca (n : ℤ) (u e : ℝ) :
    ⌊(u + n) + e⌋ = ⌊u + n⌋ ↔ ⌊u + e⌋ = ⌊u⌋ := by
  rw [add_right_comm, Int.floor_add_intCast, Int.floor_add_intCast, add_left_inj]

/-- Para um real `x` qualquer, o acerto depende só da posição `Int.fract x ∈ [0,1)`. -/
theorem acerto_qualquer_x (x e : ℝ) :
    ⌊x + e⌋ = ⌊x⌋ ↔ ⌊Int.fract x + e⌋ = ⌊Int.fract x⌋ := by
  have h := acerto_desloca ⌊x⌋ (Int.fract x) e
  rwa [Int.fract_add_floor] at h

/-- Posições `x` na faixa `[n, n+1)` em que a estimativa `x + e` cai na mesma faixa. -/
def acertoFaixa (n : ℤ) (e : ℝ) : Set ℝ :=
  {x | x ∈ Ico (n : ℝ) (n + 1) ∧ ⌊x + e⌋ = ⌊x⌋}

theorem acerto_eq_preimage (n : ℤ) (e : ℝ) :
    acerto e = (fun u => u + (n : ℝ)) ⁻¹' acertoFaixa n e := by
  ext u
  simp only [acerto, acertoFaixa, mem_preimage, mem_ofPred_eq, mem_Ico, acerto_desloca]
  constructor
  · rintro ⟨⟨h0, h1⟩, hf⟩
    exact ⟨⟨by linarith, by linarith⟩, hf⟩
  · rintro ⟨⟨h0, h1⟩, hf⟩
    exact ⟨⟨by linarith, by linarith⟩, hf⟩

/-- **Lema central em qualquer faixa.** Na faixa `[n, n+1)`, `n ∈ ℤ` qualquer, a medida do
conjunto de acerto também é `max 0 (1 - |e|)`. -/
theorem lema_central_faixa (n : ℤ) (e : ℝ) :
    volume (acertoFaixa n e) = ENNReal.ofReal (max 0 (1 - |e|)) := by
  rw [← lema_central e, acerto_eq_preimage n e, measure_preimage_add_right]

/-- **Forma geral em qualquer faixa.** Posição uniforme em `[n, n+1)` e erro com lei `μ`,
independentes: a probabilidade de acerto é `E[max 0 (1 - |e|)]`. -/
theorem forma_geral_faixa (n : ℤ) (μ : Measure ℝ) [SFinite μ] :
    ((volume.restrict (Ico (n : ℝ) (n + 1))).prod μ) {p : ℝ × ℝ | ⌊p.1 + p.2⌋ = ⌊p.1⌋}
      = ∫⁻ e, ENNReal.ofReal (max 0 (1 - |e|)) ∂μ := by
  have hf : Measurable fun p : ℝ × ℝ => ⌊p.1 + p.2⌋ :=
    Int.measurable_floor.comp (measurable_fst.add measurable_snd)
  have hg : Measurable fun p : ℝ × ℝ => ⌊p.1⌋ := Int.measurable_floor.comp measurable_fst
  have hS : MeasurableSet {p : ℝ × ℝ | ⌊p.1 + p.2⌋ = ⌊p.1⌋} := by
    have h : {p : ℝ × ℝ | ⌊p.1 + p.2⌋ = ⌊p.1⌋} = ⋃ m : ℤ,
        ((fun p : ℝ × ℝ => ⌊p.1 + p.2⌋) ⁻¹' {m} ∩ (fun p : ℝ × ℝ => ⌊p.1⌋) ⁻¹' {m}) := by
      ext p
      simp only [mem_ofPred_eq, mem_iUnion, mem_inter_iff, mem_preimage, mem_singleton_iff]
      exact ⟨fun h => ⟨⌊p.1⌋, h, rfl⟩, fun ⟨m, h1, h2⟩ => h1.trans h2.symm⟩
    rw [h]
    exact MeasurableSet.iUnion fun m =>
      (hf (measurableSet_singleton m)).inter (hg (measurableSet_singleton m))
  rw [Measure.prod_apply_symm hS]
  refine lintegral_congr fun e => ?_
  rw [Measure.restrict_apply' measurableSet_Ico]
  have hset : {u : ℝ | ⌊u + e⌋ = ⌊u⌋} ∩ Ico (n : ℝ) (n + 1) = acertoFaixa n e := by
    ext u
    simp only [acertoFaixa, mem_inter_iff, mem_ofPred_eq]
    exact and_comm
  exact (congrArg volume hset).trans (lema_central_faixa n e)

/-- Largura `Δ`: deslocar posição e estimativa por `n·Δ`, `n ∈ ℤ`, não muda o acerto. -/
theorem acertoΔ_desloca {Δ : ℝ} (hΔ : 0 < Δ) (n : ℤ) (v e : ℝ) :
    ⌊((v + n * Δ) + e) / Δ⌋ = ⌊(v + n * Δ) / Δ⌋ ↔ ⌊(v + e) / Δ⌋ = ⌊v / Δ⌋ := by
  have h1 : ((v + n * Δ) + e) / Δ = (v + e) / Δ + n := by
    rw [add_right_comm, add_div, mul_div_assoc, div_self hΔ.ne', mul_one]
  have h2 : (v + n * Δ) / Δ = v / Δ + n := by
    rw [add_div, mul_div_assoc, div_self hΔ.ne', mul_one]
  rw [h1, h2, Int.floor_add_intCast, Int.floor_add_intCast, add_left_inj]

/-- Posições `x` na faixa `[nΔ, nΔ + Δ)` em que a estimativa `x + e` cai na mesma faixa. -/
def acertoΔFaixa (Δ : ℝ) (n : ℤ) (e : ℝ) : Set ℝ :=
  {x | x ∈ Ico ((n : ℝ) * Δ) (n * Δ + Δ) ∧ ⌊(x + e) / Δ⌋ = ⌊x / Δ⌋}

theorem acertoΔ_eq_preimage {Δ : ℝ} (hΔ : 0 < Δ) (n : ℤ) (e : ℝ) :
    acertoΔ Δ e = (fun v => v + (n : ℝ) * Δ) ⁻¹' acertoΔFaixa Δ n e := by
  ext v
  simp only [acertoΔ, acertoΔFaixa, mem_preimage, mem_ofPred_eq, mem_Ico,
    acertoΔ_desloca hΔ]
  constructor
  · rintro ⟨⟨h0, h1⟩, hf⟩
    exact ⟨⟨by linarith, by linarith⟩, hf⟩
  · rintro ⟨⟨h0, h1⟩, hf⟩
    exact ⟨⟨by linarith, by linarith⟩, hf⟩

/-- **Lema central, largura `Δ`, em qualquer faixa** `[nΔ, nΔ + Δ)`: a medida do conjunto
de acerto é `max 0 (Δ - |e|)`. -/
theorem lema_central_Δ_faixa {Δ : ℝ} (hΔ : 0 < Δ) (n : ℤ) (e : ℝ) :
    volume (acertoΔFaixa Δ n e) = ENNReal.ofReal (max 0 (Δ - |e|)) := by
  rw [← lema_central_Δ hΔ e, acertoΔ_eq_preimage hΔ n e, measure_preimage_add_right]

/-! ## Largura `Δ` em probabilidade: lei uniforme normalizada em `[0,Δ)` -/

/-- Lei uniforme em `[0,Δ)`: a medida de Lebesgue restrita, dividida pelo comprimento `Δ`. -/
noncomputable def unifΔ (Δ : ℝ) : Measure ℝ :=
  (ENNReal.ofReal Δ)⁻¹ • volume.restrict (Ico (0 : ℝ) Δ)

/-- `unifΔ Δ` é uma medida de probabilidade (massa total 1). -/
theorem unifΔ_prob {Δ : ℝ} (hΔ : 0 < Δ) : IsProbabilityMeasure (unifΔ Δ) := by
  constructor
  rw [unifΔ, Measure.smul_apply, Measure.restrict_apply MeasurableSet.univ, univ_inter,
    Real.volume_Ico, sub_zero, smul_eq_mul]
  exact ENNReal.inv_mul_cancel (ENNReal.ofReal_pos.mpr hΔ).ne' ENNReal.ofReal_ne_top

theorem tri_div {Δ : ℝ} (hΔ : 0 < Δ) (e : ℝ) :
    max 0 (Δ - |e|) / Δ = max 0 (1 - |e| / Δ) := by
  have h1 : (Δ - |e|) / Δ = 1 - |e| / Δ := by rw [sub_div, div_self hΔ.ne']
  rcases le_total 0 (Δ - |e|) with h | h
  · have h2 := div_nonneg h hΔ.le
    rw [max_eq_right h, h1, max_eq_right (by linarith)]
  · have h2 := div_nonneg (neg_nonneg.mpr h) hΔ.le
    rw [neg_div] at h2
    rw [max_eq_left h, zero_div, max_eq_left (by linarith)]

/-- **Probabilidade de acerto, largura `Δ`.** Posição com lei uniforme normalizada em
`[0,Δ)` e erro fixo `e`: a probabilidade de acerto é `max 0 (1 - |e|/Δ)`. -/
theorem prob_acertoΔ {Δ : ℝ} (hΔ : 0 < Δ) (e : ℝ) :
    unifΔ Δ {v | ⌊(v + e) / Δ⌋ = ⌊v / Δ⌋} = ENNReal.ofReal (max 0 (1 - |e| / Δ)) := by
  rw [unifΔ, Measure.smul_apply, smul_eq_mul, Measure.restrict_apply' measurableSet_Ico]
  have hset : {v : ℝ | ⌊(v + e) / Δ⌋ = ⌊v / Δ⌋} ∩ Ico 0 Δ = acertoΔ Δ e := by
    ext v
    simp only [acertoΔ, mem_inter_iff, mem_ofPred_eq]
    exact and_comm
  rw [hset, lema_central_Δ hΔ, ← tri_div hΔ e, ENNReal.ofReal_div_of_pos hΔ, div_eq_mul_inv,
    mul_comm]

/-- **Forma geral, largura `Δ`.** Posição com lei uniforme normalizada em `[0,Δ)` e erro
com lei `μ`, independentes: a probabilidade de acerto é `E[max 0 (1 - |e|/Δ)]`. -/
theorem forma_geral_Δ {Δ : ℝ} (hΔ : 0 < Δ) (μ : Measure ℝ) [SFinite μ] :
    ((unifΔ Δ).prod μ) {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋}
      = ∫⁻ e, ENNReal.ofReal (max 0 (1 - |e| / Δ)) ∂μ := by
  haveI := unifΔ_prob hΔ
  have hf : Measurable fun p : ℝ × ℝ => ⌊(p.1 + p.2) / Δ⌋ :=
    Int.measurable_floor.comp ((measurable_fst.add measurable_snd).div_const Δ)
  have hg : Measurable fun p : ℝ × ℝ => ⌊p.1 / Δ⌋ :=
    Int.measurable_floor.comp (measurable_fst.div_const Δ)
  have hS : MeasurableSet {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋} := by
    have h : {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋} = ⋃ m : ℤ,
        ((fun p : ℝ × ℝ => ⌊(p.1 + p.2) / Δ⌋) ⁻¹' {m} ∩
          (fun p : ℝ × ℝ => ⌊p.1 / Δ⌋) ⁻¹' {m}) := by
      ext p
      simp only [mem_ofPred_eq, mem_iUnion, mem_inter_iff, mem_preimage, mem_singleton_iff]
      exact ⟨fun h => ⟨⌊p.1 / Δ⌋, h, rfl⟩, fun ⟨m, h1, h2⟩ => h1.trans h2.symm⟩
    rw [h]
    exact MeasurableSet.iUnion fun m =>
      (hf (measurableSet_singleton m)).inter (hg (measurableSet_singleton m))
  rw [Measure.prod_apply_symm hS]
  exact lintegral_congr fun e => prob_acertoΔ hΔ e

/-- Lei uniforme normalizada na faixa `[nΔ, nΔ + Δ)`. -/
noncomputable def unifΔFaixa (Δ : ℝ) (n : ℤ) : Measure ℝ :=
  (ENNReal.ofReal Δ)⁻¹ • volume.restrict (Ico ((n : ℝ) * Δ) (n * Δ + Δ))

theorem unifΔFaixa_prob {Δ : ℝ} (hΔ : 0 < Δ) (n : ℤ) : IsProbabilityMeasure (unifΔFaixa Δ n) := by
  constructor
  rw [unifΔFaixa, Measure.smul_apply, Measure.restrict_apply MeasurableSet.univ, univ_inter,
    Real.volume_Ico, add_sub_cancel_left, smul_eq_mul]
  exact ENNReal.inv_mul_cancel (ENNReal.ofReal_pos.mpr hΔ).ne' ENNReal.ofReal_ne_top

/-- **Probabilidade de acerto, largura `Δ`, em qualquer faixa** `[nΔ, nΔ + Δ)`. -/
theorem prob_acertoΔ_faixa {Δ : ℝ} (hΔ : 0 < Δ) (n : ℤ) (e : ℝ) :
    unifΔFaixa Δ n {v | ⌊(v + e) / Δ⌋ = ⌊v / Δ⌋} = ENNReal.ofReal (max 0 (1 - |e| / Δ)) := by
  rw [unifΔFaixa, Measure.smul_apply, smul_eq_mul, Measure.restrict_apply' measurableSet_Ico]
  have hset : {v : ℝ | ⌊(v + e) / Δ⌋ = ⌊v / Δ⌋} ∩ Ico ((n : ℝ) * Δ) (n * Δ + Δ)
      = acertoΔFaixa Δ n e := by
    ext v
    simp only [acertoΔFaixa, mem_inter_iff, mem_ofPred_eq]
    exact and_comm
  rw [hset, lema_central_Δ_faixa hΔ n, ← tri_div hΔ e, ENNReal.ofReal_div_of_pos hΔ,
    div_eq_mul_inv, mul_comm]

/-- **Forma geral, largura `Δ`, em qualquer faixa** `[nΔ, nΔ + Δ)`: posição uniforme
normalizada na faixa e erro com lei `μ`, independentes ⇒ `E[max 0 (1 - |e|/Δ)]`. -/
theorem forma_geral_Δ_faixa {Δ : ℝ} (hΔ : 0 < Δ) (n : ℤ) (μ : Measure ℝ) [SFinite μ] :
    ((unifΔFaixa Δ n).prod μ) {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋}
      = ∫⁻ e, ENNReal.ofReal (max 0 (1 - |e| / Δ)) ∂μ := by
  haveI := unifΔFaixa_prob hΔ n
  have hf : Measurable fun p : ℝ × ℝ => ⌊(p.1 + p.2) / Δ⌋ :=
    Int.measurable_floor.comp ((measurable_fst.add measurable_snd).div_const Δ)
  have hg : Measurable fun p : ℝ × ℝ => ⌊p.1 / Δ⌋ :=
    Int.measurable_floor.comp (measurable_fst.div_const Δ)
  have hS : MeasurableSet {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋} := by
    have h : {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋} = ⋃ m : ℤ,
        ((fun p : ℝ × ℝ => ⌊(p.1 + p.2) / Δ⌋) ⁻¹' {m} ∩
          (fun p : ℝ × ℝ => ⌊p.1 / Δ⌋) ⁻¹' {m}) := by
      ext p
      simp only [mem_ofPred_eq, mem_iUnion, mem_inter_iff, mem_preimage, mem_singleton_iff]
      exact ⟨fun h => ⟨⌊p.1 / Δ⌋, h, rfl⟩, fun ⟨m, h1, h2⟩ => h1.trans h2.symm⟩
    rw [h]
    exact MeasurableSet.iUnion fun m =>
      (hf (measurableSet_singleton m)).inter (hg (measurableSet_singleton m))
  rw [Measure.prod_apply_symm hS]
  exact lintegral_congr fun e => prob_acertoΔ_faixa hΔ n e

/-! ## Corolário gaussiano (parte da A1)

Erro `e ~ N(β, σ²)` (`gaussianReal β σ²` da Mathlib), independente da posição; posição
uniforme normalizada em `[0, Δ)`. Com `ρ = σ/Δ` e `b = β/Δ`, a probabilidade de acerto é
`P*(ρ, b) = ∫₀¹ [Φ((1 − f − b)/ρ) − Φ((−f − b)/ρ)] df`, onde `Φ` é a função de distribuição
da normal padrão (`cdf (gaussianReal 0 1)`).

Caminho: `forma_geral_Δ` dá `∫ max 0 (1 - |e|/Δ) dμ(e)`; pelo `lema_central` em `e/Δ`,
o integrando é a medida das posições normalizadas `f ∈ [0,1)` com acerto; trocando a ordem
(Tonelli) sai a forma intermediária `forma_geral_Δ_fatias`, válida para qualquer lei `μ`:
`∫_{f ∈ [0,1)} μ([−fΔ, (1−f)Δ)) df`. No caso gaussiano, `μ([a, c)) = Φ((c−β)/σ) − Φ((a−β)/σ)`. -/

open ProbabilityTheory
open scoped ENNReal NNReal

theorem measurableSet_acerto (x : ℝ) : MeasurableSet (acerto x) := by
  rw [acerto_eq_Ico]
  exact measurableSet_Ico

/-- Para `f ∈ [0,1)`, o acerto com erro normalizado `e/Δ` equivale a `e ∈ [−fΔ, (1−f)Δ)`. -/
theorem acerto_div_iff {Δ : ℝ} (hΔ : 0 < Δ) (e f : ℝ) (hf : f ∈ Ico (0 : ℝ) 1) :
    f ∈ acerto (e / Δ) ↔ e ∈ Ico (-f * Δ) ((1 - f) * Δ) := by
  obtain ⟨h0, h1⟩ := hf
  have ha : -(e / Δ) ≤ f ↔ -f * Δ ≤ e := by
    rw [neg_le, le_div_iff₀ hΔ]
  have hb : f < 1 - e / Δ ↔ e < (1 - f) * Δ := by
    rw [lt_sub_iff_add_lt, add_comm, ← lt_sub_iff_add_lt, div_lt_iff₀ hΔ]
  simp only [acerto_eq_Ico, mem_Ico, max_le_iff, lt_min_iff]
  constructor
  · rintro ⟨⟨_, h2⟩, _, h4⟩
    exact ⟨ha.mp h2, hb.mp h4⟩
  · rintro ⟨h2, h4⟩
    exact ⟨⟨h0, ha.mpr h2⟩, h1, hb.mpr h4⟩

/-- Fatia em `f`: integrar a indicadora de acerto no erro dá `μ([−fΔ, (1−f)Δ))` se `f ∈ [0,1)`
e `0` fora. -/
theorem fatia_acerto {Δ : ℝ} (hΔ : 0 < Δ) (μ : Measure ℝ) (f : ℝ) :
    ∫⁻ e, (acerto (e / Δ)).indicator (1 : ℝ → ℝ≥0∞) f ∂μ
      = (Ico (0 : ℝ) 1).indicator (fun f => μ (Ico (-f * Δ) ((1 - f) * Δ))) f := by
  by_cases hf : f ∈ Ico (0 : ℝ) 1
  · rw [indicator_of_mem hf]
    have h : (fun e => (acerto (e / Δ)).indicator (1 : ℝ → ℝ≥0∞) f)
        = (Ico (-f * Δ) ((1 - f) * Δ)).indicator 1 := by
      funext e
      by_cases he : e ∈ Ico (-f * Δ) ((1 - f) * Δ)
      · simp only [indicator_of_mem ((acerto_div_iff hΔ e f hf).mpr he), indicator_of_mem he,
          Pi.one_apply]
      · simp only [indicator_of_notMem (fun h => he ((acerto_div_iff hΔ e f hf).mp h)),
          indicator_of_notMem he]
    rw [h, lintegral_indicator_one measurableSet_Ico]
  · rw [indicator_of_notMem hf]
    have h : (fun e => (acerto (e / Δ)).indicator (1 : ℝ → ℝ≥0∞) f) = fun _ => 0 := by
      funext e
      exact indicator_of_notMem (fun h : f ∈ acerto (e / Δ) => hf (by obtain ⟨h1, _⟩ := h; exact h1)) _
    rw [h, lintegral_zero]

/-- Conjunto de acerto nos pares (erro, posição normalizada). -/
def acertoPar (Δ : ℝ) : Set (ℝ × ℝ) :=
  {p | max 0 (-(p.1 / Δ)) ≤ p.2} ∩ {p | p.2 < min 1 (1 - p.1 / Δ)}

theorem measurableSet_acertoPar (Δ : ℝ) : MeasurableSet (acertoPar Δ) :=
  (measurableSet_le (continuous_const.max (continuous_fst.div_const Δ).neg).measurable
      measurable_snd).inter
    (measurableSet_lt measurable_snd
      (continuous_const.min (continuous_const.sub (continuous_fst.div_const Δ))).measurable)

theorem measurable_acerto_par (Δ : ℝ) :
    Measurable (Function.uncurry fun e f : ℝ => (acerto (e / Δ)).indicator (1 : ℝ → ℝ≥0∞) f) := by
  have h : (Function.uncurry fun e f : ℝ => (acerto (e / Δ)).indicator (1 : ℝ → ℝ≥0∞) f)
      = (acertoPar Δ).indicator 1 := by
    funext p
    obtain ⟨e, f⟩ := p
    change (acerto (e / Δ)).indicator 1 f = (acertoPar Δ).indicator 1 (e, f)
    have hiff : f ∈ acerto (e / Δ) ↔ (e, f) ∈ acertoPar Δ := by
      rw [acerto_eq_Ico]
      exact Iff.rfl
    by_cases hp : f ∈ acerto (e / Δ)
    · simp only [indicator_of_mem hp, indicator_of_mem (hiff.mp hp), Pi.one_apply]
    · simp only [indicator_of_notMem hp, indicator_of_notMem (fun h => hp (hiff.mpr h))]
  rw [h]
  exact measurable_one.indicator (measurableSet_acertoPar Δ)

/-- **Forma intermediária (qualquer lei `μ`).** Posição uniforme normalizada em `[0,Δ)` e erro
com lei `μ`, independentes: a probabilidade de acerto é `∫_{f ∈ [0,1)} μ([−fΔ, (1−f)Δ)) df`. -/
theorem forma_geral_Δ_fatias {Δ : ℝ} (hΔ : 0 < Δ) (μ : Measure ℝ) [SFinite μ] :
    ((unifΔ Δ).prod μ) {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋}
      = ∫⁻ f in Ico (0 : ℝ) 1, μ (Ico (-f * Δ) ((1 - f) * Δ)) := by
  rw [forma_geral_Δ hΔ μ]
  have h1 : ∀ e : ℝ, ENNReal.ofReal (max 0 (1 - |e| / Δ))
      = ∫⁻ f, (acerto (e / Δ)).indicator (1 : ℝ → ℝ≥0∞) f := by
    intro e
    rw [lintegral_indicator_one (measurableSet_acerto _), lema_central, abs_div, abs_of_pos hΔ]
  rw [lintegral_congr h1]
  refine (lintegral_lintegral_swap (measurable_acerto_par Δ).aemeasurable).trans ?_
  rw [← lintegral_indicator measurableSet_Ico]
  exact lintegral_congr fun f => fatia_acerto hΔ μ f

/-- Função de distribuição da normal padrão: `Φ x = P(Z ≤ x)`, `Z ~ N(0, 1)`. -/
noncomputable def Φ (x : ℝ) : ℝ := cdf (gaussianReal 0 1) x

theorem Φ_mono : Monotone Φ := fun _ _ h => monotone_cdf (gaussianReal 0 1) h

/-- `N(β, σ²)` é a imagem de `N(0, 1)` por `z ↦ σz + β`. -/
theorem gauss_preimage (β : ℝ) {σ : ℝ} (hσ : 0 < σ) {s : Set ℝ} (hs : MeasurableSet s) :
    gaussianReal β (.mk (σ ^ 2) (sq_nonneg σ)) s
      = gaussianReal 0 1 ((fun z => σ * z + β) ⁻¹' s) := by
  have h1 : (gaussianReal 0 1).map (σ * ·) = gaussianReal 0 (.mk (σ ^ 2) (sq_nonneg σ)) := by
    rw [gaussianReal_map_const_mul, mul_zero, mul_one]
  have h2 : (gaussianReal 0 (.mk (σ ^ 2) (sq_nonneg σ))).map (· + β)
      = gaussianReal β (.mk (σ ^ 2) (sq_nonneg σ)) := by
    rw [gaussianReal_map_add_const, zero_add]
  rw [← h2, ← h1, Measure.map_apply (measurable_add_const β) hs,
    Measure.map_apply (measurable_const_mul σ) (hs.preimage (measurable_add_const β)),
    preimage_preimage]

theorem preimage_afim_Ico (β : ℝ) {σ : ℝ} (hσ : 0 < σ) (a c : ℝ) :
    (fun z => σ * z + β) ⁻¹' Ico a c = Ico ((a - β) / σ) ((c - β) / σ) := by
  ext z
  simp only [mem_preimage, mem_Ico]
  rw [div_le_iff₀ hσ, lt_div_iff₀ hσ]
  constructor <;> rintro ⟨h1, h2⟩ <;> constructor <;> linarith

theorem gauss01_Ico (s t : ℝ) : gaussianReal 0 1 (Ico s t) = ENNReal.ofReal (Φ t - Φ s) := by
  haveI : NullSingletonClass (gaussianReal 0 1) := nullSingletonClass_gaussianReal one_ne_zero
  rw [measure_congr (Ico_ae_eq_Ioc (μ := gaussianReal 0 1) (a := s) (b := t)),
    ← measure_cdf (gaussianReal 0 1), StieltjesFunction.measure_Ioc]
  rfl

/-- `P(a ≤ e < c) = Φ((c−β)/σ) − Φ((a−β)/σ)` para `e ~ N(β, σ²)`, `σ > 0`. -/
theorem gauss_Ico (β : ℝ) {σ : ℝ} (hσ : 0 < σ) (a c : ℝ) :
    gaussianReal β (.mk (σ ^ 2) (sq_nonneg σ)) (Ico a c)
      = ENNReal.ofReal (Φ ((c - β) / σ) - Φ ((a - β) / σ)) := by
  rw [gauss_preimage β hσ measurableSet_Ico, preimage_afim_Ico β hσ, gauss01_Ico]

/-- **Corolário gaussiano, forma com `Φ` dentro da integral de Lebesgue (em `ℝ≥0∞`).** -/
theorem acerto_gaussiano_lintegral {Δ : ℝ} (hΔ : 0 < Δ) (β : ℝ) {σ : ℝ} (hσ : 0 < σ) :
    ((unifΔ Δ).prod (gaussianReal β (.mk (σ ^ 2) (sq_nonneg σ))))
        {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋}
      = ∫⁻ f in Ico (0 : ℝ) 1, ENNReal.ofReal
          (Φ ((1 - f - β / Δ) / (σ / Δ)) - Φ ((-f - β / Δ) / (σ / Δ))) := by
  rw [forma_geral_Δ_fatias hΔ]
  have harg : ∀ c : ℝ, (c * Δ - β) / σ = (c - β / Δ) / (σ / Δ) := by
    intro c
    rw [div_div_eq_mul_div, sub_mul, div_mul_cancel₀ β hΔ.ne']
  refine lintegral_congr fun f => ?_
  rw [gauss_Ico β hσ, harg, harg]

/-- `P*(ρ, b) = ∫₀¹ [Φ((1 − f − b)/ρ) − Φ((−f − b)/ρ)] df`. -/
noncomputable def Pstar (ρ b : ℝ) : ℝ :=
  ∫ f in (0 : ℝ)..1, (Φ ((1 - f - b) / ρ) - Φ ((-f - b) / ρ))

theorem integrando_nonneg {ρ : ℝ} (hρ : 0 < ρ) (b f : ℝ) :
    0 ≤ Φ ((1 - f - b) / ρ) - Φ ((-f - b) / ρ) :=
  sub_nonneg.mpr (Φ_mono (div_le_div_of_nonneg_right (by linarith) hρ.le))

theorem Pstar_nonneg {ρ : ℝ} (hρ : 0 < ρ) (b : ℝ) : 0 ≤ Pstar ρ b :=
  intervalIntegral.integral_nonneg zero_le_one fun f _ => integrando_nonneg hρ b f

/-- **Corolário gaussiano da TETO-01.** Posição uniforme normalizada em `[0,Δ)` e erro
`e ~ N(β, σ²)` independente, `Δ, σ > 0`: a probabilidade de acerto é `P*(σ/Δ, β/Δ)`. -/
theorem acerto_gaussiano {Δ : ℝ} (hΔ : 0 < Δ) (β : ℝ) {σ : ℝ} (hσ : 0 < σ) :
    ((unifΔ Δ).prod (gaussianReal β (.mk (σ ^ 2) (sq_nonneg σ))))
        {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋}
      = ENNReal.ofReal (Pstar (σ / Δ) (β / Δ)) := by
  have hρ : 0 < σ / Δ := div_pos hσ hΔ
  have hΦm : Measurable Φ := Φ_mono.measurable
  have hm : Measurable fun f : ℝ =>
      Φ ((1 - f - β / Δ) / (σ / Δ)) - Φ ((-f - β / Δ) / (σ / Δ)) :=
    (hΦm.comp (((continuous_const.sub continuous_id).sub continuous_const).div_const
        (σ / Δ)).measurable).sub
      (hΦm.comp ((continuous_id.neg.sub continuous_const).div_const (σ / Δ)).measurable)
  have hint : Integrable (fun f : ℝ =>
      Φ ((1 - f - β / Δ) / (σ / Δ)) - Φ ((-f - β / Δ) / (σ / Δ)))
      (volume.restrict (Ico (0 : ℝ) 1)) := by
    refine IntegrableOn.of_bound measure_Ico_lt_top hm.aestronglyMeasurable 1
      (ae_of_all _ fun f => ?_)
    have h0 := integrando_nonneg hρ (β / Δ) f
    have h1 : Φ ((1 - f - β / Δ) / (σ / Δ)) ≤ 1 := cdf_le_one _ _
    have h2 : 0 ≤ Φ ((-f - β / Δ) / (σ / Δ)) := cdf_nonneg _ _
    rw [Real.norm_eq_abs, abs_of_nonneg h0]
    linarith
  rw [acerto_gaussiano_lintegral hΔ β hσ, Pstar, intervalIntegral.integral_of_le zero_le_one,
    setIntegral_congr_set (Ico_ae_eq_Ioc (μ := volume) (a := (0 : ℝ)) (b := 1)).symm]
  exact (ofReal_integral_eq_lintegral_ofReal hint
    (ae_of_all _ fun f => integrando_nonneg hρ (β / Δ) f)).symm

/-- O mesmo, em número real. -/
theorem acerto_gaussiano_real {Δ : ℝ} (hΔ : 0 < Δ) (β : ℝ) {σ : ℝ} (hσ : 0 < σ) :
    (((unifΔ Δ).prod (gaussianReal β (.mk (σ ^ 2) (sq_nonneg σ))))
        {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋}).toReal
      = Pstar (σ / Δ) (β / Δ) := by
  rw [acerto_gaussiano hΔ β hσ, ENNReal.toReal_ofReal (Pstar_nonneg (div_pos hσ hΔ) _)]

/-- **Corolário gaussiano em qualquer faixa** `[nΔ, nΔ + Δ)`. -/
theorem acerto_gaussiano_faixa {Δ : ℝ} (hΔ : 0 < Δ) (n : ℤ) (β : ℝ) {σ : ℝ} (hσ : 0 < σ) :
    ((unifΔFaixa Δ n).prod (gaussianReal β (.mk (σ ^ 2) (sq_nonneg σ))))
        {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋}
      = ENNReal.ofReal (Pstar (σ / Δ) (β / Δ)) := by
  rw [forma_geral_Δ_faixa hΔ n, ← forma_geral_Δ hΔ (gaussianReal β (.mk (σ ^ 2) (sq_nonneg σ))),
    acerto_gaussiano hΔ β hσ]

/-- O mesmo, em número real. -/
theorem acerto_gaussiano_faixa_real {Δ : ℝ} (hΔ : 0 < Δ) (n : ℤ) (β : ℝ) {σ : ℝ} (hσ : 0 < σ) :
    (((unifΔFaixa Δ n).prod (gaussianReal β (.mk (σ ^ 2) (sq_nonneg σ))))
        {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋}).toReal
      = Pstar (σ / Δ) (β / Δ) := by
  rw [acerto_gaussiano_faixa hΔ n β hσ, ENNReal.toReal_ofReal (Pstar_nonneg (div_pos hσ hΔ) _)]

end Faros.Teto01

-- Deve listar só [propext, Classical.choice, Quot.sound].
#print axioms Faros.Teto01.lema_central
#print axioms Faros.Teto01.lema_central_Δ
#print axioms Faros.Teto01.forma_geral
#print axioms Faros.Teto01.acerto_qualquer_x
#print axioms Faros.Teto01.lema_central_faixa
#print axioms Faros.Teto01.forma_geral_faixa
#print axioms Faros.Teto01.lema_central_Δ_faixa
#print axioms Faros.Teto01.unifΔ_prob
#print axioms Faros.Teto01.prob_acertoΔ
#print axioms Faros.Teto01.forma_geral_Δ
#print axioms Faros.Teto01.unifΔFaixa_prob
#print axioms Faros.Teto01.prob_acertoΔ_faixa
#print axioms Faros.Teto01.forma_geral_Δ_faixa
#print axioms Faros.Teto01.measurableSet_acerto
#print axioms Faros.Teto01.acerto_div_iff
#print axioms Faros.Teto01.fatia_acerto
#print axioms Faros.Teto01.measurableSet_acertoPar
#print axioms Faros.Teto01.measurable_acerto_par
#print axioms Faros.Teto01.forma_geral_Δ_fatias
#print axioms Faros.Teto01.Φ_mono
#print axioms Faros.Teto01.gauss_preimage
#print axioms Faros.Teto01.preimage_afim_Ico
#print axioms Faros.Teto01.gauss01_Ico
#print axioms Faros.Teto01.gauss_Ico
#print axioms Faros.Teto01.acerto_gaussiano_lintegral
#print axioms Faros.Teto01.integrando_nonneg
#print axioms Faros.Teto01.Pstar_nonneg
#print axioms Faros.Teto01.acerto_gaussiano
#print axioms Faros.Teto01.acerto_gaussiano_real
#print axioms Faros.Teto01.acerto_gaussiano_faixa
#print axioms Faros.Teto01.acerto_gaussiano_faixa_real

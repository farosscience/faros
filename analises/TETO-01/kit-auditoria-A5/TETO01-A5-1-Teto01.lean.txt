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

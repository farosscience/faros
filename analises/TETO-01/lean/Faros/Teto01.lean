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

end Faros.Teto01

-- Deve listar só [propext, Classical.choice, Quot.sound].
#print axioms Faros.Teto01.lema_central
#print axioms Faros.Teto01.lema_central_Δ
#print axioms Faros.Teto01.forma_geral

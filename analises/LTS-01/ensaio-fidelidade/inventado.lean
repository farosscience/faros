import Mathlib

/-- A900001 (inventada): a(n) = n^2 + n + 1.
Conjecture: 3 ∣ a(n) exactly when n ≡ 1 (mod 3). -/
def a (n : ℕ) : ℕ := n ^ 2 + n + 1

theorem A900001_conjecture : ∀ n : ℕ, 3 ∣ a n ↔ n % 3 = 1 := by
  sorry

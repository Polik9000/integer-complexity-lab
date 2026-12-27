import AtlasAudit

/-!
# Pinned statements of the audit

Each `example` repeats a statement **verbatim in terms of the independent
definitions of `AtlasAudit/Spec.lean`** and checks that the named theorem of
`AtlasAudit.Main` has exactly that type. The statements were fixed before the
proofs were written; `scripts/check.sh` verifies the SHA-256 of this file and of
`Spec.lean`.
-/

open AtlasAudit

/-! ## A. The independent definitions agree with those of PR #34 -/

example : ∀ n : ℕ, cx n = IntegerComplexity.Atlas.C n := cx_eq_C
example : ∀ m : ℕ, 0 < m → cstar m = (IntegerComplexity.Atlas.star m : ℤ) := cstar_eq_star
example : ∀ m : ℕ, 0 < m → kst m = IntegerComplexity.Atlas.K m := kst_eq_K
example : ∀ m : ℕ, 0 < m →
    dst m = IntegerComplexity.Atlas.Exponential.stableDefect m := dst_eq
example : ∀ D : ℝ, kmax D = IntegerComplexity.Atlas.Exponential.Kmax D := kmax_eq

/-! ## B. Sanity of the definitions and non-vacuity of the hypotheses -/

example : cx 1 = 1 ∧ cstar 1 = 0 ∧ kst 1 = 1 ∧ dst 1 = 0 := small_values
example : ∀ m : ℕ, 0 < m → 0 ≤ dst m := dst_nonneg
example : ∀ m : ℕ, 0 < m → ∀ D : ℝ,
    (dst m ≤ D ↔ (3 : ℝ) ^ (cstar m : ℝ) ≤ (3 : ℝ) ^ D * (m : ℝ) ^ 3) := dst_le_iff
example : ∀ m : ℕ, 0 < m → ∀ j : ℕ,
    (kst m ≤ j ↔ ∀ t : ℕ, cx (3 ^ (j + t) * m) = cx (3 ^ j * m) + 3 * t) := kst_le_iff
example : ∀ D : ℝ, D < 0 → adm D = ∅ := adm_neg
example : ∀ D : ℝ, 0 ≤ D → (adm D).Nonempty := adm_nonempty
example : ∀ D : ℝ, BddAbove (adm D) := adm_bdd

/-! ## C. Main theorem 1: exponential lower bound, real `D ≥ 9`

The exponent uses the integer floor `⌊D/3⌋ : ℤ` and integer subtraction (`zpow`),
not the natural floor and truncated subtraction used in PR #34. -/

example : ∀ D : ℝ, 9 ≤ D → ∀ X : ℕ, ∃ m : ℕ, X ≤ m ∧ 1 < m ∧ dst m ≤ D ∧
    (3 : ℝ) ^ (⌊D / 3⌋ - 1) ≤ (kst m : ℝ) := lower_witnesses
example : ∀ D : ℝ, 9 ≤ D → (3 : ℝ) ^ (⌊D / 3⌋ - 1) ≤ kmax D := main_lower
example : ∀ D : ℝ, 9 ≤ D → (3 : ℝ) ^ (D / 3 - 2) ≤ kmax D := main_lower_rpow

/-! ## D. Main theorem 2: explicit upper bound, real `D ≥ 0` -/

example : ∀ D : ℝ, 0 ≤ D → ∀ m : ℕ, 0 < m → dst m ≤ D →
    (kst m : ℝ) ≤ 4096 * (D + 2) ^ 2 * (2 : ℝ) ^ D := upper_all
example : ∀ m : ℕ, 0 < m →
    (kst m : ℝ) ≤ 4096 * (dst m + 2) ^ 2 * (2 : ℝ) ^ (dst m) := upper_point
example : ∀ D : ℝ, 0 ≤ D → kmax D ≤ 4096 * (D + 2) ^ 2 * (2 : ℝ) ^ D := main_upper

/-! ## E. Existence and attainment of the maximum -/

example : ∀ D : ℝ, 0 ≤ D → ∃ m : ℕ, 0 < m ∧ dst m ≤ D ∧
    (∀ m' : ℕ, 0 < m' → dst m' ≤ D → kst m' ≤ kst m) ∧ kmax D = (kst m : ℝ) :=
  kmax_attained
example : ∀ D : ℝ, 9 ≤ D → ∃ m : ℕ, 1 < m ∧ dst m ≤ D ∧
    (∀ m' : ℕ, 0 < m' → dst m' ≤ D → kst m' ≤ kst m) ∧ kmax D = (kst m : ℝ) :=
  kmax_attained_big

/-! ## F. Arbitrary number of seeds (Theorem R in budget form)

For `r ≥ 2` seeds `q₀, …, q_{r-1}` the budget `2q₀ + Σ_{i≥1} q_i + n + 1`
is written as `q₀ + Σ_i q_i + n + 1`. -/

example : ∀ (r : ℕ) (hr : 2 ≤ r) (n : ℕ), 0 < n → ∀ q : Fin r → ℕ, (∀ i, 0 < q i) →
    ∃ a b k₀ : ℕ, 1 < a ∧ 0 < b ∧ ∀ k : ℕ, k₀ ≤ k →
      n * ∏ i, q i ≤ kst (3 ^ k * a + b) ∧
      dst (3 ^ k * a + b) ≤ (q ⟨0, by omega⟩ : ℝ) + ∑ i, (q i : ℝ) + n + 1 :=
  seeds

#print axioms cx_eq_C
#print axioms cstar_eq_star
#print axioms kst_eq_K
#print axioms dst_eq
#print axioms kmax_eq
#print axioms small_values
#print axioms dst_nonneg
#print axioms dst_le_iff
#print axioms kst_le_iff
#print axioms adm_neg
#print axioms adm_nonempty
#print axioms adm_bdd
#print axioms lower_witnesses
#print axioms main_lower
#print axioms main_lower_rpow
#print axioms upper_all
#print axioms upper_point
#print axioms main_upper
#print axioms kmax_attained
#print axioms kmax_attained_big
#print axioms seeds

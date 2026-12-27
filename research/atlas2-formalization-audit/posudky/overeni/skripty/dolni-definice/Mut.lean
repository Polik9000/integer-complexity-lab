import AtlasReal
import IntegerComplexity.Atlas2.Exponential.Regression

/-! verify2-dolni-definice: own mutations of the pinned R0399 / real_R statements.
P* = positive controls (must be accepted), M* = mutations (must be rejected). -/
open IntegerComplexity IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential

-- P1: pinned statement as in Targets.lean (definitions unfolded by hand)
example (D : ℝ) (hd : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤
      sSup {z : ℝ | ∃ n : ℕ, 0 < n ∧
        (IntegerComplexity.Atlas.star n : ℝ) - 3 * Real.logb 3 (n : ℝ) ≤ D ∧ z = (K n : ℝ)} :=
  R0399 D hd
-- P2: defeq-equivalent variant (1 ≤ n instead of 0 < n) — expected accepted
example (D : ℝ) (hd : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤
      sSup {z : ℝ | ∃ n : ℕ, 1 ≤ n ∧
        (IntegerComplexity.Atlas.star n : ℝ) - 3 * Real.logb 3 (n : ℝ) ≤ D ∧ z = (K n : ℝ)} :=
  R0399 D hd
-- M1: drop the condition 0 < n
example (D : ℝ) (hd : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤
      sSup {z : ℝ | ∃ n : ℕ,
        (IntegerComplexity.Atlas.star n : ℝ) - 3 * Real.logb 3 (n : ℝ) ≤ D ∧ z = (K n : ℝ)} :=
  R0399 D hd
-- M2: strict defect bound
example (D : ℝ) (hd : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤
      sSup {z : ℝ | ∃ n : ℕ, 0 < n ∧
        (IntegerComplexity.Atlas.star n : ℝ) - 3 * Real.logb 3 (n : ℝ) < D ∧ z = (K n : ℝ)} :=
  R0399 D hd
-- M3: ceiling instead of floor
example (D : ℝ) (hd : 9 ≤ D) : (3 : ℝ) ^ (⌈D / 3⌉₊ - 1) ≤ Kmax D := R0399 D hd
-- M4: real_R with the quantifier order swapped (k₀ chosen after k is NOT the pinned form;
--     here: ∀ k, ∃ a b — a weaker statement, must not be accepted as the same term)
example {n q : ℕ} (hn : 0 < n) (hq : 0 < q) (qs : List ℕ) (ht : qs ≠ []) (hs : ∀ i ∈ qs, 0 < i) :
    ∀ k : ℕ, ∃ a b : ℕ, 1 < a ∧ 0 < b ∧
      n*q*qs.prod ≤ K (3^k*a+b) ∧ stableDefect (3^k*a+b) ≤ 2*(q : ℝ)+qs.sum+n+1 :=
  real_R hn hq qs ht hs
-- M5: logarithm base 2 instead of 3 in the defect
example (D : ℝ) (hd : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤
      sSup {z : ℝ | ∃ n : ℕ, 0 < n ∧
        (IntegerComplexity.Atlas.star n : ℝ) - 3 * Real.logb 2 (n : ℝ) ≤ D ∧ z = (K n : ℝ)} :=
  R0399 D hd

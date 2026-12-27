import AtlasReal
import IntegerComplexity.Atlas2.Exponential.Regression

/-! Negative controls for the pinning of R0399: every example below is a
deliberately WRONG restatement and MUST be rejected (6 errors expected). -/
open IntegerComplexity IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential

-- N1: exponent without "- 1" (stronger claim)
example (D : ℝ) (hD : 9 ≤ D) : (3 : ℝ) ^ (⌊D / 3⌋₊) ≤ Kmax D := R0399 D hD
-- N2: weaker hypothesis 8 ≤ D
example (D : ℝ) (hD : 8 ≤ D) : (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤ Kmax D := R0399 D hD
-- N3: ordinary defect C(n) - 3 log₃ n instead of the stable defect
example (D : ℝ) (hD : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤
      sSup {z : ℝ | ∃ n : ℕ, 0 < n ∧ (C n : ℝ) - 3 * Real.logb 3 (n : ℝ) ≤ D ∧ z = (K n : ℝ)} :=
  R0399 D hD
-- N4: size bound n ≤ D instead of the defect bound
example (D : ℝ) (hD : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤ sSup {z : ℝ | ∃ n : ℕ, 0 < n ∧ (n : ℝ) ≤ D ∧ z = (K n : ℝ)} :=
  R0399 D hD
-- N5: constants in paper order without the reversal
example : constants 3 1 [3, 3] = [2, 1 + 3^3 + 3^6, 1 + 3^9 + 3^18] := by decide
-- N6: budget 2q₁ + Σqs + n (one less) in exponential_family form
example (r X : ℕ) (hr : 2 ≤ r) :
    ∃ N, X ≤ N ∧ 1 < N ∧ 3^r ≤ K N ∧ 3^Atlas.star N ≤ 3^(3*r+2)*N^3 :=
  exponential_family r X hr

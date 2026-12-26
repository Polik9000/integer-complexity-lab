import IntegerComplexity.Atlas2.Exponential.Family
import AtlasReal.Imports

/-! Exact real-valued statement of Atlas II, R-0399. -/
namespace IntegerComplexity.Atlas.Exponential

noncomputable def stableDefect (n : ℕ) : ℝ :=
  (star n : ℝ) - 3 * Real.logb 3 (n : ℝ)

def indices (D : ℝ) : Set ℝ :=
  {z | ∃ n : ℕ, 0 < n ∧ stableDefect n ≤ D ∧ z = (K n : ℝ)}

noncomputable def Kmax (D : ℝ) : ℝ := sSup (indices D)

theorem defect_iff {n E : ℕ} (hn : 0 < n) :
    stableDefect n ≤ (E : ℝ) ↔ 3 ^ star n ≤ 3 ^ E * n ^ 3 := by
  have hn' : 0 < (n : ℝ) := by exact_mod_cast hn
  have h3 : (1 : ℝ) < 3 := by norm_num
  have eq := Real.logb_le_logb h3 (show (0 : ℝ) < 3 ^ star n by positivity)
    (show (0 : ℝ) < 3 ^ E * (n : ℝ) ^ 3 by positivity)
  rw [Real.logb_mul (by positivity) (by positivity), Real.logb_pow, Real.logb_pow,
    Real.logb_pow, Real.logb_self_eq_one h3] at eq
  norm_num at eq
  unfold stableDefect
  rw [sub_le_iff_le_add]
  exact eq.trans (by norm_cast)

theorem real_witnesses (D : ℝ) (hD : 9 ≤ D) (X : ℕ) :
    ∃ n : ℕ, X ≤ n ∧ 1 < n ∧ stableDefect n ≤ D ∧ 3 ^ (⌊D / 3⌋₊ - 1) ≤ K n := by
  have hk : 3 ≤ ⌊D / 3⌋₊ := Nat.le_floor (by norm_num; linarith)
  obtain ⟨n,hX,hn,hK,he⟩ := exponential_family (⌊D / 3⌋₊ - 1) X (by omega)
  refine ⟨n,hX,hn,le_trans ((defect_iff (by omega)).2 he) ?_,hK⟩
  have hf := Nat.floor_le (show 0 ≤ D / 3 by linarith)
  rw [show 3*(⌊D / 3⌋₊-1)+3 = 3*⌊D / 3⌋₊ by omega]
  push_cast
  linarith

/-- Boundedness has an independent proof using just the pre-existing
coarse integer estimate. The real supremum is not used if unbounded. -/
theorem indices_bounded (D : ℝ) : BddAbove (indices D) := by
  refine ⟨(((3^(⌈D⌉₊+2))^13 : ℕ) : ℝ), ?_⟩
  rintro z ⟨n,hn,hd,rfl⟩
  have h := (defect_iff hn).1 (le_trans hd (Nat.le_ceil D))
  obtain ⟨h1,h2⟩ := pow_conv h hn
  exact_mod_cast uniform_star (D := ⌈D⌉₊+2) h1 (by omega)

/-- R-0399. The base, logarithm, parameter and supremum are real.
Only the exponent uses the natural floor (D / 3 ≥ 3). -/
theorem R0399 (D : ℝ) (hD : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤ Kmax D := by
  obtain ⟨n,_,hn,hd,hk⟩ := real_witnesses D hD 0
  have hi : (K n : ℝ) ∈ indices D := ⟨n, by omega, hd, rfl⟩
  exact le_trans (by exact_mod_cast hk) (le_csSup (indices_bounded D) hi)

end IntegerComplexity.Atlas.Exponential

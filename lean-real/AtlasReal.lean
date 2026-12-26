import AtlasReal.Lower
import IntegerComplexity.Atlas2.Exponential.Packing

/-! A direct upper estimate. The lower-bound module uses only its own
coarse boundedness proof and can be checked independently. -/
namespace IntegerComplexity.Atlas.Exponential

theorem upper_ceil (D : ℝ) (hD : 0 ≤ D) : Kmax D ≤ (envelope ⌈D⌉₊ : ℝ) := by
  have h1 : stableDefect 1 = 0 := by simp [stableDefect, star_one, Real.logb]
  have hi : (K 1 : ℝ) ∈ indices D := ⟨1, by decide, h1.le.trans hD, rfl⟩
  apply csSup_le ⟨_,hi⟩
  rintro z ⟨m,hm,h,rfl⟩
  exact_mod_cast upper_integer hm ((defect_iff hm).1 (le_trans h (Nat.le_ceil D)))

theorem envelope_bound (D : ℝ) (hD : 0 ≤ D) :
    (envelope ⌈D⌉₊ : ℝ) ≤ (2 : ℝ)^D * (4096 * (D + 2)^2) := by
  have hc := Nat.ceil_lt_add_one hD
  have hp : (2 : ℝ)^(⌈D⌉₊ + 1) ≤ (2 : ℝ)^D * 4 := by
    rw [← Real.rpow_natCast, show (4 : ℝ) = 2^(2 : ℝ) by norm_num,
      ← Real.rpow_add (by norm_num : (0 : ℝ) < 2)]
    apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
    push_cast
    linarith
  have ht : (⌈D⌉₊ : ℝ)*(⌈D⌉₊ + 2 : ℝ) ≤ (D+1)*(D+3) :=
    mul_le_mul hc.le (by linarith) (by positivity) (by linarith)
  unfold envelope unitWidth
  push_cast
  apply le_trans (mul_le_mul_of_nonneg_right hp (by positivity))
  rw [mul_assoc]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  nlinarith [sq_nonneg D]

/-- An explicit instance of the base-two asymptotic upper bound.
No external number-theoretic theorem is needed. -/
theorem upper_real (D : ℝ) (hD : 0 ≤ D) :
    Kmax D ≤ (2 : ℝ) ^ (D + 2 * Real.logb 2 (D + 2) + 12) := by
  apply le_trans (upper_ceil D hD)
  apply le_trans (envelope_bound D hD)
  have h2 : (0 : ℝ) < 2 := by norm_num
  have hl := Real.rpow_logb h2 (by norm_num) (show 0 < D+2 by linarith)
  rw [Real.rpow_add h2,Real.rpow_add h2,
      show 2 * Real.logb 2 (D + 2) = Real.logb 2 (D + 2) * (2 : ℕ) by norm_num [mul_comm],
      Real.rpow_mul_natCast h2.le,hl]
  norm_num
  exact le_of_eq (by ring)

theorem stableDefect_nonneg {n : ℕ} (hn : 0 < n) : 0 ≤ stableDefect n := by
  have hh := cube (pos hn (K n))
  rw [price hn, attains, Nat.mul_pow, ← Nat.pow_mul, Nat.pow_add, Nat.mul_comm (K n) 3,
    Nat.mul_comm (3^star n)] at hh
  have hc : n^3 ≤ 3^star n := Nat.le_of_mul_le_mul_left hh (pp _)
  have hn' : 0 < (n : ℝ) := by exact_mod_cast hn
  have h3 : (1 : ℝ) < 3 := by norm_num
  have hl := Real.logb_le_logb_of_le h3 (show (0 : ℝ) < (n : ℝ)^3 by positivity)
    (show (n : ℝ)^3 ≤ (3 : ℝ)^star n by exact_mod_cast hc)
  rw [Real.logb_pow,Real.logb_pow,Real.logb_self_eq_one h3] at hl
  norm_num at hl
  exact sub_nonneg.mpr hl

/-- The stabilization part of R-0358, pointwise even at n = 1. -/
theorem upper_pointwise {n : ℕ} (hn : 0 < n) :
    (K n : ℝ) ≤ (2 : ℝ) ^ (stableDefect n + 2 * Real.logb 2 (stableDefect n + 2) + 12) := by
  have hi : (K n : ℝ) ∈ indices (stableDefect n) := ⟨n,hn,le_rfl,rfl⟩
  exact (le_csSup (indices_bounded _) hi).trans (upper_real _ (stableDefect_nonneg hn))

end IntegerComplexity.Atlas.Exponential

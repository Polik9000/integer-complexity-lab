import IntegerComplexity.Atlas2.Weight

/-! The two elementary facts behind the region bound of loop task T0059
(`research/atlas2/T0059-H0010-bounded-defect/README.md`, Lemma R).

* `lin_pow_mono`: if a multilinear polynomial with nonnegative coefficients is written as `A·x + B` in one variable
  (`A`, `B` are the values of the parts with and without `x`), then raising that variable from `3^m` to `3^(m+j)`
  multiplies the value by at most `3^j`. This is the integer form of the monotonicity of Altman's defect function
  `δ_{f,C}(e) = C + 3Σe − 3 log₃ f(3^e)` in each exponent.
* `s_two_terms`: `s (P₁·3^e + P₀) ≤ s P₁ + s P₀`, the two-part case of `s_sum_terms` (Weight.lean), used when the
  variables of a region are split into big and small ones. -/
namespace IntegerComplexity.Atlas

theorem lin_pow_mono (A B m j : Nat) : A * 3^(m+j) + B ≤ 3^j * (A * 3^m + B) := by
  have hj : 0 < 3^j := Nat.pos_of_ne_zero (by simp)
  have e1 : A * 3^(m+j) = 3^j * (A * 3^m) := by
    rw [Nat.pow_add, Nat.mul_comm (3^m) (3^j), ← Nat.mul_assoc, Nat.mul_comm A (3^j), Nat.mul_assoc]
  have e2 : B ≤ 3^j * B := Nat.le_mul_of_pos_left B hj
  rw [e1, Nat.mul_add]
  omega

theorem s_two_terms (P₁ P₀ e : Nat) : s (P₁ * 3^e + P₀) ≤ s P₁ + s P₀ := by
  have h1 := sa (P₁ * 3^e) P₀
  have h2 : s (P₁ * 3^e) = s P₁ := by rw [Nat.mul_comm, sp]
  omega

end IntegerComplexity.Atlas

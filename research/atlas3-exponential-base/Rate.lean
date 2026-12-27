import IntegerComplexity.Atlas3.ExponentialBase
import IntegerComplexity.Atlas2.Exponential.Packing

/-!
Atlas III A, RQ-15. An all-integer formulation of convergence on real unit
intervals. The second import comes from the fixed revision of PR #34.
Use check-rate.sh to combine the sources without altering either branch.
-/

namespace IntegerComplexity.Atlas.BaseTwo
open Exponential

private theorem square_le {m : Nat} (hm : 4 ≤ m) : m*m ≤ 2^m := by
  obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le hm
  induction i with
  | zero => decide
  | succ i ih =>
    rw [← Nat.add_assoc, Nat.pow_succ, Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_one]
    have := Nat.mul_le_mul_right (4+i) (show 4 ≤ 4+i by omega)
    omega

/-- With m = floor(d/(4p)), even d+3 is covered by 2^m past a quadratic threshold. -/
private theorem short_width (p d : Nat) (hp : 1 ≤ p)
    (hd : (8*p+8)*(4*p) ≤ d) :
    d+3 ≤ 2^(d/(4*p)) ∧ (13+2*(d/(4*p)))*p ≤ d := by
  let m := d/(4*p)
  have hm : 8*p+8 ≤ m := (Nat.le_div_iff_mul_le (by omega : 0 < 4*p)).mpr hd
  have h1 : d < 4*p*(m+1) := Nat.lt_mul_div_succ d (by omega)
  rw [Nat.mul_add, Nat.mul_one] at h1
  have h2 := Nat.mul_le_mul_right m hm
  rw [Nat.add_mul, Nat.mul_assoc] at h2
  rw [Nat.mul_assoc] at h1
  have h3 : 4*p*m ≤ d := Nat.mul_div_le d (4*p)
  rw [Nat.mul_assoc, Nat.mul_comm p] at h3
  constructor
  · have hs := square_le (show 4 ≤ m by omega)
    change d+3 ≤ 2^m
    omega
  · have h4 := Nat.mul_le_mul_right p (show 13 ≤ m by omega)
    change (13+2*m)*p ≤ d
    rw [Nat.add_mul, Nat.mul_assoc]
    omega

private theorem power_bound {d m : Nat} (h : d+3 ≤ 2^m) :
    envelope (d+1) ≤ 2^(d+(13+2*m)) := by
  have h1 : (d+1+2)*(d+1) ≤ 2^(2*m) := by
    rw [Nat.mul_comm 2 m, Nat.pow_mul, Nat.pow_two]
    exact Nat.mul_le_mul h (by omega)
  have he : unitWidth (d+1)*(12*(d+1)) = 288*((d+1+2)*(d+1)) := by
    unfold unitWidth
    rw [Nat.mul_assoc 24, Nat.mul_left_comm (d+1+2), ← Nat.mul_assoc 24]
  unfold envelope
  rw [he, show d+(13+2*m) = d+1+1+(11+2*m) by omega, Nat.pow_add 2 (d+1+1),
    Nat.pow_add 2 11]
  apply Nat.mul_le_mul_left
  have : 0 < 2^(2*m) := Nat.pow_pos (by decide)
  omega

/-- For every positive integer p and every sufficiently large integer d:
a witness admissible at d gives the lower rate even with exponent d+1,
and EVERY witness admissible at d+1 satisfies the upper rate even with
exponent d. Hence the interval [d,d+1] is covered without rounding D. -/
theorem rate (p d : Nat) (hp : 1 ≤ p) (hd : (8*p+8)*(4*p) ≤ d) :
    (∃ n, 1 < n ∧ 3^star n < 3^d*n^3 ∧ 2^((d+1)*(p-1)) ≤ (K n)^p) ∧
    (∀ n, 0 < n → 3^star n ≤ 3^(d+1)*n^3 → (K n)^p ≤ 2^(d*(p+1))) := by
  have hsize := Nat.mul_le_mul_right (4*p) (show 2 ≤ 8*p+8 by omega)
  have hd6 : 6 ≤ d := by omega
  constructor
  · obtain ⟨n, _, hn, hk, hs⟩ := dyadic_lower (d-4) 0 (by omega)
    rw [Nat.sub_add_cancel (by omega : 4 ≤ d)] at hs
    refine ⟨n, hn, hs, Nat.le_trans ?_ (Nat.pow_le_pow_left hk p)⟩
    rw [← Nat.pow_mul]
    apply Nat.pow_le_pow_right (by decide)
    rw [Nat.mul_sub, Nat.mul_one, Nat.add_mul, Nat.one_mul, Nat.sub_mul]
    omega
  · intro n hn hc
    obtain ⟨hw,hex⟩ := short_width p d hp hd
    have hu := Nat.le_trans (upper_integer hn hc) (power_bound hw)
    refine Nat.le_trans (Nat.pow_le_pow_left hu p) ?_
    rw [← Nat.pow_mul]
    apply Nat.pow_le_pow_right (by decide)
    rw [Nat.add_mul, Nat.mul_add d, Nat.mul_one]
    omega

end IntegerComplexity.Atlas.BaseTwo

#check IntegerComplexity.Atlas.BaseTwo.rate
#print axioms IntegerComplexity.Atlas.BaseTwo.rate

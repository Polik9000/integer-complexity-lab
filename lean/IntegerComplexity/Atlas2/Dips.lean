import IntegerComplexity.Atlas2.Family
import IntegerComplexity.Atlas.Results

/-! T0014, Věta 3: dips below the affine law `C (3^k + b) = 3k + F 1 b`.

For `p ≥ 1`, `m = 2^p`, `j < m`, `b = 3^m - 1 - 3^j`, `q + p + 3 ≤ 2m`, `k = j + m*2^q`:

* `dip_factor`: `3^k + b = (3^m - 1) * (3^j * R + 1)` with `R = dipR m q = Σ_{i<2^q} 3^(m*i)`;
* `dip_mersenne`: `C (3^m - 1) ≤ 3m + p - 1` (from `3^(2^(p+1)) - 1 = (3^(2^p) - 1)(3^(2^p) + 1)`);
* `dipR_cost`: `C R ≤ 3m(2^q - 1) + q + 1`;
* `dip_upper`: `C (3^k + b) ≤ 3k + p + q + 1`;
* `dip_digits`: `s b = 2m - 1`;
* `dip`: `C (3^k + b) < 3k + F 1 b`; `dip_corollary`: the case `j = 0`, `q = 2m - p - 3`. -/
namespace IntegerComplexity.Atlas

/-- `dipR m q = Σ_{i < 2^q} 3^(m*i)`, built by doubling: `R_{q+1} = R_q * (3^(m*2^q) + 1)`. -/
def dipR (m : Nat) : Nat → Nat
  | 0 => 1
  | q+1 => dipR m q * (3^(m*2^q) + 1)

theorem dipR_pos (m q : Nat) : 0 < dipR m q := by
  induction q with
  | zero => simp [dipR]
  | succ q ih => exact Nat.mul_pos ih (Nat.succ_pos _)

/-- Geometric sum: `(3^m - 1) * R + 1 = 3^(m*2^q)`. -/
theorem dipR_geom (m q : Nat) : (3^m - 1) * dipR m q + 1 = 3^(m*2^q) := by
  induction q with
  | zero => have := pp m; simp [dipR]; omega
  | succ q ih =>
    have e : 3^(m*2^(q+1)) = 3^(m*2^q) * 3^(m*2^q) := by
      rw [Nat.pow_succ, ← Nat.mul_assoc, Nat.pow_mul, Nat.pow_two]
    rw [dipR, e, ← Nat.mul_assoc]
    generalize (3^m - 1) * dipR m q = A at ih ⊢
    generalize 3^(m*2^q) = X at ih ⊢
    subst ih
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
    omega

/-- (i) The factorization `3^k + b = (3^m - 1) * (3^j * R + 1)`. -/
theorem dip_factor (m j q : Nat) (hj : j < m) :
    3^(j+m*2^q) + (3^m - 1 - 3^j) = (3^m - 1) * (3^j * dipR m q + 1) := by
  have hg := dipR_geom m q
  have hlt := Nat.pow_lt_pow_right (by decide : 1 < 3) hj
  have e1 : (3^m - 1) * (3^j * dipR m q + 1) = 3^j * ((3^m - 1) * dipR m q) + (3^m - 1) := by
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm]
  have e2 : 3^(j+m*2^q) = 3^j * ((3^m - 1) * dipR m q) + 3^j := by
    rw [Nat.pow_add, ← hg, Nat.mul_add, Nat.mul_one]
  rw [e1, e2]
  generalize 3^j * ((3^m - 1) * dipR m q) = D
  generalize 3^j = u at hlt ⊢
  generalize 3^m = v at hlt ⊢
  omega

/-- (ii) `C (3^(2^p) - 1) ≤ 3*2^p + p - 1`, stated without subtraction. -/
theorem dip_mersenne (p : Nat) (hp : 1 ≤ p) : C (3^(2^p) - 1) + 1 ≤ 3*2^p + p := by
  induction p with
  | zero => omega
  | succ p ih =>
    rcases Nat.eq_zero_or_pos p with rfl | hp0
    · rw [show 3^(2^(0+1)) - 1 = 2*(2*2) by decide]
      have h1 := cm (show 0 < 2 by decide) (show 0 < 2*2 by decide)
      have h2 := cm (show 0 < 2 by decide) (show 0 < 2 by decide)
      have h3 : C 2 ≤ 2 := cu (by decide)
      simp only [Nat.pow_succ, Nat.pow_zero]
      omega
    · have ih := ih hp0
      have hX := pp (2^p)
      have e : 3^(2^(p+1)) - 1 = (3^(2^p) - 1) * (3^(2^p) + 1) := by
        rw [Nat.pow_succ, Nat.pow_mul, Nat.pow_two]
        generalize 3^(2^p) = X at hX ⊢
        obtain ⟨Y, rfl⟩ : ∃ Y, X = Y + 1 := ⟨X - 1, by omega⟩
        simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul, Nat.add_sub_cancel]
        omega
      rw [e]
      have h3 : 3 ≤ 3^(2^p) := by
        have := Nat.pow_le_pow_right (show 3 > 0 by decide) (Nat.two_pow_pos p)
        simpa using this
      have h1 := cm (show 0 < 3^(2^p) - 1 by omega) (show 0 < 3^(2^p) + 1 by omega)
      have h2 := ca (pp (2^p)) (show 0 < 1 by decide)
      rw [power_cost (Nat.two_pow_pos p), one] at h2
      rw [Nat.pow_succ 2 p]
      omega

/-- (iii) `C R ≤ 3m(2^q - 1) + q + 1`, stated without subtraction. -/
theorem dipR_cost (m q : Nat) (hm : 0 < m) : C (dipR m q) + 3*m ≤ 3*(m*2^q) + q + 1 := by
  induction q with
  | zero => simp [dipR, one]; omega
  | succ q ih =>
    rw [dipR]
    have h1 := cm (dipR_pos m q) (show 0 < 3^(m*2^q) + 1 from Nat.succ_pos _)
    have h2 := ca (pp (m*2^q)) (show 0 < 1 by decide)
    rw [power_cost (Nat.mul_pos hm (Nat.two_pow_pos q)), one] at h2
    rw [show m*2^(q+1) = m*2^q*2 by rw [Nat.pow_succ, Nat.mul_assoc]]
    omega

/-- (iv) `C (3^k + b) ≤ 3k + p + q + 1`. -/
theorem dip_upper (p j q : Nat) (hp : 1 ≤ p) (hj : j < 2^p) :
    C (3^(j+2^p*2^q) + (3^(2^p) - 1 - 3^j)) ≤ 3*(j+2^p*2^q) + p + q + 1 := by
  have hm := Nat.two_pow_pos p
  rw [dip_factor _ _ _ hj]
  have h3 : 3 ≤ 3^(2^p) := by
    have := Nat.pow_le_pow_right (show 3 > 0 by decide) hm
    simpa using this
  have hR := dipR_pos (2^p) q
  have hjR := pos hR j
  have h1 := cm (show 0 < 3^(2^p) - 1 by omega) (show 0 < 3^j * dipR (2^p) q + 1 by omega)
  have h2 := ca hjR (show 0 < 1 by decide)
  have h4 := scale hR j
  have h5 := dip_mersenne p hp
  have h6 := dipR_cost (2^p) q hm
  rw [one] at h2
  omega

/-- (v) `b = 3^m - 1 - 3^j` has ternary digits `2` except a `1` at position `j`. -/
theorem dip_digits (m j : Nat) (hj : j < m) : s (3^m - 1 - 3^j) = 2*m - 1 := by
  obtain ⟨t, rfl⟩ : ∃ t, m = j + 1 + t := ⟨m - j - 1, by omega⟩
  have hu := pp j
  have hv := pp t
  have e : 3^(j+1+t) - 1 - 3^j = 3^(j+1) * (3^t - 1) + (3^j * 1 + (3^j - 1)) := by
    rw [Nat.pow_add 3 (j+1) t, Nat.pow_succ]
    have h1 : 3^j*3*(3^t-1) + 3^j*3 = 3^j*3*3^t := by
      rw [← Nat.mul_succ]
      congr 1
      omega
    omega
  rw [e, blocks _ (show 3^j*1 + (3^j-1) < 3^(j+1) by rw [Nat.pow_succ]; omega),
    blocks _ (show 3^j - 1 < 3^j by omega), full, full, s1]
  omega

/-- T0014, Věta 3: for `p ≥ 1`, `m = 2^p`, `j < m`, `q + p + 3 ≤ 2m`, `k = j + m*2^q` and
`b = 3^m - 1 - 3^j`, the affine law for `a = 1` fails strictly at `k`:
`C (3^k + b) < 3k + F 1 b`. -/
theorem dip (p j q : Nat) (hp : 1 ≤ p) (hj : j < 2^p) (hq : q + p + 3 ≤ 2*2^p) :
    C (3^(j+2^p*2^q) + (3^(2^p) - 1 - 3^j)) < 3*(j+2^p*2^q) + F 1 (3^(2^p) - 1 - 3^j) := by
  rw [F_one, dip_digits _ _ hj]
  have := dip_upper p j q hp hj
  omega

/-- Corollary (`j = 0`, `q = 2m - p - 3`): for every `p ≥ 1` the pair `(1, 3^(2^p) - 2)`
has a `k ≥ 2^(2*2^p - 3)` with `C (3^k + b) ≠ 3k + F 1 b`. -/
theorem dip_corollary (p : Nat) (hp : 1 ≤ p) :
    ∃ k, 2^(2*2^p - 3) ≤ k ∧ C (3^k + (3^(2^p) - 2)) ≠ 3*k + F 1 (3^(2^p) - 2) := by
  have hb : 3^(2^p) - 2 = 3^(2^p) - 1 - 3^0 := by rw [Nat.pow_zero]; omega
  have hlt : p < 2^p := Nat.lt_pow_self (by decide)
  refine ⟨0 + 2^p*2^(2*2^p - p - 3), ?_, ?_⟩
  · rw [← Nat.pow_add, show p + (2*2^p - p - 3) = 2*2^p - 3 by omega]
    omega
  · rw [hb]
    exact Nat.ne_of_lt (dip p 0 _ hp (Nat.two_pow_pos p) (by omega))

end IntegerComplexity.Atlas

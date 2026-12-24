import IntegerComplexity.Atlas2.DipsA

/-! T0021: dips below the affine law for a prime coefficient, from any factorization
`D * R + 1 = 3^M` (odd divisors of `3^M - 1` included).

* `Path.prime_lower`: if the only divisors of `a` are `1` and `a`, and the offset is below `a`, every
  score certificate pays the full ternary digit sum: `s y + star a ≤ z`.
* `F_prime`: under the same hypotheses `F a b = star a + s b`.
* `dipG_factor`: `D * (3^j*a*(R*dipR M q) + B) = 3^(j+M*2^q)*a + (B*D - a*3^j)`.
* `dipG_upper`: the resulting cost bound, stated without subtraction.
* `dipG`: if `b = B*D - a*3^j < a`, `a` has no proper divisors and
  `C D + C R + C B + C (3^j*a) + q + 1 < 3*M + star a + s b + 3*j`, then
  `C (3^k*a + b) < 3k + F a b` at `k = j + M*2^q`. -/
namespace IntegerComplexity.Atlas

/-- Along a score certificate for a coefficient without proper divisors and an offset below it,
the score pays the digit sum of the offset. -/
theorem Path.prime_lower {a y z : Nat} (h : Path a y z) (ha : 0 < a) :
    (∀ u, u ∣ a → u = 1 ∨ u = a) → y < a → s y + star a ≤ z := by
  induction h with
  | stop a =>
    intro _ _
    rw [sz, Nat.zero_add]
    exact Nat.le_refl _
  | @plus a x y z hx p ih =>
    intro hp hy
    have h1 := ih ha hp (by omega)
    have h2 := sC hx
    have h3 := sa x y
    omega
  | @times u c r y z hu _ _ hy p ih =>
    intro hp hlt
    have hc : 0 < c := Nat.pos_of_mul_pos_left ha
    have h3r := pp r
    rcases hp u (Nat.dvd_mul_right u c) with h1 | h1
    · subst h1
      rw [Nat.one_mul] at hp hlt ⊢
      rw [Nat.mul_one] at hlt ⊢
      have hyc : y < c := by
        have : y ≤ 3^r*y := Nat.le_mul_of_pos_left y h3r
        omega
      have h2 := ih hc hp hyc
      rw [sp]
      omega
    · have hc1 : c = 1 := by
        have e : u*c = u*1 := by rw [Nat.mul_one]; exact h1.symm
        exact Nat.eq_of_mul_eq_mul_left hu e
      subst hc1
      have : u ≤ 3^r*u*y := by
        have e1 : u ≤ 3^r*u := Nat.le_mul_of_pos_left u h3r
        have e2 : 3^r*u ≤ 3^r*u*y := Nat.le_mul_of_pos_right _ hy
        omega
      rw [Nat.mul_one] at hlt
      omega

/-- For a coefficient without proper divisors and an offset below it, `F a b = star a + s b`. -/
theorem F_prime {a b : Nat} (ha : 0 < a) (hp : ∀ u, u ∣ a → u = 1 ∨ u = a) (hb : b < a) :
    F a b = star a + s b := by
  have h1 := (best a b).prime_lower ha hp hb
  have h2 := (pure a b).bound
  omega

/-- The factorization behind the dips: `D * (3^j*a*(R*dipR M q) + B) = 3^(j+M*2^q)*a + (B*D - a*3^j)`. -/
theorem dipG_factor (a D R B M j q : Nat) (hDR : D*R + 1 = 3^M) (hle : a*3^j ≤ B*D) :
    D * (3^j*a*(R*dipR M q) + B) = 3^(j+M*2^q)*a + (B*D - a*3^j) := by
  have hg := dipR_geom M q
  have h3 : 3^M - 1 = D*R := by omega
  rw [h3] at hg
  have e1 : D * (3^j*a*(R*dipR M q) + B) = 3^j*a*(D*R*dipR M q) + B*D := by
    rw [Nat.mul_add, Nat.mul_comm D B]
    congr 1
    ac_rfl
  have e2 : 3^(j+M*2^q)*a = 3^j*a*(D*R*dipR M q) + 3^j*a := by
    rw [Nat.pow_add, ← hg]
    generalize D*R*dipR M q = X
    rw [Nat.mul_add, Nat.add_mul, Nat.mul_one]
    ac_rfl
  rw [e1, e2, Nat.mul_comm a (3^j)]
  rw [Nat.mul_comm a (3^j)] at hle
  generalize 3^j*a*(D*R*dipR M q) = X
  generalize 3^j*a = u at hle ⊢
  omega

/-- Cost bound from the factorization, without subtraction. -/
theorem dipG_upper (a D R B M j q : Nat) (ha : 0 < a) (hD : 0 < D) (hR : 0 < R) (hB : 0 < B)
    (hM : 0 < M) (hDR : D*R + 1 = 3^M) (hle : a*3^j ≤ B*D) :
    C (3^(j+M*2^q)*a + (B*D - a*3^j)) + 3*M ≤
      C D + C R + C B + C (3^j*a) + 3*(M*2^q) + q + 1 := by
  rw [← dipG_factor a D R B M j q hDR hle]
  have hP := dipR_pos M q
  have hja := pos ha j
  have hRP : 0 < R*dipR M q := Nat.mul_pos hR hP
  have hX : 0 < 3^j*a*(R*dipR M q) := Nat.mul_pos hja hRP
  have h1 := cm hD (show 0 < 3^j*a*(R*dipR M q) + B by omega)
  have h2 := ca hX hB
  have h3 := cm hja hRP
  have h4 := cm hR hP
  have h5 := dipR_cost M q hM
  omega

/-- Dips for a coefficient without proper divisors. -/
theorem dipG (a D R B M j q b : Nat) (ha : 0 < a) (hD : 0 < D) (hR : 0 < R) (hB : 0 < B)
    (hM : 0 < M) (hDR : D*R + 1 = 3^M) (hle : a*3^j ≤ B*D) (hb : b = B*D - a*3^j)
    (hp : ∀ u, u ∣ a → u = 1 ∨ u = a) (hba : b < a)
    (hq : C D + C R + C B + C (3^j*a) + q + 1 < 3*M + star a + s b + 3*j) :
    C (3^(j+M*2^q)*a + b) < 3*(j+M*2^q) + F a b := by
  rw [F_prime ha hp hba]
  have hu := dipG_upper a D R B M j q ha hD hR hB hM hDR hle
  rw [← hb] at hu
  have e : 3*(j+M*2^q) = 3*j + 3*(M*2^q) := by rw [Nat.mul_add]
  rw [e]
  omega

end IntegerComplexity.Atlas

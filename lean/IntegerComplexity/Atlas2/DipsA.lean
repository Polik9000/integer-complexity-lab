import IntegerComplexity.Atlas2.Dips

/-! Dips below the affine law for a general coefficient `a`.

* `Path.weight`: along any score certificate `Path a y z`, for every multiplier `V`
  with `s (V*U) ≤ S` for all divisors `U ∣ a`, `s (V*y) + S * star a ≤ S * z`.
* `F_lower`: `s b + S * star a ≤ S * F a b` whenever `s U ≤ S` for all `U ∣ a`.
* `sigma`: an explicit choice of `S` (the maximum of `s U` over divisors `U` of `a`).
* `dipA_factor`: `(3^m - 1) * (3^j*a*R + 1) = 3^k*a + b` with `R = dipR m q`,
  `k = j + m*2^q`, `b = 3^m - 1 - a*3^j`.
* `dipA_upper`: `C (3^k*a + b) ≤ 3k + star a + p + q + 1` for `m = 2^p`, `K a ≤ j`.
* `dipA`: if moreover `S*(p+q+2) ≤ 2m - s a`, then `C (3^k*a + b) < 3k + F a b`. -/
namespace IntegerComplexity.Atlas

/-- The weight invariant along a score certificate. -/
theorem Path.weight {a y z : Nat} (h : Path a y z) (ha : 0 < a) :
    ∀ V S : Nat, (∀ U, U ∣ a → s (V*U) ≤ S) → s (V*y) + S * star a ≤ S * z := by
  induction h with
  | stop a =>
    intro V S _
    rw [Nat.mul_zero, sz, Nat.zero_add]
    exact Nat.le_refl _
  | @plus a x y z hx p ih =>
    intro V S hS
    have h1 := ih ha V S hS
    have hV : s V ≤ S := by
      have := hS 1 (Nat.one_dvd a)
      rwa [Nat.mul_one] at this
    have h2 : s (V*x) ≤ S * C x :=
      Nat.le_trans (sm V x) (Nat.mul_le_mul hV (sC hx))
    have h3 := sa (V*x) (V*y)
    rw [Nat.mul_add, Nat.mul_add]
    omega
  | @times u c r y z hu _ _ hy p ih =>
    intro V S hS
    have hc : 0 < c := Nat.pos_of_mul_pos_left ha
    have h1 := ih hc (V*u) S (fun U hU => by
      have := hS (u*U) (Nat.mul_dvd_mul_left u hU)
      rwa [← Nat.mul_assoc] at this)
    have e : V*(3^r*u*y) = 3^r*(V*u*y) := by ac_rfl
    rw [e, sp]
    have h2 : star (u*c) ≤ L u r + star c :=
      Nat.le_trans (star_mul hu hc) (Nat.add_le_add_right (star_le u r) _)
    have h3 := Nat.mul_le_mul_left S h2
    rw [Nat.mul_add] at h3 ⊢
    omega

/-- Goal 1: the optimal score pays for the ternary weight of the offset. -/
theorem F_lower {a b S : Nat} (ha : 0 < a) (hS : ∀ U, U ∣ a → s U ≤ S) :
    s b + S * star a ≤ S * F a b := by
  have h := (best a b).weight ha 1 S (fun U hU => by rw [Nat.one_mul]; exact hS U hU)
  rwa [Nat.one_mul] at h

/-- Goal 1, subtractive form. -/
theorem F_lower' {a b S : Nat} (ha : 0 < a) (hS : ∀ U, U ∣ a → s U ≤ S) :
    star a ≤ F a b ∧ s b ≤ S * (F a b - star a) := by
  have h := F_lower (b := b) ha hS
  have hl := (best a b).lower ha
  refine ⟨hl, ?_⟩
  rw [Nat.mul_sub]
  omega

/-- The largest ternary weight of a divisor of `a` (divisors are found among `1, …, a`). -/
def sigma (a : Nat) : Nat :=
  (List.range (a+1)).foldr (fun U acc => if a % U = 0 then max (s U) acc else acc) 0

theorem sigma_aux (a U : Nat) (hU : a % U = 0) :
    ∀ l : List Nat, U ∈ l →
      s U ≤ l.foldr (fun U acc => if a % U = 0 then max (s U) acc else acc) 0 := by
  intro l
  induction l with
  | nil => intro h; cases h
  | cons x l ih =>
    intro h
    rw [List.foldr_cons]
    rcases List.mem_cons.mp h with rfl | h
    · rw [ite_eq_left hU]; exact Nat.le_max_left _ _
    · have := ih h
      by_cases hx : a % x = 0
      · rw [ite_eq_left hx]; exact Nat.le_trans this (Nat.le_max_right _ _)
      · rw [ite_eq_right hx]; exact this

theorem sigma_spec {a : Nat} (ha : 0 < a) : ∀ U, U ∣ a → s U ≤ sigma a := by
  intro U hU
  have hle := Nat.le_of_dvd ha hU
  exact sigma_aux a U (Nat.mod_eq_zero_of_dvd hU) _ (List.mem_range.mpr (by omega))

/-- Goal 1 with `S = sigma a`. -/
theorem F_lower_sigma {a : Nat} (ha : 0 < a) (b : Nat) :
    s b + sigma a * star a ≤ sigma a * F a b :=
  F_lower ha (sigma_spec ha)

/-- Ternary complement: `s x + s (3^m - 1 - x) = 2m` for `x < 3^m`. -/
theorem complement (m : Nat) : ∀ x, x < 3^m → s x + s (3^m - 1 - x) = 2*m := by
  induction m with
  | zero => intro x hx; simp at hx; subst hx; simp
  | succ m ih =>
    intro x hx
    rw [Nat.pow_succ] at hx ⊢
    have h := ih (x/3) (by omega)
    have hp := pp m
    rw [show 3^m*3 - 1 - x = 3*(3^m - 1 - x/3) + (2 - x%3) by omega,
      low _ _ (by omega), digit x]
    omega

/-- The factorization `(3^m - 1) * (3^j*a*R + 1) = 3^k*a + b`. -/
theorem dipA_factor (a m j q : Nat) (hlt : a*3^j < 3^m) :
    (3^m - 1) * (3^j*a*dipR m q + 1) = 3^(j+m*2^q)*a + (3^m - 1 - a*3^j) := by
  have hg := dipR_geom m q
  have e1 : (3^m - 1) * (3^j*a*dipR m q + 1) = 3^j*a*((3^m - 1) * dipR m q) + (3^m - 1) := by
    rw [Nat.mul_add, Nat.mul_one, Nat.mul_left_comm]
  have e2 : 3^(j+m*2^q)*a = 3^j*a*((3^m - 1) * dipR m q) + 3^j*a := by
    rw [Nat.pow_add, ← hg, Nat.mul_add, Nat.mul_one, Nat.add_mul]; ac_rfl
  rw [e1, e2, Nat.mul_comm a (3^j)]
  rw [Nat.mul_comm a (3^j)] at hlt
  generalize 3^j*a*((3^m - 1) * dipR m q) = D
  generalize 3^j*a = u at hlt ⊢
  omega

/-- Upper bound: `C (3^k*a + b) ≤ 3k + star a + p + q + 1`. -/
theorem dipA_upper (a j p q : Nat) (ha : 0 < a) (hj : K a ≤ j) (hp : 1 ≤ p)
    (hlt : a*3^j < 3^(2^p)) :
    C (3^(j+2^p*2^q)*a + (3^(2^p) - 1 - a*3^j)) ≤ 3*(j+2^p*2^q) + star a + p + q + 1 := by
  have hm := Nat.two_pow_pos p
  rw [← dipA_factor a (2^p) j q hlt]
  have h3 : 3 ≤ 3^(2^p) := by
    have := Nat.pow_le_pow_right (show 3 > 0 by decide) hm
    simpa using this
  have hR := dipR_pos (2^p) q
  have hja := pos ha j
  have hjaR : 0 < 3^j*a*dipR (2^p) q := Nat.mul_pos hja hR
  have h1 := cm (show 0 < 3^(2^p) - 1 by omega) (show 0 < 3^j*a*dipR (2^p) q + 1 by omega)
  have h2 := ca hjaR (show 0 < 1 by decide)
  have h4 := cm hja hR
  have h5 := dip_mersenne p hp
  have h6 := dipR_cost (2^p) q hm
  have h7 := price ha j
  rw [tail ha hj] at h7
  rw [one] at h2
  omega

/-- Goal 2: for `m = 2^p`, `K a ≤ j`, `a*3^j < 3^m`, `b = 3^m - 1 - a*3^j`,
`k = j + m*2^q`, and `S` bounding `s` on the divisors of `a` with
`S*(p+q+2) ≤ 2m - s a`, the affine law fails strictly at `k`. -/
theorem dipA (a j p q m b S : Nat) (ha : 0 < a) (hj : K a ≤ j) (hp : 1 ≤ p)
    (hm : m = 2^p) (hlt : a*3^j < 3^m) (hb : b = 3^m - 1 - a*3^j)
    (hS : ∀ U, U ∣ a → s U ≤ S) (hq : S*(p+q+2) ≤ 2*m - s a) :
    C (3^(j+m*2^q)*a + b) < 3*(j+m*2^q) + F a b := by
  subst hm hb
  have hu := dipA_upper a j p q ha hj hp hlt
  have hl := F_lower (b := 3^(2^p) - 1 - a*3^j) ha hS
  have hc := complement (2^p) (a*3^j) hlt
  rw [Nat.mul_comm a (3^j), sp] at hc
  rw [Nat.mul_comm a (3^j)] at hl hu ⊢
  have hS1 : 1 ≤ S := by have := hS 1 (Nat.one_dvd a); rwa [s1] at this
  have hst := (best a (3^(2^p) - 1 - 3^j*a)).lower ha
  have hF : p+q+2 ≤ F a (3^(2^p) - 1 - 3^j*a) - star a := by
    apply Nat.le_of_mul_le_mul_left _ hS1
    rw [Nat.mul_sub]
    omega
  omega

end IntegerComplexity.Atlas

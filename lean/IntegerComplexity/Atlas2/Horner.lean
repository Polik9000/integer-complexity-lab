import IntegerComplexity.Atlas.Stable

/-! # Horner certificates of T0054 (loop task T0060)

T0054 Věta 2 and Tvrzení 3 bound how far a periodic ("Horner") certificate can pump a violation of (Q⁻) / (Q⁺):
the number of periods `t` is at most `(Δ(a) + C(c) + 1)/C(d)` resp. `(Δ(a) + 2)/C(3^p − 1)`, not the length of the run.

Minus side (Věta 2). Let `M y₀ + c = 3^K a` and `M d = c(3^e − 1)`. The cofactors `y_t` (`hornerY`) satisfy
`y_{t+1} = 3^e y_t + d` and `M y_t + c = 3^(K+te) a` (`horner_eq`). The certificate bound is
`B_t = C M + C y₀ + t(3e + C d)`, and `C(3^(K+te) a) ≤ B_t + C c` (`horner_bound`, `horner_cert`).
* `horner_minus`: `B_t ≤ 3(K+te) + C a + 1` implies `t·C d + C(3^K a) ≤ C a + 3K + C c + 1`, i.e.
  `t·C(d) ≤ Δ_K(a) + C(c) + 1` with `Δ_K(a) = C a + 3K − C(3^K a)`.
* `horner_minus_delta`: the same with `Δ(a) = C a − C_*(a)` (`Delta`).

Plus side, alternating class (Tvrzení 3). Let `q = 3^p`, `3^j a = k(q+1) + 1`. With `G₀ = k`, `G_{t+1} = q² G_t + (q − 1)`
(`altG`) one has `3^(j+p+2pt) a + 1 = (q+1)(1 + q G_t)` (`alt_eq`); the certificate bound is
`B_t = C(q+1) + 1 + 3p + C k + t(6p + C(q−1))` (`alt_cert`).
* `alt_plus`: `B_t ≤ 3(j+p+2pt) + C a + 2` implies `t·C(q−1) + C(3^j a) ≤ C a + 3j + 2`, i.e. `t·C(3^p−1) ≤ Δ_j(a) + 2`.
* `alt_plus_delta`: the same with `Δ(a)`.
-/

namespace IntegerComplexity.Atlas

/-! ## Minus side (T0054 Věta 2) -/

/-- Cofactors of a Horner certificate: `y₀`, then `y_{t+1} = 3^e y_t + d`. -/
def hornerY (y0 d e : Nat) : Nat → Nat
  | 0 => y0
  | t+1 => 3^e * hornerY y0 d e t + d

theorem hornerY_pos {y0 d e : Nat} (h : 0 < y0) : ∀ t, 0 < hornerY y0 d e t
  | 0 => h
  | t+1 => by
    show 0 < 3^e * hornerY y0 d e t + d
    have := Nat.mul_pos (pp e) (hornerY_pos (d := d) (e := e) h t)
    omega

/-- The recursion of Věta 2: `M y_t + c = 3^(K+te) a`. -/
theorem horner_eq {a c M y0 d e K : Nat} (hy : M*y0 + c = 3^K*a) (hd : M*d = c*(3^e-1)) :
    ∀ t, M * hornerY y0 d e t + c = 3^(K+t*e)*a
  | 0 => by simpa [hornerY] using hy
  | t+1 => by
    have ih := horner_eq hy hd t
    show M * (3^e * hornerY y0 d e t + d) + c = 3^(K+(t+1)*e)*a
    have hq : 1 ≤ 3^e := pp e
    have h1 : c*(3^e-1) + c = c*3^e := by
      rw [← Nat.mul_succ]; congr 1; omega
    have h2 : 3^(K+(t+1)*e)*a = 3^e*(3^(K+t*e)*a) := by
      rw [Nat.succ_mul, ← Nat.add_assoc, Nat.pow_add, Nat.mul_comm (3^(K+t*e)) (3^e), Nat.mul_assoc]
    have h3 : M * (3^e * hornerY y0 d e t + d) = 3^e * (M * hornerY y0 d e t) + M*d := by
      rw [Nat.mul_add, Nat.mul_left_comm]
    have h4 : 3^e*(3^(K+t*e)*a) = 3^e * (M * hornerY y0 d e t) + 3^e*c := by
      rw [← ih, Nat.mul_add]
    have h5 : c*3^e = 3^e*c := Nat.mul_comm _ _
    omega

/-- The cost of the cofactors: `C y_t ≤ C y₀ + t(3e + C d)`. -/
theorem horner_bound {y0 d e : Nat} (hy0 : 0 < y0) (hd : 0 < d) :
    ∀ t, C (hornerY y0 d e t) ≤ C y0 + t*(3*e + C d)
  | 0 => by simp [hornerY]
  | t+1 => by
    have ih := horner_bound (e := e) hy0 hd t
    show C (3^e * hornerY y0 d e t + d) ≤ C y0 + (t+1)*(3*e + C d)
    have hY := hornerY_pos (d := d) (e := e) hy0 t
    have h1 := ca (Nat.mul_pos (pp e) hY) hd
    have h2 := scale hY e
    rw [Nat.succ_mul]
    omega

/-- The Horner certificate at `K + te`: `C(3^(K+te) a) ≤ B_t + C c`. -/
theorem horner_cert {a c M y0 d e K : Nat} (hM : 0 < M) (hc : 0 < c) (hy0 : 0 < y0) (hd0 : 0 < d)
    (hy : M*y0 + c = 3^K*a) (hd : M*d = c*(3^e-1)) (t : Nat) :
    C (3^(K+t*e)*a) ≤ C M + C y0 + t*(3*e + C d) + C c := by
  rw [← horner_eq hy hd t]
  have hY := hornerY_pos (d := d) (e := e) hy0 t
  have h1 := ca (Nat.mul_pos hM hY) hc
  have h2 := cm hM hY
  have h3 := horner_bound (e := e) hy0 hd0 t
  omega

/-- **T0054 Věta 2.** If the Horner bound `B_t` proves a violation, `B_t ≤ 3(K+te) + C a + 1`, then
`t·C(d) ≤ Δ_K(a) + C(c) + 1`, stated without subtraction. -/
theorem horner_minus {a c M y0 d e K t : Nat} (hM : 0 < M) (hc : 0 < c) (hy0 : 0 < y0)
    (hy : M*y0 + c = 3^K*a)
    (hB : C M + C y0 + t*(3*e + C d) ≤ 3*(K + t*e) + C a + 1) :
    t * C d + C (3^K*a) ≤ C a + 3*K + C c + 1 := by
  have h1 : C (3^K*a) ≤ C M + C y0 + C c := by
    rw [← hy]
    have := ca (Nat.mul_pos hM hy0) hc
    have := cm hM hy0
    omega
  have h2 : t*(3*e + C d) = 3*(t*e) + t*C d := by rw [Nat.mul_add, Nat.mul_left_comm]
  have h3 : 3*(K+t*e) = 3*K + 3*(t*e) := Nat.mul_add 3 K (t*e)
  omega

/-- **T0054 Věta 2**, second inequality: `t·C(d) ≤ Δ(a) + C(c) + 1`. -/
theorem horner_minus_delta {a c M y0 d e K t : Nat} (ha : 0 < a) (hM : 0 < M) (hc : 0 < c) (hy0 : 0 < y0)
    (hy : M*y0 + c = 3^K*a)
    (hB : C M + C y0 + t*(3*e + C d) ≤ 3*(K + t*e) + C a + 1) :
    t * C d ≤ Delta a + C c + 1 := by
  have h := horner_minus hM hc hy0 hy hB
  have e1 := price ha K
  have e2 := star_le a K
  have e3 := starC a
  unfold Delta
  omega

/-! ## Plus side, alternating class (T0054 Tvrzení 3) -/

/-- `G₀ = k`, `G_{t+1} = q² G_t + (q − 1)`. -/
def altG (q k : Nat) : Nat → Nat
  | 0 => k
  | t+1 => q^2 * altG q k t + (q - 1)

theorem altG_pos {q k : Nat} (hk : 0 < k) (hq : 1 ≤ q) : ∀ t, 0 < altG q k t
  | 0 => hk
  | t+1 => by
    show 0 < q^2 * altG q k t + (q - 1)
    have := Nat.mul_pos (Nat.pow_pos (n := 2) (show 0 < q by omega)) (altG_pos hk hq t)
    omega

/-- The identity of Tvrzení 3: `3^(j+p+2pt) a + 1 = (q+1)(1 + q G_t)` with `q = 3^p`. -/
theorem alt_eq {a k j p : Nat} (h : 3^j*a = k*(3^p+1) + 1) :
    ∀ t, 3^(j+p+2*p*t)*a + 1 = (3^p+1) * (1 + 3^p * altG (3^p) k t)
  | 0 => by
    show 3^(j+p+2*p*0)*a + 1 = (3^p+1) * (1 + 3^p * k)
    have e0 : 3^(j+p+2*p*0)*a = 3^p*(3^j*a) := by
      rw [Nat.mul_zero, Nat.add_zero, Nat.add_comm, Nat.pow_add, Nat.mul_assoc]
    rw [e0, h]
    generalize 3^p = Q
    simp only [Nat.mul_add, Nat.mul_one, Nat.mul_comm, Nat.mul_left_comm]
    omega
  | t+1 => by
    have ih := alt_eq h t
    show 3^(j+p+2*p*(t+1))*a + 1 = (3^p+1) * (1 + 3^p * ((3^p)^2 * altG (3^p) k t + (3^p - 1)))
    have e1 : 3^(j+p+2*p*(t+1))*a = (3^p)^2 * (3^(j+p+2*p*t)*a) := by
      rw [Nat.mul_succ, ← Nat.add_assoc, Nat.pow_add, ← Nat.pow_mul, Nat.mul_comm p 2,
        Nat.mul_comm (3^(j+p+2*p*t)) (3^(2*p)), Nat.mul_assoc]
    rw [e1]
    generalize 3^(j+p+2*p*t)*a = X at ih ⊢
    generalize altG (3^p) k t = G at ih ⊢
    obtain ⟨R, hR⟩ : ∃ R, 3^p = R + 1 := ⟨3^p - 1, by have := pp p; omega⟩
    rw [hR] at ih ⊢
    rw [Nat.add_sub_cancel]
    have hX : (R+1)^2 * (X + 1) = (R+1)^2 * ((R + 1 + 1) * (1 + (R + 1) * G)) := by rw [ih]
    simp only [Nat.pow_two, Nat.mul_add, Nat.mul_one, Nat.mul_comm, Nat.mul_left_comm] at hX ⊢
    omega

/-- The cost of the cofactors: `C(1 + q G_t) ≤ 1 + 3p + C k + t(6p + C(q−1))`, `q = 3^p`, `p ≥ 1`. -/
theorem altG_bound {k p : Nat} (hk : 0 < k) (hp : 0 < p) :
    ∀ t, C (altG (3^p) k t) ≤ C k + t*(6*p + C (3^p - 1))
  | 0 => by simp [altG]
  | t+1 => by
    have ih := altG_bound hk hp t
    show C ((3^p)^2 * altG (3^p) k t + (3^p - 1)) ≤ C k + (t+1)*(6*p + C (3^p - 1))
    have hq : 3 ≤ 3^p := by
      have := Nat.pow_le_pow_right (show 0 < 3 by decide) hp
      simpa using this
    have hG := altG_pos hk (show 1 ≤ 3^p by omega) t
    have e : (3^p)^2 = 3^(2*p) := by rw [← Nat.pow_mul, Nat.mul_comm]
    have h1 := ca (Nat.mul_pos (Nat.pow_pos (n := 2) (show 0 < 3^p by omega)) hG) (show 0 < 3^p - 1 by omega)
    have h2 := scale hG (2*p)
    have h3 : (t+1)*(6*p + C (3^p - 1)) = t*(6*p + C (3^p - 1)) + (6*p + C (3^p - 1)) := Nat.succ_mul _ _
    rw [e] at h1 ⊢
    omega

/-- The Horner certificate of the alternating class: `C(3^(j+p+2pt) a + 1) ≤ B_t`. -/
theorem alt_cert {a k j p : Nat} (hk : 0 < k) (hp : 0 < p) (h : 3^j*a = k*(3^p+1) + 1) (t : Nat) :
    C (3^(j+p+2*p*t)*a + 1) ≤ C (3^p+1) + 1 + 3*p + C k + t*(6*p + C (3^p - 1)) := by
  rw [alt_eq h t]
  have hq : 1 ≤ 3^p := pp p
  have hG := altG_pos hk hq t
  have h1 := cm (show 0 < 3^p+1 from Nat.succ_pos _) (show 0 < 1 + 3^p * altG (3^p) k t by omega)
  have h2 := ca (show 0 < 1 by decide) (Nat.mul_pos (pp p) hG)
  have h3 := scale hG p
  have h4 := altG_bound hk hp t
  rw [one] at h2
  omega

/-- **T0054 Tvrzení 3.** If the Horner bound proves a violation, `B_t ≤ 3(j+p+2pt) + C a + 2`, then
`t·C(3^p − 1) ≤ Δ_j(a) + 2`, stated without subtraction. -/
theorem alt_plus {a k j p t : Nat} (hk : 0 < k) (h : 3^j*a = k*(3^p+1) + 1)
    (hB : C (3^p+1) + 1 + 3*p + C k + t*(6*p + C (3^p - 1)) ≤ 3*(j+p+2*p*t) + C a + 2) :
    t * C (3^p - 1) + C (3^j*a) ≤ C a + 3*j + 2 := by
  have h1 : C (3^j*a) ≤ C k + C (3^p+1) + 1 := by
    rw [h]
    have := ca (Nat.mul_pos hk (show 0 < 3^p+1 from Nat.succ_pos _)) (show 0 < 1 by decide)
    have := cm hk (show 0 < 3^p+1 from Nat.succ_pos _)
    rw [one] at *
    omega
  have h2 : t*(6*p + C (3^p - 1)) = 6*(p*t) + t*C (3^p - 1) := by
    rw [Nat.mul_add, Nat.mul_left_comm, Nat.mul_comm t p]
  have h3 : 3*(j+p+2*p*t) = 3*j + 3*p + 6*(p*t) := by
    rw [Nat.mul_assoc 2 p t, Nat.mul_add, Nat.mul_add, ← Nat.mul_assoc]
  omega

/-- **T0054 Tvrzení 3**, second inequality: `t·C(3^p − 1) ≤ Δ(a) + 2`. -/
theorem alt_plus_delta {a k j p t : Nat} (ha : 0 < a) (hk : 0 < k) (h : 3^j*a = k*(3^p+1) + 1)
    (hB : C (3^p+1) + 1 + 3*p + C k + t*(6*p + C (3^p - 1)) ≤ 3*(j+p+2*p*t) + C a + 2) :
    t * C (3^p - 1) ≤ Delta a + 2 := by
  have h := alt_plus hk h hB
  have e1 := price ha j
  have e2 := star_le a j
  have e3 := starC a
  unfold Delta
  omega

end IntegerComplexity.Atlas

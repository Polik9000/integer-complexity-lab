import IntegerComplexity.Atlas2.MuBound

/-! The plus-cost lemma (loop task T0056, `research/atlas2/T0056-H0013-r2/README.md`, Lemma P and Důsledek P).

* `Path.plus_cost` (Lemma P): a score certificate for `(a, b)` either has offset `0` and costs `≥ star a`, or its offset is
  `3^r*U` with `U ∣ a` and it costs `≥ star a + 1`, or its offset is `2*3^r*U` (`U ∣ a`) or `3^r₂*U₂*(3^r₁*U₁+1)`
  (`U₁*U₂ ∣ a`) and it costs `≥ star a + 2`, or it costs `≥ star a + 3`.
* `Path.plus_three`: if `3b = a+1`, `3 ∤ b`, `b > 2` and `b − 1` is not `3^r*U` with `U ≤ 2`, every certificate for
  `(a, b)` costs `≥ star a + 3`.
* `plus_three_r2` (Důsledek P for `r = 2`): for `a = 3^ℓ + 3^ℓ₁ + 11` with `3 ≤ ℓ₁ < ℓ` and `3b = a+1`, every certificate
  costs `≥ star a + 3`, i.e. `F(a, b) ≥ C_*(a) + 3`.  `plus_three_r1`: the same for `a = 3^ℓ + 11`, `ℓ ≥ 3`. -/
namespace IntegerComplexity.Atlas

/-- Offsets reachable with total plus cost one. -/
def PlusOne (a b : Nat) : Prop := ∃ r U, U ∣ a ∧ b = 3^r*U

/-- Offsets reachable with total plus cost two. -/
def PlusTwo (a b : Nat) : Prop :=
  (∃ r U, U ∣ a ∧ b = 2*3^r*U) ∨ (∃ r₁ U₁ r₂ U₂, U₁*U₂ ∣ a ∧ b = 3^r₂*U₂*(3^r₁*U₁+1))

theorem C_le_one {x : Nat} (hx : 0 < x) (h : C x ≤ 1) : x = 1 := by
  have h1 := cube hx
  have h2 : 3^C x ≤ 3^1 := Nat.pow_le_pow_right (by decide) h
  by_cases hx2 : 2 ≤ x
  · have h3 : 2^3 ≤ x^3 := Nat.pow_le_pow_left hx2 3
    have : (2:Nat)^3 = 8 := by decide
    have : (3:Nat)^1 = 3 := by decide
    omega
  · omega

theorem C_le_two {x : Nat} (hx : 0 < x) (h : C x ≤ 2) : x ≤ 2 := by
  have h1 := cube hx
  have h2 : 3^C x ≤ 3^2 := Nat.pow_le_pow_right (by decide) h
  by_cases hx3 : 3 ≤ x
  · have h3 : 3^3 ≤ x^3 := Nat.pow_le_pow_left hx3 3
    have : (3:Nat)^3 = 27 := by decide
    have : (3:Nat)^2 = 9 := by decide
    omega
  · omega

theorem Path.plus_cost {a b z : Nat} (h : Path a b z) (ha : 0 < a) :
    (b = 0 ∧ star a ≤ z) ∨ (PlusOne a b ∧ star a + 1 ≤ z) ∨ (PlusTwo a b ∧ star a + 2 ≤ z) ∨
      star a + 3 ≤ z := by
  induction h with
  | stop a => exact Or.inl ⟨rfl, Nat.le_refl _⟩
  | @plus a x y z hx p ih =>
    have hcx := cp hx
    rcases ih ha with ⟨rfl, h0⟩ | ⟨⟨r, U, hU, rfl⟩, h1⟩ | ⟨_, h2⟩ | h3
    · by_cases c1 : C x ≤ 1
      · have hx1 := C_le_one hx c1
        subst hx1
        exact Or.inr (Or.inl ⟨⟨0, 1, Nat.one_dvd _, by simp⟩, by omega⟩)
      · by_cases c2 : C x ≤ 2
        · have hx2 : x = 2 := by
            have := C_le_two hx c2
            have : x ≠ 1 := by rintro rfl; rw [one] at c1; omega
            omega
          subst hx2
          exact Or.inr (Or.inr (Or.inl ⟨Or.inl ⟨0, 1, Nat.one_dvd _, by simp⟩, by omega⟩))
        · exact Or.inr (Or.inr (Or.inr (by omega)))
    · by_cases c1 : C x ≤ 1
      · have hx1 := C_le_one hx c1
        subst hx1
        refine Or.inr (Or.inr (Or.inl ⟨Or.inr ⟨r, U, 0, 1, by rwa [Nat.mul_one], ?_⟩, by omega⟩))
        simp only [Nat.pow_zero, Nat.one_mul]
        omega
      · exact Or.inr (Or.inr (Or.inr (by omega)))
    · exact Or.inr (Or.inr (Or.inr (by omega)))
    · exact Or.inr (Or.inr (Or.inr (by omega)))
  | @times u c r y z hu _ _ hy p ih =>
    have hc : 0 < c := Nat.pos_of_mul_pos_left ha
    have hu0 : 0 < u := hu
    have hs := star_mul hu0 hc
    have hl := star_le u r
    rcases ih hc with ⟨rfl, _⟩ | ⟨⟨r', U, hU, rfl⟩, h1⟩ | ⟨h2, h2z⟩ | h3
    · omega
    · refine Or.inr (Or.inl ⟨⟨r + r', u*U, Nat.mul_dvd_mul_left u hU, ?_⟩, by omega⟩)
      rw [Nat.pow_add]; ac_rfl
    · refine Or.inr (Or.inr (Or.inl ⟨?_, by omega⟩))
      rcases h2 with ⟨r', U, hU, rfl⟩ | ⟨r₁, U₁, r₂, U₂, hU, rfl⟩
      · refine Or.inl ⟨r + r', u*U, Nat.mul_dvd_mul_left u hU, ?_⟩
        rw [Nat.pow_add]; ac_rfl
      · refine Or.inr ⟨r₁, U₁, r + r₂, u*U₂, ?_, ?_⟩
        · have := Nat.mul_dvd_mul_left u hU
          rwa [show u*(U₁*U₂) = U₁*(u*U₂) by ac_rfl] at this
        · rw [Nat.pow_add]; ac_rfl
    · exact Or.inr (Or.inr (Or.inr (by omega)))

/-- A common divisor of `a` and `b` with `3b = a+1` is `1`. -/
theorem dvd_coprime {a b U : Nat} (hab : 3*b = a+1) (ha : U ∣ a) (hb : U ∣ b) : U = 1 := by
  have h3 : U ∣ 3*b := Nat.dvd_mul_left_of_dvd hb 3
  have := Nat.dvd_sub h3 ha
  rw [show 3*b - a = 1 by omega] at this
  exact Nat.dvd_one.mp this

/-- `b = 3^r*U` with `3 ∤ b` forces `r = 0`. -/
theorem r_zero {b r U : Nat} (h3 : ¬ 3 ∣ b) (hb : b = 3^r*U) : r = 0 := by
  cases r with
  | zero => rfl
  | succ r =>
    exfalso; apply h3
    exact ⟨3^r*U, by rw [hb, Nat.pow_succ]; ac_rfl⟩

theorem Path.plus_three {a b z : Nat} (h : Path a b z) (ha : 0 < a) (hab : 3*b = a+1) (h3 : ¬ 3 ∣ b)
    (hb : 2 < b) (hd : ∀ r U, U ≤ 2 → b ≠ 3^r*U + 1) : star a + 3 ≤ z := by
  rcases h.plus_cost ha with ⟨rfl, _⟩ | ⟨⟨r, U, hU, hbU⟩, _⟩ | ⟨h2, _⟩ | h3'
  · omega
  · have hr := r_zero h3 hbU
    subst hr
    rw [Nat.pow_zero, Nat.one_mul] at hbU
    have := dvd_coprime hab hU (by rw [hbU]; exact Nat.dvd_refl _)
    omega
  · rcases h2 with ⟨r, U, hU, hbU⟩ | ⟨r₁, U₁, r₂, U₂, hU, hbU⟩
    · have hr := r_zero h3 (show b = 3^r*(2*U) by rw [hbU]; ac_rfl)
      subst hr
      rw [Nat.pow_zero, Nat.mul_one] at hbU
      have := dvd_coprime hab hU ⟨2, by rw [hbU]; ac_rfl⟩
      omega
    · have hr := r_zero h3 (show b = 3^r₂*(U₂*(3^r₁*U₁+1)) by rw [hbU]; ac_rfl)
      subst hr
      rw [Nat.pow_zero, Nat.one_mul] at hbU
      have hU2a : U₂ ∣ a := Nat.dvd_trans (Nat.dvd_mul_left U₂ U₁) hU
      have hU2 := dvd_coprime hab hU2a ⟨3^r₁*U₁+1, hbU⟩
      subst hU2
      rw [Nat.one_mul] at hbU
      have hU1a : U₁ ∣ a := Nat.dvd_trans (Nat.dvd_mul_right U₁ 1) hU
      -- a = 3^(r₁+1)*U₁ + 2, so U₁ ∣ 2
      have hA : a = 3^r₁*U₁*3 + 2 := by omega
      have hU12 : U₁ ∣ 2 := by
        have h1 : U₁ ∣ 3^r₁*U₁*3 := ⟨3^r₁*3, by ac_rfl⟩
        have := Nat.dvd_sub hU1a h1
        rwa [show a - 3^r₁*U₁*3 = 2 by omega] at this
      have := Nat.le_of_dvd (by decide) hU12
      exact absurd hbU (hd r₁ U₁ this)
  · exact h3'

/-- Důsledek P for `r = 2`: `F(a, b) ≥ C_*(a) + 3` for `a = 3^ℓ + 3^ℓ₁ + 11`, `3 ≤ ℓ₁ < ℓ`, `3b = a+1`. -/
theorem plus_three_r2 {l l1 b z : Nat} (h1 : 3 ≤ l1) (h2 : l1 < l) (hab : 3*b = 3^l + 3^l1 + 11 + 1)
    (p : Path (3^l + 3^l1 + 11) b z) : star (3^l + 3^l1 + 11) + 3 ≤ z := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le h1
  obtain ⟨g, rfl⟩ := Nat.exists_eq_add_of_lt h2
  -- 3^l = 27*A, 3^l1 = 27*B
  have hA : 3^(3+n+g+1) = 27*3^(n+g+1) := by
    rw [show 3+n+g+1 = 3+(n+g+1) by omega, Nat.pow_add]
  have hB : 3^(3+n) = 27*3^n := by rw [Nat.pow_add]
  have hA1 := pp (n+g+1)
  have hB1 := pp n
  rw [hA, hB] at hab ⊢
  rw [hA, hB] at p
  have hb : b = 9*3^(n+g+1) + 9*3^n + 4 := by omega
  refine p.plus_three (by omega) (by omega) (by omega) (by omega) ?_
  intro r U hU heq
  -- 3^r*U = 9*(A + B) + 3 with U ≤ 2
  have hv : 3^r*U = 9*3^(n+g+1) + 9*3^n + 3 := by omega
  match r with
  | 0 => simp at hv; omega
  | 1 => simp at hv; omega
  | r+2 =>
    rw [show 3^(r+2)*U = 9*(3^r*U) by rw [Nat.pow_add, show (3:Nat)^2 = 9 by decide]; ac_rfl] at hv
    omega

/-- Důsledek P for `r = 1`: `a = 3^ℓ + 11`, `ℓ ≥ 3`. -/
theorem plus_three_r1 {l b z : Nat} (h1 : 3 ≤ l) (hab : 3*b = 3^l + 11 + 1)
    (p : Path (3^l + 11) b z) : star (3^l + 11) + 3 ≤ z := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le h1
  have hA : 3^(3+n) = 27*3^n := by rw [Nat.pow_add]
  have hA1 := pp n
  rw [hA] at hab p ⊢
  have hb : b = 9*3^n + 4 := by omega
  refine p.plus_three (by omega) (by omega) (by omega) (by omega) ?_
  intro r U hU heq
  have hv : 3^r*U = 9*3^n + 3 := by omega
  match r with
  | 0 => simp at hv; omega
  | 1 => simp at hv; omega
  | r+2 =>
    rw [show 3^(r+2)*U = 9*(3^r*U) by rw [Nat.pow_add, show (3:Nat)^2 = 9 by decide]; ac_rfl] at hv
    omega

end IntegerComplexity.Atlas

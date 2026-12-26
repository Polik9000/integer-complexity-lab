import IntegerComplexity.Atlas2.Quadratic

/-!
# T0046-self: heads that are products of two seeds — a cubic family

For `n, q₁, q₂` with `q₂ ≥ 2q₁+1` and `2q₁n ≥ q₂+1`, take the seeds `a₁ = 3^ℓ₁ + c₁`, `a₂ = 3^ℓ₂ + c₂` with
`c₁ = qTail n q₁` (`= 2(1+3^n+…)`, weight `2q₁`) and `c₂ = rep (q₁n) q₂` (weight `q₂`), so that `c₁c₂ = qTail n (q₁q₂)` and
`U·c₁c₂ + 1 = 3^h`, `h = q₁q₂n`, `U = (3^n−1)/2`. The head `a = a₁a₂` costs only `C(a₁)+C(a₂)` (defect `≈ 2q₁+q₂`), while
the wrap `3^h b = U a + 1` sees the tail `c₁c₂` of weight `2q₁q₂`. Result (`cubic_family`): arbitrarily large `N` with
`K N ≥ q₁q₂n` and `3^(star N) ≤ 3^(2q₁+q₂+n+1) N^3`.

* `rep`, `rep_s_mul`, `rep_add`, `rep_mul`: repunits in base `3^L`.
* `prod_head`: the only cheap factorization of `(3^k + c₂)·a₁` (k large) is `a₁ · a₂`; and `star` of it is `≥ 3k + star a₁`.
* `two_aux`: gap bound for a head with two cheap factors (paths may peel `a₁` and then `a₂`, or the reverse).
* `peel_m`, `zstruct`, `zsum`: the arithmetic of peelings below the wrap.
-/

namespace IntegerComplexity.Atlas

/-! ### Repunits in base `3^L` -/

/-- `rep L q = 1 + 3^L + … + 3^((q-1)L)`. -/
def rep (L : Nat) : Nat → Nat
  | 0 => 0
  | q+1 => 3^L * rep L q + 1

theorem rep_s_mul {L t : Nat} (ht : t < 3^L) (q : Nat) : s (rep L q * t) = q * s t := by
  induction q with
  | zero => simp [rep]
  | succ q ih =>
    rw [rep, Nat.add_mul, Nat.one_mul, Nat.mul_assoc, blocks _ ht, ih, Nat.succ_mul]

theorem rep_s {L : Nat} (hL : 1 ≤ L) (q : Nat) : s (rep L q) = q := by
  have := rep_s_mul (L := L) (t := 1) (Nat.one_lt_pow (by omega) (by decide)) q
  rwa [Nat.mul_one, s1, Nat.mul_one] at this

theorem rep_add (L p q : Nat) : rep L (p+q) = 3^(q*L) * rep L p + rep L q := by
  induction q with
  | zero => simp [rep]
  | succ q ih =>
    rw [← Nat.add_assoc, rep, ih, rep, Nat.succ_mul, Nat.pow_add]
    grind

theorem rep_mul (n q1 q2 : Nat) : rep n q1 * rep (q1*n) q2 = rep n (q1*q2) := by
  induction q2 with
  | zero => simp [rep]
  | succ q2 ih =>
    rw [rep, Nat.mul_add, Nat.mul_one, show q1*(q2+1) = q1*q2 + q1 by rw [Nat.mul_succ], rep_add, ← ih]
    grind

theorem rep_lt {L : Nat} (hL : 1 ≤ L) (q : Nat) : rep L q < 3^(q*L) := by
  induction q with
  | zero => simp [rep]
  | succ q ih =>
    rw [rep, Nat.succ_mul, Nat.pow_add]
    have h2 : 2 ≤ 3^L := by have := Nat.one_lt_pow (n := L) (by omega) (show 1 < 3 by decide); omega
    have : 3^L * rep L q + 1 ≤ 3^L * (3^(q*L) - 1) + 1 := by
      have := Nat.mul_le_mul_left (3^L) (show rep L q ≤ 3^(q*L) - 1 by omega); omega
    have hp := pp (q*L)
    have : 3^L * (3^(q*L) - 1) + 1 < 3^(q*L) * 3^L := by
      rw [Nat.mul_sub, Nat.mul_one, Nat.mul_comm]
      have := Nat.mul_le_mul_left (3^(q*L)) h2
      omega
    omega

theorem rep_mod {L : Nat} (hL : 1 ≤ L) {q : Nat} (hq : 1 ≤ q) : rep L q % 3 = 1 := by
  obtain ⟨p, rfl⟩ := Nat.exists_eq_add_of_le hq
  rw [Nat.add_comm, rep]
  have : 3 ∣ 3^L := by simpa using Nat.pow_dvd_pow 3 hL
  obtain ⟨t, ht⟩ := this
  rw [ht, Nat.mul_assoc, Nat.mul_add_mod]

theorem qTail_rep (n q : Nat) : qTail n q = 2 * rep n q := by
  induction q with
  | zero => rfl
  | succ q ih => rw [qTail, rep, ih]; grind

/-! ### The product head -/

/-- For `k` large, the only factorization of `(3^k + c₂)·a₁` that is not penalized by `G` against
`star a₁ + (3k + s c₂)` is `a₁ · (3^k + c₂)`; and `star ((3^k+c₂)a₁) ≥ 3k + star a₁`. -/
theorem prod_head {a1 c2 G H1 : Nat} (ha1 : 1 < a1) (h3a : ¬3 ∣ a1) (hc2 : 0 < c2) (h3c : ¬3 ∣ c2)
    (hg : Gap a1 H1) (hH : G + s c2 ≤ H1) :
    Ev (fun k => (∀ u c, 1 < u → 1 < c → (3^k + c2)*a1 = u*c → u ≠ a1 → c ≠ a1 →
        star a1 + (3*k + s c2) + G ≤ star u + star c) ∧ 3*k + star a1 ≤ star ((3^k + c2)*a1)) := by
  have ha : 0 < a1 := by omega
  have hb : 0 < c2*a1 := Nat.mul_pos hc2 ha
  have hu : ¬3 ∣ c2*a1 := fun h => (three_mul h).elim h3c h3a
  obtain ⟨t,ht⟩ := stable_bound ha (c2*a1)
  have hh : ∀ i, i ≤ a1 → Ev (fun k => ∀ v, v ≤ c2*a1 → 0 < i → 3*k+star i ≤ star (3^k*i+v)) := by
    intro i _
    apply Ev.finite (P := fun v k => 0 < i → 3*k+star i ≤ star (3^k*i+v))
    intro v _
    by_cases hi : 0 < i
    · obtain ⟨r,hr⟩ := stable_bound hi v
      exact ⟨r,fun k hk _ => (hr k hk).1⟩
    exact ⟨0,fun _ _ hp => False.elim (hi hp)⟩
  obtain ⟨m,hm⟩ := Ev.bound (P := fun i k => ∀ v, v ≤ c2*a1 → 0 < i → 3*k+star i ≤ star (3^k*i+v)) a1 hh
  let D := star a1 + s c2 + G
  refine ⟨t+m+2*((3^D)^13+c2*a1)+a1+c2*a1, fun k hk => ?_⟩
  have heq : (3^k + c2)*a1 = 3^k*a1 + c2*a1 := Nat.add_mul _ _ _
  refine ⟨?_, ?_⟩
  · have hsmall : ∀ d f, 1 < d → d ≤ f → 3^k*a1 + c2*a1 = d*f → d ≠ a1 →
        star a1 + (3*k + s c2) + G ≤ star d + star f := by
      intro d f hd hdf he hda
      apply Nat.le_of_not_gt
      intro hc
      obtain ⟨hdb,hdA⟩ := sep_mul (D := D) ha (k := k) (b := c2*a1) (by omega)
        (by omega) hdf he.symm (by unfold D; omega)
      have h3 : ¬3 ∣ d := fun h => hu (Nat.dvd_trans h hdb)
      obtain ⟨i,hi⟩ := cancel3 h3 hdA
      have hip : 1 < i := by
        by_cases q0 : i = 0
        · rw [q0, Nat.mul_zero] at hi; omega
        by_cases q1 : i = 1
        · rw [q1, Nat.mul_one] at hi; exact absurd hi.symm hda
        omega
      have hia : i ≤ a1 := hi ▸ Nat.le_mul_of_pos_left i (by omega : 0 < d)
      have hvb : c2*i ≤ c2*a1 := Nat.mul_le_mul_left _ hia
      have hf : 3^k*i + c2*i = f := by
        apply Nat.mul_left_cancel (show 0 < d by omega)
        rw [← he, hi]; grind
      have h1 := hm i hia k (by omega) (c2*i) hvb (by omega)
      rw [hf] at h1
      have := hg d i hd hip hi
      omega
    intro u c hu1 hc1 he hua hca
    rw [heq] at he
    by_cases q : u ≤ c
    · exact hsmall u c hu1 q he hua
    · rw [Nat.add_comm (star u)]
      exact hsmall c u hc1 (by omega) (by rw [he, Nat.mul_comm]) hca
  · rw [heq]; exact (ht k (by omega)).1

/-! ### The gap bound for a head with two cheap factors -/

theorem two_aux {a1 a2 x G H1 H2 : Nat} (ha1 : 1 < a1) (ha2 : 1 < a2) (hg1 : Gap a1 H1) (hg2 : Gap a2 H2)
    (hG1 : G ≤ H1 + 1) (hG2 : G ≤ H2 + 1)
    (hrel : ∀ u c, 1 < u → 1 < c → a1*a2 = u*c → u ≠ a1 → c ≠ a1 →
      star a1 + star a2 + G ≤ star u + star c)
    (hal : star a1 + star a2 + G ≤ star (a1*a2) + s x)
    (hbe : ∀ T y v, 0 < y → x = T + 3^v*((a1*a2)*y) → star a1 + star a2 + G ≤ star (a1*a2) + s T + s y)
    (hd1 : ∀ T y v, 0 < y → x = T + 3^v*(a1*y) → G ≤ s T + s y ∧
      ∀ T1 y' w, 0 < y' → y = T1 + 3^w*(a2*y') → G ≤ s T + (s T1 + s y'))
    (hd2 : ∀ T y v, 0 < y → x = T + 3^v*(a2*y) → G ≤ s T + s y ∧
      ∀ T1 y' w, 0 < y' → y = T1 + 3^w*(a1*y') → G ≤ s T + (s T1 + s y')) :
    ∀ {a' y z : Nat}, Path a' y z → a' = a1*a2 → ∀ T w, x = T + 3^w*y →
      star a1 + star a2 + G ≤ s T + z := by
  intro a' y z h
  induction h with
  | stop a' =>
    intro ha' T w hx
    subst ha'
    have hxT : x = T := by rw [Nat.mul_zero, Nat.add_zero] at hx; exact hx
    rw [hxT] at hal
    omega
  | @plus a' x' y z hx' p ih =>
    intro ha' T w hx
    have h1 := ih ha' (T + 3^w*x') w (by rw [hx, Nat.mul_add, Nat.add_assoc])
    have h2 : s (T + 3^w*x') ≤ s T + s x' := by
      have := sa T (3^w*x')
      rwa [sp] at this
    have h3 := sC hx'
    omega
  | @times u c r y z hu h3 hd hy p ih =>
    intro ha' T w hx
    by_cases hu1 : u = 1
    · subst hu1
      rw [Nat.one_mul] at ha'
      have h1 := ih ha' T (w+r) (by rw [hx, Nat.pow_add, Nat.mul_one, Nat.mul_assoc])
      omega
    have hu2 : 1 < u := by omega
    have hc0 : 0 < c := by
      rcases Nat.eq_zero_or_pos c with h0 | h0
      · subst h0; rw [Nat.mul_zero] at ha'; have := Nat.mul_pos (show 0 < a1 by omega) (show 0 < a2 by omega); omega
      · exact h0
    have h2 := star_le u r
    by_cases hc1 : c = 1
    · subst hc1
      rw [Nat.mul_one] at ha'
      have hT := hbe T y (w+r) hy (by rw [hx, Nat.pow_add, ha']; ac_rfl)
      have h4 := p.unit rfl
      subst ha'
      omega
    have hc2 : 1 < c := by omega
    by_cases hua : u = a1
    · have hca : c = a2 := Nat.eq_of_mul_eq_mul_left (show 0 < a1 by omega) (by rw [hua] at ha'; exact ha')
      rw [hca] at p
      obtain ⟨h5, h6⟩ := hd1 T y (w+r) hy (by rw [hx, hua, Nat.pow_add]; ac_rfl)
      have hz := gen_aux (a := a2) (x := y) (G := G - s T) (H := H2) (by omega) hg2 (by omega)
        (fun T1 y' v hy' he => by have := h6 T1 y' v hy' he; omega) p rfl 0 0 (by simp)
      rw [sz] at hz
      rw [hua] at h2 ⊢
      omega
    by_cases hca : c = a1
    · have hua2 : u = a2 := Nat.eq_of_mul_eq_mul_right (show 0 < a1 by omega)
        (by rw [hca] at ha'; rw [ha', Nat.mul_comm])
      rw [hca] at p
      obtain ⟨h5, h6⟩ := hd2 T y (w+r) hy (by rw [hx, hua2, Nat.pow_add]; ac_rfl)
      have hz := gen_aux (a := a1) (x := y) (G := G - s T) (H := H1) (by omega) hg1 (by omega)
        (fun T1 y' v hy' he => by have := h6 T1 y' v hy' he; omega) p rfl 0 0 (by simp)
      rw [sz] at hz
      rw [hua2] at h2 ⊢
      omega
    have := hrel u c hu2 hc2 ha'.symm hua hca
    have h4 := p.lower hc0
    omega

theorem F_two_lower {a1 a2 x G H1 H2 : Nat} (ha1 : 1 < a1) (ha2 : 1 < a2) (hg1 : Gap a1 H1) (hg2 : Gap a2 H2)
    (hG1 : G ≤ H1 + 1) (hG2 : G ≤ H2 + 1)
    (hrel : ∀ u c, 1 < u → 1 < c → a1*a2 = u*c → u ≠ a1 → c ≠ a1 →
      star a1 + star a2 + G ≤ star u + star c)
    (hal : star a1 + star a2 + G ≤ star (a1*a2) + s x)
    (hbe : ∀ T y v, 0 < y → x = T + 3^v*((a1*a2)*y) → star a1 + star a2 + G ≤ star (a1*a2) + s T + s y)
    (hd1 : ∀ T y v, 0 < y → x = T + 3^v*(a1*y) → G ≤ s T + s y ∧
      ∀ T1 y' w, 0 < y' → y = T1 + 3^w*(a2*y') → G ≤ s T + (s T1 + s y'))
    (hd2 : ∀ T y v, 0 < y → x = T + 3^v*(a2*y) → G ≤ s T + s y ∧
      ∀ T1 y' w, 0 < y' → y = T1 + 3^w*(a1*y') → G ≤ s T + (s T1 + s y')) :
    star a1 + star a2 + G ≤ F (a1*a2) x := by
  have := two_aux ha1 ha2 hg1 hg2 hG1 hG2 hrel hal hbe hd1 hd2 (best (a1*a2) x) rfl 0 0 (by simp)
  simpa using this

/-! ### Arithmetic of peelings below the wrap -/

/-- Peeling a whole multiple of `A` off `x` with `3^i x = U A + 1` leaves `3^i T = A m + 1`, `1 ≤ m < U`. -/
theorem peel_m {A U i x T y v : Nat} (hA : 2 ≤ A) (hi1 : 1 ≤ i) (hx : 3^i*x = U*A + 1) (hy : 0 < y)
    (he : x = T + 3^v*(A*y)) : ∃ m, 1 ≤ m ∧ m < U ∧ s U ≤ s m + s y ∧ 3^i*T = A*m + 1 := by
  have e1 : 3^i*T + A*(3^(i+v)*y) = U*A + 1 := by
    rw [← hx, he, Nat.mul_add, Nat.pow_add]; ac_rfl
  generalize hP : 3^(i+v)*y = P at e1
  have hPU : P ≤ U := by
    rcases Nat.lt_or_ge U P with hlt | hge
    · exfalso
      have : A*(U+1) ≤ A*P := Nat.mul_le_mul_left _ hlt
      rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm A U] at this
      omega
    · exact hge
  have hP1 : 1 ≤ P := by rw [← hP]; exact Nat.mul_pos (pp _) hy
  obtain ⟨m, hm⟩ : ∃ m, U = m + P := ⟨U - P, by omega⟩
  have e2 : 3^i*T = A*m + 1 := by
    rw [hm, Nat.add_mul, Nat.mul_comm P A] at e1
    rw [Nat.mul_comm A m]; omega
  have hm1 : 1 ≤ m := by
    rcases Nat.eq_zero_or_pos m with h0 | h0
    · exfalso
      rw [h0, Nat.mul_zero, Nat.zero_add] at e2
      have h3 : 3 ∣ 3^i*T := Nat.dvd_mul_right_of_dvd (by simpa using Nat.pow_dvd_pow 3 hi1) T
      rw [e2] at h3
      exact absurd h3 (by decide)
    · exact h0
  have hsUm : s U ≤ s m + s y := by
    have := sa m P
    rw [← hP, sp] at this
    rw [hm, ← hP]; exact this
  exact ⟨m, hm1, by omega, hsUm, e2⟩

/-- The shape of `T` with `3^i T = (3^ℓ₁+c₁)(3^ℓ₂+c₂) m + 1`. -/
theorem zstruct {ℓ1 ℓ2 i c1 c2 m T : Nat} (hi1 : i ≤ ℓ1) (hi2 : i ≤ ℓ2)
    (he : 3^i*T = (3^ℓ1 + c1)*(3^ℓ2 + c2)*m + 1) :
    ∃ W, 3^i*W = c1*c2*m + 1 ∧ T = 3^(ℓ2-i)*(3^ℓ1*m + c1*m) + (3^(ℓ1-i)*(c2*m) + W) := by
  have e1 : 3^i * 3^(ℓ1-i) = 3^ℓ1 := by rw [← Nat.pow_add]; congr 1; omega
  have e2 : 3^i * 3^(ℓ2-i) = 3^ℓ2 := by rw [← Nat.pow_add]; congr 1; omega
  have key : 3^i*T = 3^i*(3^(ℓ2-i)*(3^ℓ1*m + c1*m) + 3^(ℓ1-i)*(c2*m)) + (c1*c2*m + 1) := by
    rw [he, ← e2, ← e1]
    generalize 3^i = Q
    generalize 3^(ℓ1-i) = P1
    generalize 3^(ℓ2-i) = P2
    grind
  obtain ⟨W, hW⟩ : 3^i ∣ c1*c2*m + 1 :=
    (Nat.dvd_add_right (Nat.dvd_mul_right _ _)).mp ⟨T, key.symm⟩
  refine ⟨W, hW.symm, ?_⟩
  apply Nat.eq_of_mul_eq_mul_left (pp i)
  rw [key, hW]
  generalize 3^i = Q
  grind

/-- Digit sum of the block form. -/
theorem zsum {ℓ1 ℓ2 i c1 c2 m W h n : Nat} (hm : m < 3^n) (hc1 : c1 < 3^h) (hc2 : c2 < 3^h) (hW : W < 3^h)
    (hl1 : i + h + n ≤ ℓ1) (hl2 : ℓ1 + h + n ≤ ℓ2) :
    s (3^(ℓ2-i)*(3^ℓ1*m + c1*m) + (3^(ℓ1-i)*(c2*m) + W)) = s m + s (c1*m) + (s (c2*m) + s W) := by
  have hhn : 3^h * 3^n = 3^(h+n) := (Nat.pow_add _ _ _).symm
  have hc1m : c1*m < 3^ℓ1 := by
    have : c1*m < 3^h*3^n := Nat.mul_lt_mul_of_lt_of_lt hc1 hm
    exact Nat.lt_of_lt_of_le this (by rw [hhn]; exact pm (by omega))
  have hc2m : c2*m < 3^(h+n) := by rw [← hhn]; exact Nat.mul_lt_mul_of_lt_of_lt hc2 hm
  have hWl : W < 3^(ℓ1-i) := Nat.lt_of_lt_of_le hW (pm (by omega))
  have hlow : 3^(ℓ1-i)*(c2*m) + W < 3^(ℓ2-i) := by
    have h1 : 3^(ℓ1-i)*(c2*m) + W < 3^(ℓ1-i)*(c2*m+1) := by rw [Nat.mul_succ]; omega
    have h2 : 3^(ℓ1-i)*(c2*m+1) ≤ 3^(ℓ1-i)*3^(h+n) := Nat.mul_le_mul_left _ hc2m
    have h3 : 3^(ℓ1-i)*3^(h+n) ≤ 3^(ℓ2-i) := by rw [← Nat.pow_add]; exact pm (by omega)
    omega
  rw [blocks _ hlow, blocks _ hc1m, blocks _ hWl]

/-- Block argument for peeling `a₂ = 3^(i+e) + c₂` first from `Z = 3^e·HZ + LZ` (the far block `3^ℓ₂` aligns, so the
offset after the peel either keeps the whole weight of `HZ` plus a nonzero remainder, or has a long run of `2`s). -/
theorem blockA5 {e i ℓ1 c1 c2 m W T T1 P R n HZ LZ : Nat}
    (hi : 1 ≤ i) (hi1 : i ≤ ℓ1)
    (hHZ : HZ = 3^ℓ1*m + c1*m) (hLZ : LZ = 3^(ℓ1-i)*(c2*m) + W)
    (hW : 3^i*W = c1*c2*m + 1)
    (hZ : T + (3^(i+e) + c2)*T1 = 3^e*HZ + LZ)
    (hLP : LZ < 3^P) (hR : HZ < 3^R) (hcR : c2*3^R ≤ 3^P) (hPe : P + n + 2 ≤ e)
    (hc2 : 1 < c2) (hsHZ : s m + 1 ≤ s HZ) :
    s m + 2 ≤ s T + s T1 ∨ n + 2 ≤ s T := by
  have ha2T : (3^(i+e) + c2)*T1 = 3^e*(3^i*T1) + c2*T1 := by
    rw [Nat.pow_add]
    generalize 3^i = Q
    generalize 3^e = E
    grind
  have hPe' : 3^P ≤ 3^e := pm (by omega)
  have hle : 3^i*T1 ≤ HZ := by
    apply Nat.le_of_not_gt
    intro hc
    have h1 : 3^e*(HZ+1) ≤ 3^e*(3^i*T1) := Nat.mul_le_mul_left _ hc
    rw [Nat.mul_succ] at h1
    omega
  obtain ⟨D, hD⟩ : ∃ D, HZ = D + 3^i*T1 := ⟨HZ - 3^i*T1, by omega⟩
  have hTD : T + c2*T1 = 3^e*D + LZ := by
    have : 3^e*HZ = 3^e*D + 3^e*(3^i*T1) := by rw [hD, Nat.mul_add]
    omega
  have hT1R : c2*T1 < 3^P := by
    have h1 : T1 ≤ 3^i*T1 := Nat.le_mul_of_pos_left T1 (pp i)
    have h2 : c2*T1 < c2*3^R := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
    omega
  have hLZ3 : 3^i*LZ = 3^ℓ1*(c2*m) + (c1*c2*m + 1) := by
    rw [hLZ, Nat.mul_add, ← Nat.mul_assoc, ← Nat.pow_add, show i + (ℓ1 - i) = ℓ1 by omega, hW]
  rcases Nat.eq_zero_or_pos D with hD0 | hD0
  · exfalso
    rw [hD0, Nat.zero_add] at hD
    rw [hD0, Nat.mul_zero, Nat.zero_add] at hTD
    have h1 : 3^i*T + c2*(3^i*T1) = 3^i*LZ := by rw [← hTD]; grind
    rw [← hD, hHZ, hLZ3] at h1
    have h2 : 3^i*T = 1 := by
      generalize 3^i = Q at h1 ⊢
      generalize 3^ℓ1 = E at h1
      grind
    have h3 : 3 ∣ 3^i*T := Nat.dvd_mul_right_of_dvd (by simpa using Nat.pow_dvd_pow 3 hi) T
    rw [h2] at h3
    exact absurd h3 (by decide)
  · rcases Nat.lt_or_ge LZ (c2*T1) with hc | hc
    · right
      have hED : 3^e*D = 3^e*(D-1) + 3^e := by
        rw [← Nat.mul_succ]; congr 1; omega
      have hT : T = 3^e*(D-1) + (3^e - (c2*T1 - LZ)) := by omega
      have hlow : 3^e - (c2*T1 - LZ) < 3^e := by omega
      have hs1 : s (3^e - (c2*T1 - LZ)) ≤ s T := by rw [hT, blocks _ hlow]; omega
      have hPP : 3^P * 3^(e-P) = 3^e := by rw [← Nat.pow_add]; congr 1; omega
      have h1 : 1 ≤ 3^(e-P) := pp _
      have hsplit : 3^e - (c2*T1 - LZ) = 3^P*(3^(e-P) - 1) + (3^P - (c2*T1 - LZ)) := by
        rw [Nat.mul_sub, Nat.mul_one, hPP]
        have : 3^P ≤ 3^e := hPe'
        omega
      have hb2 : 3^P - (c2*T1 - LZ) < 3^P := by omega
      have h2 : 2*(e-P) ≤ s (3^e - (c2*T1 - LZ)) := by
        rw [hsplit, blocks _ hb2, full]; omega
      omega
    · left
      have hRlt : LZ - c2*T1 < 3^e := by omega
      have hT : T = 3^e*D + (LZ - c2*T1) := by omega
      have hsT : s T = s D + s (LZ - c2*T1) := by rw [hT, blocks _ hRlt]
      have hR0 : LZ - c2*T1 ≠ 0 := by
        intro h0
        have hEq : c2*T1 = LZ := by omega
        have h1 : 3^i*(c2*T1) = 3^ℓ1*(c2*m) + c1*c2*m + 1 := by rw [hEq, hLZ3, Nat.add_assoc]
        have ha : c2 ∣ 3^i*(c2*T1) := Nat.dvd_mul_left_of_dvd (Nat.dvd_mul_right c2 T1) _
        rw [h1] at ha
        have hb : c2 ∣ 3^ℓ1*(c2*m) + c1*c2*m :=
          Nat.dvd_add (Nat.dvd_mul_left_of_dvd (Nat.dvd_mul_right _ _) _) ⟨c1*m, by grind⟩
        have hdvd : c2 ∣ 1 := (Nat.dvd_add_right hb).mp ha
        have := Nat.le_of_dvd (by decide) hdvd
        omega
      have hsR : 1 ≤ s (LZ - c2*T1) := by
        rcases Nat.eq_zero_or_pos (s (LZ - c2*T1)) with h | h
        · exact absurd (s_eq_zero _ h) hR0
        · exact h
      have hsub : s HZ ≤ s D + s T1 := by
        have := sa D (3^i*T1); rw [sp] at this; rw [hD]; exact this
      omega

/-! ### The remainders of the cubic head -/

theorem c0_eq (n q1 q2 : Nat) : qTail n q1 * rep (q1*n) q2 = qTail n (q1*q2) := by
  rw [qTail_rep, qTail_rep, Nat.mul_assoc, rep_mul]

/-- Shape, bounds and digit sum of `Z` with `3^i Z = a m + 1`, `1 ≤ m ≤ U`, for `a = (3^ℓ₁+c₁)(3^ℓ₂+c₂)`. -/
theorem zfull {n q1 q2 ℓ1 ℓ2 i m Z c1 c2 : Nat} (hn : 1 ≤ n) (hq1 : 1 ≤ q1) (hq2 : 1 ≤ q2)
    (hc1 : c1 = qTail n q1) (hc2 : c2 = rep (q1*n) q2)
    (hi1 : 1 ≤ i) (hih : i ≤ q1*q2*n) (hl1 : 2*(q1*q2*n) + n ≤ ℓ1) (hl2 : ℓ1 + q1*q2*n + n ≤ ℓ2)
    (hm1 : 1 ≤ m) (hmU : m ≤ qOnes n)
    (he : 3^i*Z = (3^ℓ1 + c1)*(3^ℓ2 + c2)*m + 1) :
    ∃ W, 3^i*W = c1*c2*m + 1 ∧
      Z = 3^(ℓ2-i)*(3^ℓ1*m + c1*m) + (3^(ℓ1-i)*(c2*m) + W) ∧
      s Z = s m + q1 * s (2*m) + (q2 * s m + s W) ∧ 1 ≤ s W ∧
      3^ℓ1*m + c1*m < 3^(ℓ1+n) ∧ 3^(ℓ1-i)*(c2*m) + W < 3^(ℓ1 + q1*q2*n + n) ∧
      s (3^ℓ1*m + c1*m) = s m + q1 * s (2*m) ∧ 1 ≤ s (2*m) ∧ 1 ≤ s m := by
  obtain ⟨W, hW, hZ⟩ := zstruct (by omega : i ≤ ℓ1) (by omega : i ≤ ℓ2) he
  have hh : q1*n ≤ q1*q2*n := by
    rw [Nat.mul_right_comm]; exact Nat.le_mul_of_pos_right _ hq2
  have hU := qOnes_lt n
  have hUs := qOnes_spec n
  have hm3 : m < 3^n := by omega
  have h2m : 2*m < 3^n := by omega
  have hmq : m < 3^(q1*n) := Nat.lt_of_lt_of_le hm3 (pm (Nat.le_mul_of_pos_left n hq1))
  have hc1h : c1 < 3^(q1*q2*n) := by
    rw [hc1]; exact Nat.lt_of_lt_of_le (qTail_lt hn q1) (pm hh)
  have hc2h : c2 < 3^(q1*q2*n) := by
    have := rep_lt (L := q1*n) (Nat.mul_pos hq1 hn) q2
    rw [hc2]; rwa [show q2*(q1*n) = q1*q2*n by ac_rfl] at this
  have hWh : W < 3^(q1*q2*n) := by
    have e1 : c1*c2*m + 1 ≤ 3^(q1*q2*n) := by
      rw [hc1, hc2, c0_eq, ← qTail_spec n (q1*q2), Nat.mul_comm (qOnes n)]
      have := Nat.mul_le_mul_left (qTail n (q1*q2)) hmU
      omega
    have e2 : 3*W ≤ 3^i*W := Nat.mul_le_mul_right _ (by simpa using pm hi1)
    have := pp (q1*q2*n)
    omega
  have hsum := zsum (ℓ1 := ℓ1) (ℓ2 := ℓ2) (i := i) (c1 := c1) (c2 := c2) (W := W) hm3 hc1h hc2h hWh
    (by omega) (by omega)
  have hs1 : s (c1*m) = q1 * s (2*m) := by
    rw [hc1, qTail_rep, show 2 * rep n q1 * m = rep n q1 * (2*m) by ac_rfl]
    exact rep_s_mul h2m q1
  have hs2 : s (c2*m) = q2 * s m := by rw [hc2]; exact rep_s_mul hmq q2
  have hW0 : 1 ≤ s W := by
    rcases Nat.eq_zero_or_pos (s W) with h0 | h0
    · have := s_eq_zero W h0
      rw [this, Nat.mul_zero] at hW; omega
    · exact h0
  have hpos : ∀ t, 0 < t → 1 ≤ s t := by
    intro t ht
    rcases Nat.eq_zero_or_pos (s t) with h0 | h0
    · have := s_eq_zero t h0; omega
    · exact h0
  have hhn : 3^(q1*q2*n) * 3^n = 3^(q1*q2*n+n) := (Nat.pow_add _ _ _).symm
  have hc1m : c1*m < 3^ℓ1 := by
    have : c1*m < 3^(q1*q2*n)*3^n := Nat.mul_lt_mul_of_lt_of_lt hc1h hm3
    exact Nat.lt_of_lt_of_le this (by rw [hhn]; exact pm (by omega))
  refine ⟨W, hW, hZ, ?_, hW0, ?_, ?_, ?_, hpos _ (by omega), hpos _ (by omega)⟩
  · rw [hZ, hsum, hs1, hs2]
  · have h1 : 3^ℓ1*m + c1*m < 3^ℓ1*(m+1) := by rw [Nat.mul_succ]; omega
    have h2 : 3^ℓ1*(m+1) ≤ 3^ℓ1*3^n := Nat.mul_le_mul_left _ hm3
    rw [Nat.pow_add]; omega
  · have hc2m : c2*m < 3^(q1*q2*n+n) := by rw [← hhn]; exact Nat.mul_lt_mul_of_lt_of_lt hc2h hm3
    have hWl : W < 3^(ℓ1-i) := Nat.lt_of_lt_of_le hWh (pm (by omega))
    have h1 : 3^(ℓ1-i)*(c2*m) + W < 3^(ℓ1-i)*(c2*m+1) := by rw [Nat.mul_succ]; omega
    have h2 : 3^(ℓ1-i)*(c2*m+1) ≤ 3^(ℓ1-i)*3^(q1*q2*n+n) := Nat.mul_le_mul_left _ hc2m
    have h3 : 3^(ℓ1-i)*3^(q1*q2*n+n) ≤ 3^(ℓ1 + q1*q2*n + n) := by
      rw [← Nat.pow_add]; exact pm (by omega)
    omega
  · rw [blocks _ hc1m, hs1]

/-! ### The columns below the wrap -/

/-- `s x ≡ x (mod 2)`, since `3 ≡ 1 (mod 2)`. (Red team T0046, finding 3.) -/
theorem s_mod2 (x : Nat) : s x % 2 = x % 2 := by
  induction x using Nat.strongRecOn with
  | ind x ih =>
    by_cases hx : x = 0
    · subst hx; simp
    · rw [digit x]
      have := ih (x/3) (by omega)
      omega

theorem two_le_s_two_mul {m : Nat} (hm : 1 ≤ m) : 2 ≤ s (2*m) := by
  have h1 := s_mod2 (2*m)
  have h2 : s (2*m) ≠ 0 := fun h => by have := s_eq_zero _ h; omega
  omega

/-- Below the wrap every certificate for the cubic head pays `star a₁ + star a₂ + n + 2`. -/
theorem cubic_lower {n q1 q2 ℓ1 ℓ2 j c1 c2 b H1 H2 : Nat} (hn : 1 ≤ n) (hq1 : 1 ≤ q1)
    (hq2 : 2*q1 + 1 ≤ q2) (hq2' : q2 + 1 ≤ 2*q1*n)
    (hc1 : c1 = qTail n q1) (hc2 : c2 = rep (q1*n) q2)
    (hl1 : 2*(q1*q2*n) + n ≤ ℓ1) (hl2 : ℓ1 + 2*(q1*q2*n) + 2*n + 2 ≤ ℓ2) (hj : j < q1*q2*n)
    (hb : 3^(q1*q2*n)*b = qOnes n*((3^ℓ1 + c1)*(3^ℓ2 + c2)) + 1)
    (hg1 : Gap (3^ℓ1 + c1) H1) (hg2 : Gap (3^ℓ2 + c2) H2) (hH1 : n + 1 ≤ H1) (hH2 : n + 1 ≤ H2)
    (hrel : ∀ u c, 1 < u → 1 < c → (3^ℓ2 + c2)*(3^ℓ1 + c1) = u*c → u ≠ 3^ℓ1 + c1 → c ≠ 3^ℓ1 + c1 →
        star (3^ℓ1 + c1) + (3*ℓ2 + s c2) + (n+2) ≤ star u + star c)
    (hsa : 3*ℓ2 + star (3^ℓ1 + c1) ≤ star ((3^ℓ2 + c2)*(3^ℓ1 + c1)))
    (hs2 : star (3^ℓ2 + c2) ≤ 3*ℓ2 + s c2) :
    star (3^ℓ1 + c1) + star (3^ℓ2 + c2) + (n+2) ≤ F ((3^ℓ1 + c1)*(3^ℓ2 + c2)) (3^j*b) := by
  have hq2a : 1 ≤ q2 := by omega
  have hh : q1*n ≤ q1*q2*n := by rw [Nat.mul_right_comm]; exact Nat.le_mul_of_pos_right _ hq2a
  have hsc2 : s c2 = q2 := by rw [hc2]; exact rep_s (Nat.mul_pos hq1 hn) q2
  have hsc1 : s c1 = 2*q1 := by rw [hc1]; exact qTail_s hn q1
  have hc1l : c1 < 3^ℓ1 := by rw [hc1]; exact Nat.lt_of_lt_of_le (qTail_lt hn q1) (pm (by omega))
  have hc2h : c2 < 3^(q1*q2*n) := by
    have := rep_lt (L := q1*n) (Nat.mul_pos hq1 hn) q2
    rw [hc2]; rwa [show q2*(q1*n) = q1*q2*n by ac_rfl] at this
  have hc2l : c2 < 3^ℓ2 := Nat.lt_of_lt_of_le hc2h (pm (by omega))
  have hsa1 : s (3^ℓ1 + c1) = 1 + 2*q1 := by
    rw [show 3^ℓ1 + c1 = 3^ℓ1*1 + c1 by rw [Nat.mul_one], blocks 1 hc1l, s1, hsc1]
  have hsa2 : s (3^ℓ2 + c2) = 1 + q2 := by
    rw [show 3^ℓ2 + c2 = 3^ℓ2*1 + c2 by rw [Nat.mul_one], blocks 1 hc2l, s1, hsc2]
  have hc2g : 1 < c2 := by
    by_cases h0 : c2 = 0
    · rw [h0, sz] at hsc2; omega
    by_cases h1 : c2 = 1
    · rw [h1, s1] at hsc2; omega
    omega
  have hA1 : 1 < 3^ℓ1 + c1 := by have := Nat.one_lt_pow (n := ℓ1) (by omega) (show 1 < 3 by decide); omega
  have hA2 : 1 < 3^ℓ2 + c2 := by have := Nat.one_lt_pow (n := ℓ2) (by omega) (show 1 < 3 by decide); omega
  have hA : 2 ≤ (3^ℓ1 + c1)*(3^ℓ2 + c2) :=
    Nat.le_trans hA1 (Nat.le_mul_of_pos_right _ (by omega))
  have hi1 : 1 ≤ q1*q2*n - j := by omega
  have hih : q1*q2*n - j ≤ q1*q2*n := by omega
  have hx : 3^(q1*q2*n - j)*(3^j*b) = qOnes n*((3^ℓ1 + c1)*(3^ℓ2 + c2)) + 1 := by
    rw [← Nat.mul_assoc, ← Nat.pow_add, Nat.sub_add_cancel (by omega : j ≤ q1*q2*n), hb]
  have hx' : 3^(q1*q2*n - j)*(3^j*b) = (3^ℓ1 + c1)*(3^ℓ2 + c2)*qOnes n + 1 := by
    rw [hx, Nat.mul_comm (qOnes n)]
  generalize 3^j*b = x at hx hx' ⊢
  generalize q1*q2*n - j = i at hx hx' hi1 hih
  obtain ⟨W0, -, -, hsx, hW0, -, -, -, -, -⟩ := zfull hn hq1 hq2a hc1 hc2 hi1 hih hl1 (by omega)
    (qOnes_pos hn) (Nat.le_refl _) hx'
  have hs2U : s (2*qOnes n) = 2*n := by
    rw [show 2*qOnes n = 3^n - 1 by have := qOnes_spec n; omega, full]
  rw [qOnes_s, hs2U] at hsx
  have hq2n : q2 ≤ q2*n := Nat.le_mul_of_pos_right _ hn
  have hq1n : q1*(2*n) = 2*q1*n := by ac_rfl
  have hq1n' : 1 ≤ q1*(2*n) := Nat.mul_pos hq1 (by omega)
  have hsa' : 3*ℓ2 + star (3^ℓ1 + c1) ≤ star ((3^ℓ1 + c1)*(3^ℓ2 + c2)) := by
    rw [Nat.mul_comm (3^ℓ1 + c1)]; exact hsa
  apply F_two_lower (H1 := H1) (H2 := H2) hA1 hA2 hg1 hg2 (by omega) (by omega)
  · intro u c hu hc he hua hca
    have := hrel u c hu hc (by rw [Nat.mul_comm]; exact he) hua hca
    omega
  · omega
  · intro T y v hy he
    obtain ⟨m, hm1, hmU, hsm, hT⟩ := peel_m hA hi1 hx hy he
    obtain ⟨W, -, -, hsT, hW, -, -, -, h2m, hm1'⟩ :=
      zfull hn hq1 hq2a hc1 hc2 hi1 hih hl1 (by omega) hm1 (by omega) hT
    rw [qOnes_s] at hsm
    have f1 : q1 ≤ q1 * s (2*m) := Nat.le_mul_of_pos_right _ h2m
    have f2 : q2 ≤ q2 * s m := Nat.le_mul_of_pos_right _ hm1'
    omega
  · intro T y v hy he
    have hprod : s x ≤ s T + (1 + 2*q1) * s y := by
      have h1 := sa T (3^v*((3^ℓ1 + c1)*y))
      rw [sp] at h1
      have h2 := sm (3^ℓ1 + c1) y
      rw [hsa1] at h2
      rw [he]; omega
    refine ⟨?_, ?_⟩
    · rcases Nat.lt_or_ge (s y) (n+2) with hlt | hge
      · have f1 : q1 * s y ≤ q1 * (n+1) := Nat.mul_le_mul_left _ (by omega)
        have e1 : (1 + 2*q1) * s y = s y + 2*(q1 * s y) := by
          rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
        have e2 : q1 * (n+1) = q1*n + q1 := Nat.mul_succ _ _
        have e3 : q1*(2*n) = 2*(q1*n) := Nat.mul_left_comm _ _ _
        have : 2*q1 + 1 ≤ q2*n := Nat.le_trans hq2 hq2n
        omega
      · omega
    · intro T1 y' w hy' hyeq
      have hx2 : x = (T + 3^v*((3^ℓ1 + c1)*T1)) + 3^(v+w)*(((3^ℓ1 + c1)*(3^ℓ2 + c2))*y') := by
        rw [he, hyeq, Nat.pow_add]
        generalize 3^v = P
        generalize 3^w = Q
        generalize 3^ℓ1 + c1 = A1
        generalize 3^ℓ2 + c2 = A2
        grind
      obtain ⟨m, hm1, hmU, hsm, hT⟩ := peel_m hA hi1 hx hy' hx2
      obtain ⟨W, -, -, hsZ, hW, -, -, -, h2m, hm1'⟩ :=
        zfull hn hq1 hq2a hc1 hc2 hi1 hih hl1 (by omega) hm1 (by omega) hT
      rw [qOnes_s] at hsm
      have hprod : s (T + 3^v*((3^ℓ1 + c1)*T1)) ≤ s T + (1 + 2*q1) * s T1 := by
        have h1 := sa T (3^v*((3^ℓ1 + c1)*T1))
        rw [sp] at h1
        have h2 := sm (3^ℓ1 + c1) T1
        rw [hsa1] at h2
        omega
      rcases Nat.lt_or_ge (s T1) (s m + 2) with hlt | hge
      · have f1 : q1 * s T1 ≤ q1 * (s m + 1) := Nat.mul_le_mul_left _ (by omega)
        have f2 : (2*q1+1) * s m ≤ q2 * s m := Nat.mul_le_mul_right _ hq2
        have f3 : q1 * 2 ≤ q1 * s (2*m) := Nat.mul_le_mul_left q1 (two_le_s_two_mul hm1)
        have f4 : q1 ≤ q1 * s m := Nat.le_mul_of_pos_right _ hm1'
        have e1 : (1 + 2*q1) * s T1 = s T1 + 2*(q1 * s T1) := by
          rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
        have e2 : q1 * (s m + 1) = q1 * s m + q1 := Nat.mul_succ _ _
        have e3 : (2*q1+1) * s m = 2*(q1 * s m) + s m := by
          rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
        omega
      · omega
  · intro T y v hy he
    have hprod : s x ≤ s T + (1 + q2) * s y := by
      have h1 := sa T (3^v*((3^ℓ2 + c2)*y))
      rw [sp] at h1
      have h2 := sm (3^ℓ2 + c2) y
      rw [hsa2] at h2
      rw [he]; omega
    refine ⟨?_, ?_⟩
    · rcases Nat.lt_or_ge (s y) (n+2) with hlt | hge
      · have f1 : q2 * s y ≤ q2 * (n+1) := Nat.mul_le_mul_left _ (by omega)
        have e1 : (1 + q2) * s y = s y + q2 * s y := by rw [Nat.add_mul, Nat.one_mul]
        have e2 : q2 * (n+1) = q2*n + q2 := Nat.mul_succ _ _
        omega
      · omega
    · intro T1 y' w hy' hyeq
      have hx2 : x = (T + (3^ℓ2 + c2)*(3^v*T1)) + 3^(v+w)*(((3^ℓ1 + c1)*(3^ℓ2 + c2))*y') := by
        rw [he, hyeq, Nat.pow_add]
        generalize 3^v = P
        generalize 3^w = Q
        generalize 3^ℓ1 + c1 = A1
        generalize 3^ℓ2 + c2 = A2
        grind
      obtain ⟨m, hm1, hmU, hsm, hT⟩ := peel_m hA hi1 hx hy' hx2
      obtain ⟨W, hW, hZ, -, -, hHZ, hLZ, hsHZ, h2m, hm1'⟩ :=
        zfull hn hq1 hq2a hc1 hc2 hi1 hih hl1 (by omega) hm1 (by omega) hT
      rw [qOnes_s] at hsm
      have f3 : q1 ≤ q1 * s (2*m) := Nat.le_mul_of_pos_right _ h2m
      have hcR : c2 * 3^(ℓ1+n) ≤ 3^(ℓ1 + q1*q2*n + n) := by
        have := Nat.mul_le_mul_right (3^(ℓ1+n)) (Nat.le_of_lt hc2h)
        rw [← Nat.pow_add] at this
        rwa [show q1*q2*n + (ℓ1+n) = ℓ1 + q1*q2*n + n by omega] at this
      have hZ' : T + (3^(i + (ℓ2 - i)) + c2)*(3^v*T1) =
          3^(ℓ2-i)*(3^ℓ1*m + c1*m) + (3^(ℓ1-i)*(c2*m) + W) := by
        rw [show i + (ℓ2 - i) = ℓ2 by omega]; exact hZ
      have hb5 := blockA5 (e := ℓ2 - i) (n := n) hi1 (by omega) rfl rfl hW hZ' hLZ hHZ hcR (by omega)
        hc2g (by omega)
      rw [sp] at hb5
      omega

/-! ### The family -/

/-- T0046 (integer form): for `n, q₁ ≥ 1`, `q₂ ≥ 2q₁+1`, `2q₁n ≥ q₂+1` and every `X` there is `N ≥ X` with
`K N ≥ q₁q₂n` and `3^(star N) ≤ 3^(2q₁+q₂+n+1) N^3`, i.e. `δ_st(N) ≤ 2q₁+q₂+n+1`. -/
theorem cubic_family (n q1 q2 X : Nat) (hn : 1 ≤ n) (hq1 : 1 ≤ q1) (hq2 : 2*q1 + 1 ≤ q2)
    (hq2' : q2 + 1 ≤ 2*q1*n) :
    ∃ N, X ≤ N ∧ q1*q2*n ≤ K N ∧ 3^(star N) ≤ 3^(2*q1+q2+n+1) * N^3 := by
  have hq2a : 1 ≤ q2 := by omega
  have hc13 : ¬3 ∣ qTail n q1 := by have := qTail_mod hn hq1; omega
  have hc2mod : rep (q1*n) q2 % 3 = 1 := rep_mod (Nat.mul_pos hq1 hn) hq2a
  have hc23 : ¬3 ∣ rep (q1*n) q2 := by omega
  have hc2p : 0 < rep (q1*n) q2 := by omega
  have hsc1 : s (qTail n q1) = 2*q1 := qTail_s hn q1
  have hsc2 : s (rep (q1*n) q2) = q2 := rep_s (Nat.mul_pos hq1 hn) q2
  obtain ⟨ℓ1, hℓ1a, hℓ1b⟩ : ∃ ℓ1, 2*(3^(s (qTail n q1) + (n+2+q2) + 4))^13 + 2*len3 (qTail n q1) + 1 ≤ ℓ1 ∧
      2*(q1*q2*n) + n ≤ ℓ1 := ⟨_ + _, Nat.le_add_right _ _, Nat.le_add_left _ _⟩
  obtain ⟨hg1, hL1⟩ := seed_explicit (qTail n q1) (n+2+q2) hc13 ℓ1 hℓ1a
  have hA1 : 1 < 3^ℓ1 + qTail n q1 := by
    have := Nat.one_lt_pow (n := ℓ1) (by omega) (show 1 < 3 by decide); omega
  have hA13 : ¬3 ∣ 3^ℓ1 + qTail n q1 := by
    have := qTail_mod hn hq1
    obtain ⟨t, ht⟩ : ∃ t, ℓ1 = t + 1 := ⟨ℓ1 - 1, by omega⟩
    rw [ht, Nat.pow_succ]; omega
  obtain ⟨k0, hk0⟩ := prod_head (G := n+2) (H1 := n+2+q2) hA1 hA13 hc2p hc23 hg1 (by rw [hsc2]; omega)
  obtain ⟨ℓ2, hℓ2a, hℓ2b, hℓ2c⟩ : ∃ ℓ2, k0 ≤ ℓ2 ∧
      2*(3^(s (rep (q1*n) q2) + (n+1) + 4))^13 + 2*len3 (rep (q1*n) q2) + 1 ≤ ℓ2 ∧
      ℓ1 + 2*(q1*q2*n) + 2*n + 2 ≤ ℓ2 :=
    ⟨k0 + (2*(3^(s (rep (q1*n) q2) + (n+1) + 4))^13 + 2*len3 (rep (q1*n) q2) + 1) +
      (ℓ1 + 2*(q1*q2*n) + 2*n + 2), by omega, by omega, by omega⟩
  obtain ⟨hg2, hL2⟩ := seed_explicit (rep (q1*n) q2) (n+1) hc23 ℓ2 hℓ2b
  obtain ⟨hrel, hsa⟩ := hk0 ℓ2 hℓ2a
  have hstar1 : star (3^ℓ1 + qTail n q1) = 3*ℓ1 + 2*q1 := by rw [← attains, hL1, hsc1]
  have hC1 : C (3^ℓ1 + qTail n q1) = 3*ℓ1 + 2*q1 := by rw [← Lzero, hL1, hsc1]
  have hstar2 : star (3^ℓ2 + rep (q1*n) q2) = 3*ℓ2 + q2 := by rw [← attains, hL2, hsc2]
  have hC2 : C (3^ℓ2 + rep (q1*n) q2) = 3*ℓ2 + q2 := by rw [← Lzero, hL2, hsc2]
  have hA2 : 1 < 3^ℓ2 + rep (q1*n) q2 := by
    have := Nat.one_lt_pow (n := ℓ2) (by omega) (show 1 < 3 by decide); omega
  have hA23 : ¬3 ∣ 3^ℓ2 + rep (q1*n) q2 := by
    obtain ⟨t, ht⟩ : ∃ t, ℓ2 = t + 1 := ⟨ℓ2 - 1, by omega⟩
    rw [ht, Nat.pow_succ]; omega
  have hA3 : ¬3 ∣ (3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2) :=
    fun h => (three_mul h).elim hA13 hA23
  have hApos : 1 < (3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2) :=
    Nat.lt_of_lt_of_le hA1 (Nat.le_mul_of_pos_right _ (by omega))
  -- the offset b with `3^h b = U a + 1`
  have hb : 3^(q1*q2*n) * (3^(ℓ2 - q1*q2*n)*(3^ℓ1*qOnes n + qTail n q1*qOnes n) +
      (3^(ℓ1 - q1*q2*n)*(rep (q1*n) q2*qOnes n) + 1)) =
      qOnes n*((3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2)) + 1 := by
    have e1 : 3^(q1*q2*n) * 3^(ℓ1 - q1*q2*n) = 3^ℓ1 := by rw [← Nat.pow_add]; congr 1; omega
    have e2 : 3^(q1*q2*n) * 3^(ℓ2 - q1*q2*n) = 3^ℓ2 := by rw [← Nat.pow_add]; congr 1; omega
    have e3 : qOnes n * (qTail n q1 * rep (q1*n) q2) + 1 = 3^(q1*q2*n) := by
      rw [c0_eq, qTail_spec]
    rw [← e1, ← e2]
    generalize 3^(q1*q2*n) = Q at e3 ⊢
    generalize 3^(ℓ1 - q1*q2*n) = P1
    generalize 3^(ℓ2 - q1*q2*n) = P2
    generalize qOnes n = U at e3 ⊢
    generalize qTail n q1 = c1 at e3 ⊢
    generalize rep (q1*n) q2 = c2 at e3 ⊢
    rw [← e3]
    grind
  refine K_of_columns (a := (3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2))
    (b := 3^(ℓ2 - q1*q2*n)*(3^ℓ1*qOnes n + qTail n q1*qOnes n) +
      (3^(ℓ1 - q1*q2*n)*(rep (q1*n) q2*qOnes n) + 1))
    (z := star (3^ℓ1 + qTail n q1) + star (3^ℓ2 + rep (q1*n) q2) + n + 1)
    (by omega) ?_ (fun j hj => ?_) ?_ X
  · rw [hstar1, hstar2, show 3*ℓ1 + 2*q1 + (3*ℓ2 + q2) + n + 1 = (2*q1+q2+n+1) + 3*(ℓ1+ℓ2) by omega,
      Nat.pow_add]
    apply Nat.mul_le_mul_left
    have e : 3^(3*(ℓ1+ℓ2)) = (3^ℓ1*3^ℓ2)^3 := by rw [← Nat.pow_add, ← Nat.pow_mul, Nat.mul_comm]
    rw [e]
    exact Nat.pow_le_pow_left (Nat.mul_le_mul (Nat.le_add_right _ _) (Nat.le_add_right _ _)) 3
  · have := cubic_lower (H1 := n+2+q2) (H2 := n+1) hn hq1 hq2 hq2' rfl rfl hℓ1b hℓ2c hj hb hg1 hg2
      (by omega) (by omega) hrel hsa (by rw [hstar2, hsc2]; omega)
    omega
  · rw [hb]
    have h1 := wrap_upper hApos hA3 (qOnes_pos hn)
    have h2 := cm (show 0 < 3^ℓ1 + qTail n q1 by omega) (show 0 < 3^ℓ2 + rep (q1*n) q2 by omega)
    rw [qOnes_s] at h1
    omega

/-- The case `q₁ = t`, `q₂ = 3t+1`, `n = 3t`: `K N ≥ 9t³+3t²` while `δ_st(N) ≤ 8t+2`. -/
theorem cubic_t (t X : Nat) (ht : 1 ≤ t) :
    ∃ N, X ≤ N ∧ t*(3*t+1)*(3*t) ≤ K N ∧ 3^(star N) ≤ 3^(8*t+2) * N^3 := by
  have h : 3*t + 1 + 1 ≤ 2*t*(3*t) := by
    have : t ≤ t*t := Nat.le_mul_of_pos_left t ht
    have e : 2*t*(3*t) = 6*(t*t) := by ac_rfl
    omega
  obtain ⟨N, hX, hK, hs⟩ := cubic_family (3*t) t (3*t+1) X (by omega) ht (by omega) h
  refine ⟨N, hX, hK, ?_⟩
  rwa [show 2*t + (3*t+1) + 3*t + 1 = 8*t+2 by omega] at hs

/-- No quadratic bound `K ≤ c·δ_st²` (integer form: `3^(star N) ≤ 3^D N^3` means `δ_st(N) ≤ D`). -/
theorem not_quadratic (c X : Nat) : ∃ N D, X ≤ N ∧ 3^(star N) ≤ 3^D * N^3 ∧ c*D*D < K N := by
  obtain ⟨N, hX, hK, hs⟩ := cubic_t (12*c+12) X (by omega)
  refine ⟨N, 8*(12*c+12)+2, hX, hs, ?_⟩
  generalize ht : 12*c+12 = t at hK
  have h1 : c*(8*t+2)*(8*t+2) ≤ c*(10*t)*(10*t) :=
    Nat.mul_le_mul (Nat.mul_le_mul_left _ (by omega)) (by omega)
  have h2 : c*(10*t)*(10*t) = 100*(c*(t*t)) := by grind
  have h3 : t*(3*t+1)*(3*t) = 9*(t*(t*t)) + 3*(t*t) := by grind
  have h4 : t*(t*t) = 12*(c*(t*t)) + 12*(t*t) := by rw [← ht]; grind
  have h5 : 1 ≤ t*t := Nat.mul_pos (by omega) (by omega)
  omega

/-- `q₁ = t`, `q₂ = 2t+1`, `n = 2t` (admissible after the red-team weakening `2q₁+1 ≤ q₂`):
`K N ≥ 4t³+2t²` with `δ_st(N) ≤ 6t+2`, i.e. `K ≥ (δ_st − 2)³/54`. -/
theorem cubic_t2 (t X : Nat) (ht : 1 ≤ t) :
    ∃ N, X ≤ N ∧ t*(2*t+1)*(2*t) ≤ K N ∧ 3^(star N) ≤ 3^(6*t+2) * N^3 := by
  have h : 2*t + 1 + 1 ≤ 2*t*(2*t) := by
    have h1 : t ≤ t*t := Nat.le_mul_of_pos_left t (by omega)
    have e : 2*t*(2*t) = 4*(t*t) := by ac_rfl
    omega
  obtain ⟨N, hX, hK, hs⟩ := cubic_family (2*t) t (2*t+1) X (by omega) ht (by omega) h
  refine ⟨N, hX, hK, ?_⟩
  rwa [show 2*t + (2*t+1) + 2*t + 1 = 6*t+2 by omega] at hs

/-- `not_quadratic` with arbitrarily large `D` (red team T0046, finding 7). -/
theorem not_quadratic_large (c X Y : Nat) :
    ∃ N D, X ≤ N ∧ Y ≤ D ∧ 3^(star N) ≤ 3^D * N^3 ∧ c*D*D < K N := by
  obtain ⟨N, hX, hK, hs⟩ := cubic_t (12*c+12+Y) X (by omega)
  refine ⟨N, 8*(12*c+12+Y)+2, hX, by omega, hs, ?_⟩
  generalize ht : 12*c+12+Y = t at hK
  have h1 : c*(8*t+2)*(8*t+2) ≤ c*(10*t)*(10*t) :=
    Nat.mul_le_mul (Nat.mul_le_mul_left _ (by omega)) (by omega)
  have h2 : c*(10*t)*(10*t) = 100*(c*(t*t)) := by grind
  have h3 : t*(3*t+1)*(3*t) = 9*(t*(t*t)) + 3*(t*t) := by grind
  have h4 : 12*(c*(t*t)) + 12*(t*t) ≤ t*(t*t) := by
    have : 12*c+12 ≤ t := by omega
    have := Nat.mul_le_mul_right (t*t) this
    grind
  have h5 : 1 ≤ t*t := Nat.mul_pos (by omega) (by omega)
  omega

end IntegerComplexity.Atlas

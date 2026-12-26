import IntegerComplexity
/-! Red team T0046 (scratch, not part of the build): the condition `3*q1 + 1 ≤ q2` of `cubic_family` can be
weakened to `2*q1 + 1 ≤ q2`, because `s (2*m)` is even (`s x ≡ x mod 2`), hence `≥ 2` for `m ≥ 1`.
`rt_cubic_lower`/`rt_cubic_family` are verbatim copies of `cubic_lower`/`cubic_family` (Atlas2/Cubic.lean @ f614ab0)
with only the hypothesis, one line of the (δ1a) case and three lines of the (δ1b) case changed. -/
namespace IntegerComplexity.Atlas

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
theorem rt_cubic_lower {n q1 q2 ℓ1 ℓ2 j c1 c2 b H1 H2 : Nat} (hn : 1 ≤ n) (hq1 : 1 ≤ q1)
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

/-- T0046 (integer form): for `n, q₁ ≥ 1`, `q₂ ≥ 3q₁+1`, `2q₁n ≥ q₂+1` and every `X` there is `N ≥ X` with
`K N ≥ q₁q₂n` and `3^(star N) ≤ 3^(2q₁+q₂+n+1) N^3`, i.e. `δ_st(N) ≤ 2q₁+q₂+n+1`. -/
theorem rt_cubic_family (n q1 q2 X : Nat) (hn : 1 ≤ n) (hq1 : 1 ≤ q1) (hq2 : 2*q1 + 1 ≤ q2)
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
  · have := rt_cubic_lower (H1 := n+2+q2) (H2 := n+1) hn hq1 hq2 hq2' rfl rfl hℓ1b hℓ2c hj hb hg1 hg2
      (by omega) (by omega) hrel hsa (by rw [hstar2, hsc2]; omega)
    omega
  · rw [hb]
    have h1 := wrap_upper hApos hA3 (qOnes_pos hn)
    have h2 := cm (show 0 < 3^ℓ1 + qTail n q1 by omega) (show 0 < 3^ℓ2 + rep (q1*n) q2 by omega)
    rw [qOnes_s] at h1
    omega

/-- `q₁ = t`, `q₂ = 2t+1`, `n = 2t`: `K N ≥ 4t³+2t²` with `δ_st(N) ≤ 6t+2`, i.e. `K ≥ (δ_st − 2)³/54`. -/
theorem rt_cubic_t (t X : Nat) (ht : 1 ≤ t) :
    ∃ N, X ≤ N ∧ t*(2*t+1)*(2*t) ≤ K N ∧ 3^(star N) ≤ 3^(6*t+2) * N^3 := by
  have h : 2*t + 1 + 1 ≤ 2*t*(2*t) := by
    have : t ≤ t*t := Nat.le_mul_of_pos_left t ht
    have e : 2*t*(2*t) = 4*(t*t) := by ac_rfl
    omega
  obtain ⟨N, hX, hK, hs⟩ := rt_cubic_family (2*t) t (2*t+1) X (by omega) ht (by omega) h
  refine ⟨N, hX, hK, ?_⟩
  rwa [show 2*t + (2*t+1) + 2*t + 1 = 6*t+2 by omega] at hs

end IntegerComplexity.Atlas

#print axioms IntegerComplexity.Atlas.rt_cubic_family
#print axioms IntegerComplexity.Atlas.rt_cubic_t

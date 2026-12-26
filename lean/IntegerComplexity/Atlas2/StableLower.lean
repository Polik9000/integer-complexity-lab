import IntegerComplexity.Atlas2.Cubic

/-! # δ_st → ∞ in the quadratic and cubic families (loop task T0057)

`quad_family` (T0044) and `cubic_family` (T0046) give arbitrarily large `N` with large `K N` and an *upper* bound on the
stable defect, `3^(star N) ≤ 3^E N^3`. Here we add the matching *lower* bound, in integer form `3^D N^3 ≤ 2·3^(star N)`
(i.e. `δ_st(N) ≥ D − log₃ 2`), so that the families are quadratic resp. cubic in the actual `δ_st`.

* `star_lower_of_F`: a uniform lower bound `w ≤ F a (3^j b)` on all columns gives `3k + w ≤ star (3^k a + b)` for large `k`.
* `K_of_columns_two`: `K_of_columns` with this lower bound and a size bound for `a`.
* `quad_family_two`: `δ_st(N) ∈ [2q+1 − log₃2, 2q+n+2]`.
* `cubic_head_lower`: the head `a = a₁a₂` of T0046 has `star a ≥ star a₁ + star a₂` (sharpening `prod_head` by `q₂`;
  argument of the T0046 red team: `s(c₂a₁) = q₂ + 2q₁q₂` and `F_gen_lower` with `G = q₂`).
* `cubic_family_two`: `δ_st(N) ∈ [2q₁+q₂ − log₃2, 2q₁+q₂+n+1]`; `cubic_t2_two`: `K ≥ 4t³+2t²` with
  `δ_st ∈ [4t+1 − log₃2, 6t+2]`.
-/

namespace IntegerComplexity.Atlas

/-- A uniform lower bound on the columns bounds the stable complexity of the affine family from below. -/
theorem star_lower_of_F {a b w : Nat} (ha : 0 < a) (hw : ∀ j, w ≤ F a (3^j*b)) :
    Ev (fun k => 3*k + w ≤ star (3^k*a + b)) := by
  obtain ⟨r, hr⟩ := trajectory ha b
  refine ⟨r, fun k hk => ?_⟩
  have e := hr k hk (K (3^k*a+b))
  rw [attains] at e
  have := hw (K (3^k*a+b))
  omega

/-- `81 A ≤ 101·3^L` gives `3^D A^3 ≤ 2·3^(3L+D)` (since `101³ ≤ 2·81³`). -/
theorem cube_two {A L D : Nat} (h : 81*A ≤ 101*3^L) : 3^D * A^3 ≤ 2 * 3^(3*L + D) := by
  have h1 := Nat.pow_le_pow_left h 3
  rw [Nat.mul_pow, Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm L 3] at h1
  have h2 : 101^3 * 3^(3*L) ≤ 81^3 * (2 * 3^(3*L)) := by
    rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right _ (by decide)
  have h3 : A^3 ≤ 2 * 3^(3*L) := Nat.le_of_mul_le_mul_left (Nat.le_trans h1 h2) (by decide)
  calc 3^D * A^3 ≤ 3^D * (2 * 3^(3*L)) := Nat.mul_le_mul_left _ h3
    _ = 2 * 3^(3*L + D) := by rw [Nat.pow_add]; ac_rfl

/-- `K_of_columns` together with the lower bound: if moreover every column costs at least `w` and
`3^D (a+1)^3 ≤ m·3^w`, the witnesses also satisfy `3^D N^3 ≤ m·3^(star N)`. -/
theorem K_of_columns_two {a b h z E w D m : Nat} (ha : 0 < a) (hz : 3^z ≤ 3^E * a^3)
    (hlow : ∀ j, j < h → z + 1 ≤ F a (3^j*b)) (hup : F a (3^h*b) ≤ z)
    (hw : ∀ j, w ≤ F a (3^j*b)) (hD : 3^D * (a+1)^3 ≤ m * 3^w) (X : Nat) :
    ∃ N, X ≤ N ∧ h ≤ K N ∧ 3^(star N) ≤ 3^E * N^3 ∧ 3^D * N^3 ≤ m * 3^(star N) := by
  obtain ⟨r, hr⟩ := trajectory ha b
  have hcol := hr (r + X + b) (by omega)
  refine ⟨3^(r+X+b)*a + b, ?_, ?_, ?_, ?_⟩
  · have h1 := le_pow3 (r+X+b)
    have h2 : 3^(r+X+b) ≤ 3^(r+X+b)*a := Nat.le_mul_of_pos_right _ ha
    omega
  · rcases Nat.lt_or_ge (K (3^(r+X+b)*a + b)) h with hK | hK
    · exfalso
      have e1 := attains (3^(r+X+b)*a + b)
      have e2 := star_le (3^(r+X+b)*a + b) h
      have e3 := hcol (K (3^(r+X+b)*a + b))
      have e4 := hcol h
      have e5 := hlow _ hK
      omega
    · exact hK
  · have e2 := star_le (3^(r+X+b)*a + b) h
    have e4 := hcol h
    have hs : star (3^(r+X+b)*a + b) ≤ 3*(r+X+b) + z := by omega
    apply Nat.le_trans (pm hs)
    rw [Nat.pow_add]
    have h1 := Nat.pow_le_pow_left (show 3^(r+X+b)*a ≤ 3^(r+X+b)*a+b by omega) 3
    rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm (r+X+b) 3] at h1
    calc 3^(3*(r+X+b)) * 3^z ≤ 3^(3*(r+X+b)) * (3^E * a^3) := Nat.mul_le_mul_left _ hz
      _ = 3^E * (3^(3*(r+X+b)) * a^3) := Nat.mul_left_comm _ _ _
      _ ≤ 3^E * (3^(r+X+b)*a+b)^3 := Nat.mul_le_mul_left _ h1
  · have e1 := attains (3^(r+X+b)*a + b)
    have e3 := hcol (K (3^(r+X+b)*a + b))
    have e5 := hw (K (3^(r+X+b)*a + b))
    have hs : 3*(r+X+b) + w ≤ star (3^(r+X+b)*a + b) := by omega
    have hb : b ≤ 3^(r+X+b) := by have := le_pow3 (r+X+b); omega
    have hN : 3^(r+X+b)*a + b ≤ 3^(r+X+b)*(a+1) := by rw [Nat.mul_add, Nat.mul_one]; omega
    have hN3 := Nat.pow_le_pow_left hN 3
    rw [Nat.mul_pow, ← Nat.pow_mul] at hN3
    calc 3^D * (3^(r+X+b)*a+b)^3 ≤ 3^D * (3^((r+X+b)*3) * (a+1)^3) := Nat.mul_le_mul_left _ hN3
      _ = 3^((r+X+b)*3) * (3^D * (a+1)^3) := Nat.mul_left_comm _ _ _
      _ ≤ 3^((r+X+b)*3) * (m * 3^w) := Nat.mul_le_mul_left _ hD
      _ = m * 3^(3*(r+X+b) + w) := by rw [Nat.pow_add, Nat.mul_comm 3 (r+X+b)]; ac_rfl
      _ ≤ m * 3^(star (3^(r+X+b)*a + b)) := Nat.mul_le_mul_left _ (pm hs)

/-! ### The quadratic family -/

/-- T0044 Věta 1 with the lower bound: `K N ≥ q n` and `δ_st(N) ∈ [2q+1 − log₃2, 2q+n+2]` (integer form). -/
theorem quad_family_two (n q X : Nat) (hn : 1 ≤ n) (hq : 1 ≤ q) :
    ∃ N, X ≤ N ∧ q*n ≤ K N ∧ 3^(star N) ≤ 3^(2*q+n+2) * N^3 ∧ 3^(2*q+1) * N^3 ≤ 2 * 3^(star N) := by
  have hnh : n ≤ q*n := Nat.le_mul_of_pos_left n hq
  have hc0 := qTail_lt hn q
  have hcs : s (3^(q*n) + qTail n q) = 2*q + 1 := by
    have e : 3^(q*n) + qTail n q = 3^(q*n)*1 + qTail n q := by rw [Nat.mul_one]
    rw [e, blocks 1 hc0, s1, qTail_s hn]; omega
  have hcmod : (3^(q*n) + qTail n q) % 3 = 2 := by
    have h1 := qTail_mod hn hq
    obtain ⟨t, ht⟩ : ∃ t, q*n = t + 1 := ⟨q*n - 1, by omega⟩
    rw [ht, Nat.pow_succ]; omega
  have hc3 : ¬3 ∣ 3^(q*n) + qTail n q := by omega
  obtain ⟨ℓ, hℓ1, hℓ2⟩ : ∃ ℓ, 2*(3^(s (3^(q*n) + qTail n q)+(n+1)+4))^13 +
      2*len3 (3^(q*n) + qTail n q) + 1 ≤ ℓ ∧ q*n + n + 1 ≤ ℓ :=
    ⟨_ + _, Nat.le_add_right _ _, Nat.le_add_left _ _⟩
  obtain ⟨hg, hL⟩ := seed_explicit (3^(q*n) + qTail n q) (n+1) hc3 ℓ hℓ1
  have hstar : star (3^ℓ + (3^(q*n) + qTail n q)) = 3*ℓ + (2*q+1) := by
    rw [← attains, hL, hcs]
  have hC : C (3^ℓ + (3^(q*n) + qTail n q)) = 3*ℓ + (2*q+1) := by
    rw [← Lzero, hL, hcs]
  have ha1 : 1 < 3^ℓ + (3^(q*n) + qTail n q) := by have := pp ℓ; have := pp (q*n); omega
  have ha3 : ¬3 ∣ 3^ℓ + (3^(q*n) + qTail n q) := by
    obtain ⟨t, ht⟩ : ∃ t, ℓ = t + 1 := ⟨ℓ - 1, by omega⟩
    rw [ht, Nat.pow_succ]; omega
  have hz : 3^(star (3^ℓ + (3^(q*n) + qTail n q)) + n + 1) ≤
      3^(2*q+n+2) * (3^ℓ + (3^(q*n) + qTail n q))^3 := by
    rw [hstar, show 3*ℓ + (2*q+1) + n + 1 = (2*q+n+2) + 3*ℓ by omega, Nat.pow_add]
    apply Nat.mul_le_mul_left
    have e : 3^(3*ℓ) = (3^ℓ)^3 := by rw [← Nat.pow_mul, Nat.mul_comm]
    rw [e]
    exact Nat.pow_le_pow_left (Nat.le_add_right _ _) 3
  -- size: `81 (a+1) ≤ 101·3^ℓ`, from `9·3^(qn) ≤ 3^ℓ`
  have h9 : 9 * 3^(q*n) ≤ 3^ℓ := by
    have := pm (show q*n + 2 ≤ ℓ by omega)
    rw [Nat.pow_succ, Nat.pow_succ] at this; omega
  have hsize : 81 * (3^ℓ + (3^(q*n) + qTail n q) + 1) ≤ 101 * 3^ℓ := by omega
  refine K_of_columns_two (b := 3^(ℓ-q*n)*qOnes n + (qOnes n + 1)) (w := 3*ℓ + (2*q+1)) (D := 2*q+1) (m := 2)
    (Nat.lt_trans (by decide) ha1) hz (fun j hj => ?_) ?_ (fun j => ?_) ?_ X
  · have := quad_lower hn hq hℓ2 hj hg
    omega
  · rw [wrap_id n q ℓ (by omega)]
    have := wrap_upper ha1 ha3 (qOnes_pos hn)
    rw [hC, qOnes_s] at this
    rw [hstar]; omega
  · rw [← hstar]; exact (best _ _).lower (by omega)
  · have := cube_two (D := 2*q+1) hsize
    rwa [show 3*ℓ + (2*q+1) = 3*ℓ + (2*q+1) from rfl]

/-! ### The cubic family -/

/-- The head of T0046: for `ℓ₂` large, `star ((3^ℓ₁ + c₁)(3^ℓ₂ + c₂)) ≥ star a₁ + star a₂`
(`= 3ℓ₁ + 2q₁ + 3ℓ₂ + q₂`). Sharpens `prod_head` (i) by `q₂`. -/
theorem cubic_head_lower {n q1 q2 ℓ1 : Nat} (hn : 1 ≤ n) (hq1 : 1 ≤ q1) (hq2a : 1 ≤ q2)
    (hℓ1 : q1*q2*n ≤ ℓ1) (hg1 : Gap (3^ℓ1 + qTail n q1) (n+2+q2)) :
    Ev (fun k => 3*k + (star (3^ℓ1 + qTail n q1) + q2) ≤
      star (3^k*(3^ℓ1 + qTail n q1) + rep (q1*n) q2*(3^ℓ1 + qTail n q1))) := by
  have hA : 0 < 3^ℓ1 + qTail n q1 := by have := pp ℓ1; omega
  apply star_lower_of_F hA
  intro j
  -- digit sums
  have hq1n : q1*n ≤ q1*q2*n := Nat.mul_le_mul_right n (Nat.le_mul_of_pos_right q1 hq2a)
  have hc1 : qTail n q1 < 3^ℓ1 := Nat.lt_of_lt_of_le (qTail_lt hn q1) (pm (by omega))
  have hsA : s (3^ℓ1 + qTail n q1) = 1 + 2*q1 := by
    have e : 3^ℓ1 + qTail n q1 = 3^ℓ1*1 + qTail n q1 := by rw [Nat.mul_one]
    rw [e, blocks 1 hc1, s1, qTail_s hn]
  have hc0 : qTail n (q1*q2) < 3^ℓ1 := Nat.lt_of_lt_of_le (qTail_lt hn (q1*q2)) (pm hℓ1)
  have hsx : s (rep (q1*n) q2*(3^ℓ1 + qTail n q1)) = q2 + 2*(q1*q2) := by
    have e : rep (q1*n) q2*(3^ℓ1 + qTail n q1) = 3^ℓ1 * rep (q1*n) q2 + qTail n (q1*q2) := by
      rw [← c0_eq, Nat.mul_add]; ac_rfl
    rw [e, blocks _ hc0, rep_s (Nat.mul_pos hq1 hn), qTail_s hn]
  have h := F_gen_lower (G := q2) hA hg1 (x := 3^j*(rep (q1*n) q2*(3^ℓ1 + qTail n q1)))
    (by rw [sp, hsx]; omega) (fun T y v hy hx => ?_)
  · omega
  · -- every peeling `x = T + 3^v (a₁ y)` has `s T + s y ≥ q₂`
    have h1 : s (3^j*(rep (q1*n) q2*(3^ℓ1 + qTail n q1))) ≤ s T + s ((3^ℓ1 + qTail n q1)*y) := by
      rw [hx]; have := sa T (3^v*((3^ℓ1 + qTail n q1)*y)); rwa [sp] at this
    have h2 := sm (3^ℓ1 + qTail n q1) y
    rw [sp, hsx] at h1
    rw [hsA] at h2
    have e : (1 + 2*q1) * s y = s y + 2*(q1 * s y) := by rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
    rw [e] at h2
    rcases Nat.lt_or_ge q2 (s y) with h3 | h3
    · omega
    · have := Nat.mul_le_mul_left q1 h3
      omega

/-- T0046 Věta 1 with the lower bound: `K N ≥ q₁q₂n` and `δ_st(N) ∈ [2q₁+q₂ − log₃2, 2q₁+q₂+n+1]`. -/
theorem cubic_family_two (n q1 q2 X : Nat) (hn : 1 ≤ n) (hq1 : 1 ≤ q1) (hq2 : 2*q1 + 1 ≤ q2)
    (hq2' : q2 + 1 ≤ 2*q1*n) :
    ∃ N, X ≤ N ∧ q1*q2*n ≤ K N ∧ 3^(star N) ≤ 3^(2*q1+q2+n+1) * N^3 ∧
      3^(2*q1+q2) * N^3 ≤ 2 * 3^(star N) := by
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
  obtain ⟨k1, hk1⟩ := cubic_head_lower hn hq1 hq2a (by omega) hg1
  obtain ⟨ℓ2, hℓ2a, hℓ2b, hℓ2c, hℓ2d⟩ : ∃ ℓ2, k0 ≤ ℓ2 ∧
      2*(3^(s (rep (q1*n) q2) + (n+1) + 4))^13 + 2*len3 (rep (q1*n) q2) + 1 ≤ ℓ2 ∧
      ℓ1 + 2*(q1*q2*n) + 2*n + 2 ≤ ℓ2 ∧ k1 ≤ ℓ2 :=
    ⟨k0 + (2*(3^(s (rep (q1*n) q2) + (n+1) + 4))^13 + 2*len3 (rep (q1*n) q2) + 1) +
      (ℓ1 + 2*(q1*q2*n) + 2*n + 2) + k1, by omega, by omega, by omega, by omega⟩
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
  -- the sharpened head bound
  have hhead : 3*ℓ1 + 2*q1 + (3*ℓ2 + q2) ≤ star ((3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2)) := by
    have h := hk1 ℓ2 hℓ2d
    dsimp only at h
    have e : 3^ℓ2*(3^ℓ1 + qTail n q1) + rep (q1*n) q2*(3^ℓ1 + qTail n q1) =
        (3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2) := by rw [Nat.mul_add (3^ℓ1 + qTail n q1)]; ac_rfl
    rw [e, hstar1] at h
    omega
  -- size: `81 (a+1) ≤ 101·3^(ℓ₁+ℓ₂)`
  have hq1n : q1*n ≤ q1*q2*n := Nat.mul_le_mul_right n (Nat.le_mul_of_pos_right q1 hq2a)
  have h91 : 9 * qTail n q1 ≤ 3^ℓ1 := by
    have h1 := qTail_lt hn q1
    have h2 := pm (show q1*n + 2 ≤ ℓ1 by
      have : 1 ≤ q1*q2*n := Nat.mul_pos (Nat.mul_pos hq1 hq2a) hn
      omega)
    rw [Nat.pow_succ, Nat.pow_succ] at h2; omega
  have h92 : 9 * rep (q1*n) q2 ≤ 3^ℓ2 := by
    have h1 := rep_lt (Nat.mul_pos hq1 hn) q2
    rw [show q2*(q1*n) = q1*q2*n by ac_rfl] at h1
    have h2 := pm (show q1*q2*n + 2 ≤ ℓ2 by omega)
    rw [Nat.pow_succ, Nat.pow_succ] at h2; omega
  have hsize : 81 * ((3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2) + 1) ≤ 101 * 3^(ℓ1+ℓ2) := by
    have h1 : 9*(3^ℓ1 + qTail n q1) ≤ 10*3^ℓ1 := by omega
    have h2 : 9*(3^ℓ2 + rep (q1*n) q2) ≤ 10*3^ℓ2 := by omega
    have h3 := Nat.mul_le_mul h1 h2
    have e1 : 9*(3^ℓ1 + qTail n q1) * (9*(3^ℓ2 + rep (q1*n) q2)) =
        81*((3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2)) := by grind
    have e2 : 10*3^ℓ1*(10*3^ℓ2) = 100*3^(ℓ1+ℓ2) := by rw [Nat.pow_add]; grind
    rw [e1, e2] at h3
    have h4 : 81 ≤ 3^(ℓ1+ℓ2) := pm (show 4 ≤ ℓ1+ℓ2 by omega)
    omega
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
  refine K_of_columns_two (a := (3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2))
    (b := 3^(ℓ2 - q1*q2*n)*(3^ℓ1*qOnes n + qTail n q1*qOnes n) +
      (3^(ℓ1 - q1*q2*n)*(rep (q1*n) q2*qOnes n) + 1))
    (z := star (3^ℓ1 + qTail n q1) + star (3^ℓ2 + rep (q1*n) q2) + n + 1)
    (w := 3*(ℓ1+ℓ2) + (2*q1+q2)) (D := 2*q1+q2) (m := 2)
    (by omega) ?_ (fun j hj => ?_) ?_ (fun j => ?_) (cube_two hsize) X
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
  · have := (best ((3^ℓ1 + qTail n q1)*(3^ℓ2 + rep (q1*n) q2)) (3^j*
      (3^(ℓ2 - q1*q2*n)*(3^ℓ1*qOnes n + qTail n q1*qOnes n) +
      (3^(ℓ1 - q1*q2*n)*(rep (q1*n) q2*qOnes n) + 1)))).lower (by omega)
    omega

/-- `q₁ = t`, `q₂ = 2t+1`, `n = 2t`: `K N ≥ 4t³+2t²` with `δ_st(N) ∈ [4t+1 − log₃2, 6t+2]`, so the family is cubic in
the actual stable defect: `K ≥ (δ_st − 2)³/54` and `δ_st ≥ 4t + 1 − log₃2 → ∞`. -/
theorem cubic_t2_two (t X : Nat) (ht : 1 ≤ t) :
    ∃ N, X ≤ N ∧ t*(2*t+1)*(2*t) ≤ K N ∧ 3^(star N) ≤ 3^(6*t+2) * N^3 ∧
      3^(4*t+1) * N^3 ≤ 2 * 3^(star N) := by
  have h : 2*t + 1 + 1 ≤ 2*t*(2*t) := by
    have h1 : t ≤ t*t := Nat.le_mul_of_pos_left t (by omega)
    have e : 2*t*(2*t) = 4*(t*t) := by ac_rfl
    omega
  obtain ⟨N, hX, hK, hs, hl⟩ := cubic_family_two (2*t) t (2*t+1) X (by omega) ht (by omega) h
  refine ⟨N, hX, hK, ?_, ?_⟩
  · rwa [show 2*t + (2*t+1) + 2*t + 1 = 6*t+2 by omega] at hs
  · rwa [show 2*t + (2*t+1) = 4*t+1 by omega] at hl

/-- `quad_family_two` with `n = 2q`: `K ≥ 2q²` with `δ_st(N) ∈ [2q+1 − log₃2, 4q+2]`. -/
theorem quad_q_two (q X : Nat) (hq : 1 ≤ q) :
    ∃ N, X ≤ N ∧ q*(2*q) ≤ K N ∧ 3^(star N) ≤ 3^(4*q+2) * N^3 ∧ 3^(2*q+1) * N^3 ≤ 2 * 3^(star N) := by
  obtain ⟨N, hX, hK, hs, hl⟩ := quad_family_two (2*q) q X (by omega) hq
  refine ⟨N, hX, hK, ?_, hl⟩
  rwa [show 2*q + 2*q + 2 = 4*q+2 by omega] at hs

end IntegerComplexity.Atlas

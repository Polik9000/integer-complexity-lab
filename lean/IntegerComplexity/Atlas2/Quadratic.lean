import IntegerComplexity.Atlas2.Family
import IntegerComplexity.Atlas2.MuBound
import IntegerComplexity.Atlas2.Target

/-! An unconditional quadratic family for the stabilization index (loop task T0044).

* `F_gen_lower`: the gap bound of `Path.gap_lower` for offsets that may exceed the coefficient. Besides the gap
  `H`, one needs a digit-sum bound `G` for the pure path and for every way of peeling off a whole multiple of the
  coefficient (`x = T + 3^v*(a*y)`).
* `qOnes n = (3^n-1)/2` (all digits `1`) and `qTail n q = 2*(1 + 3^n + … + 3^((q-1)n))`, with
  `qOnes n * qTail n q + 1 = 3^(q*n)`.
* `quad_family`: for all `n, q ≥ 1` and every `X` there is `N ≥ X` with `q*n ≤ K N` and
  `3^(star N) ≤ 3^(2q+n+2) * N^3` (i.e. `δ_st(N) ≤ 2q+n+2`). With `n = 2q` this gives `K > (δ_st-2)^2/8`.
  The witnesses are `a = 3^ℓ + 3^h + qTail n q` (a seed with a large gap), `h = q*n`,
  `b = 3^(ℓ-h)*qOnes n + qOnes n + 1`, so `3^h*b = qOnes n * a + 1`, and `N = 3^k*a + b`.
* `not_linear`: no bound `K ≤ c·δ_st` holds (integer form); `not_H0008`: H-0008 (a) is false (integer form). -/
namespace IntegerComplexity.Atlas

/-! ### The generalised gap bound -/

theorem gen_aux {a x G H : Nat} (ha : 0 < a) (hg : Gap a H) (hsx : G ≤ s x)
    (hc : ∀ T y v, 0 < y → x = T + 3^v*(a*y) → G ≤ s T + s y) :
    ∀ {a' y z : Nat}, Path a' y z → a' = a → ∀ T w, x = T + 3^w*y →
      star a + min G (H+1) ≤ s T + z := by
  intro a' y z h
  induction h with
  | stop a' =>
    intro ha' T w hx
    subst ha'
    have hxT : x = T := by rw [Nat.mul_zero, Nat.add_zero] at hx; exact hx
    rw [hxT] at hsx
    have := Nat.min_le_left G (H+1)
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
    · have hu2 : 1 < u := by omega
      have hc0 : 0 < c := by
        rcases Nat.eq_zero_or_pos c with h0 | h0
        · subst h0; rw [Nat.mul_zero] at ha'; omega
        · exact h0
      have h2 := star_le u r
      by_cases hc1 : c = 1
      · subst hc1
        rw [Nat.mul_one] at ha'
        subst ha'
        have hT := hc T y (w+r) hy (by rw [hx, Nat.pow_add]; ac_rfl)
        have h4 := p.unit rfl
        have := Nat.min_le_left G (H+1)
        omega
      · have hc2 : 1 < c := by omega
        have hgap := hg u c hu2 hc2 ha'.symm
        have h4 := p.lower hc0
        have := Nat.min_le_right G (H+1)
        omega

/-- Gap bound for an arbitrary offset: `F(a,x) ≥ star a + min(G, H+1)`. -/
theorem F_gen_lower {a x G H : Nat} (ha : 0 < a) (hg : Gap a H) (hsx : G ≤ s x)
    (hc : ∀ T y v, 0 < y → x = T + 3^v*(a*y) → G ≤ s T + s y) :
    star a + min G (H+1) ≤ F a x := by
  have := gen_aux ha hg hsx hc (best a x) rfl 0 0 (by simp)
  simpa using this

/-! ### Repunits and the periodic tail -/

/-- `qOnes n = 11…1` (n ternary ones) `= (3^n-1)/2`. -/
def qOnes : Nat → Nat
  | 0 => 0
  | n+1 => 3*qOnes n + 1

/-- `qTail n q = 2·(1 + 3^n + … + 3^((q-1)n))`. -/
def qTail (n : Nat) : Nat → Nat
  | 0 => 0
  | q+1 => 3^n*qTail n q + 2

theorem qOnes_spec (n : Nat) : 2*qOnes n + 1 = 3^n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [qOnes, Nat.pow_succ]; omega

theorem qOnes_s (n : Nat) : s (qOnes n) = n := by
  induction n with
  | zero => simp [qOnes]
  | succ n ih => rw [qOnes, low _ _ (by decide), ih]

theorem qOnes_succ_s {n : Nat} (hn : 1 ≤ n) : s (qOnes n + 1) = n+1 := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
  rw [Nat.add_comm 1 m, qOnes, Nat.add_assoc, low _ _ (by decide), qOnes_s]

theorem qOnes_pos {n : Nat} (hn : 1 ≤ n) : 1 ≤ qOnes n := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hn
  rw [Nat.add_comm 1 m, qOnes]; omega

theorem qOnes_lt (n : Nat) : qOnes n < 3^n := by
  have := qOnes_spec n; omega

theorem qTail_spec (n q : Nat) : qOnes n * qTail n q + 1 = 3^(q*n) := by
  induction q with
  | zero => simp [qTail]
  | succ q ih =>
    have h1 := qOnes_spec n
    rw [qTail]
    calc qOnes n * (3^n * qTail n q + 2) + 1
        = 3^n * (qOnes n * qTail n q) + (2*qOnes n + 1) := by
          rw [Nat.mul_add, Nat.mul_left_comm]; omega
      _ = 3^n * (qOnes n * qTail n q + 1) := by rw [h1, Nat.mul_add, Nat.mul_one]
      _ = 3^((q+1)*n) := by rw [ih, ← Nat.pow_add, Nat.succ_mul, Nat.add_comm]

theorem qTail_s {n : Nat} (hn : 1 ≤ n) (q : Nat) : s (qTail n q) = 2*q := by
  induction q with
  | zero => simp [qTail]
  | succ q ih =>
    have h2 : 2 < 3^n := by
      have := pm hn; rw [Nat.pow_one] at this; omega
    rw [qTail, blocks _ h2, ih, s2]; omega

theorem qTail_lt {n : Nat} (hn : 1 ≤ n) (q : Nat) : qTail n q < 3^(q*n) := by
  have h1 := qTail_spec n q
  have h2 : qTail n q ≤ qOnes n * qTail n q := Nat.le_mul_of_pos_left _ (qOnes_pos hn)
  omega

theorem qTail_mod {n q : Nat} (hn : 1 ≤ n) (hq : 1 ≤ q) : qTail n q % 3 = 2 := by
  obtain ⟨q', rfl⟩ := Nat.exists_eq_add_of_le hq
  obtain ⟨n', rfl⟩ := Nat.exists_eq_add_of_le hn
  rw [Nat.add_comm 1 q', qTail, Nat.add_comm 1 n', Nat.pow_succ, Nat.mul_comm (3^n') 3, Nat.mul_assoc]
  omega

theorem le_pow3 (k : Nat) : k ≤ 3^k := by
  induction k with
  | zero => decide
  | succ k ih => rw [Nat.pow_succ]; have := pp k; omega

/-! ### No power of three in the wrap -/

theorem no_pow {U c0 h m f : Nat} (hU : U*c0 + 1 = 3^h) (hUh : U < 3^h) (hm1 : 1 ≤ m) (hmU : m < U) :
    (3^h + c0)*m + 1 ≠ 3^f := by
  intro he
  rcases Nat.lt_or_ge f h with hf | hf
  · have h1 : 3^f < 3^h := Nat.pow_lt_pow_right (by decide) hf
    have h2 : 3^h ≤ (3^h + c0)*m :=
      Nat.le_trans (Nat.le_add_right _ _) (Nat.le_mul_of_pos_right _ hm1)
    omega
  · have hd : 3^h ∣ (3^h + c0)*m + 1 := by rw [he]; exact Nat.pow_dvd_pow 3 hf
    have hd2 : 3^h ∣ c0*m + 1 := by
      have e : (3^h + c0)*m + 1 = 3^h*m + (c0*m + 1) := by rw [Nat.add_mul]; omega
      rw [e] at hd
      exact (Nat.dvd_add_right (Nat.dvd_mul_right _ _)).mp hd
    obtain ⟨t, ht⟩ := hd2
    have e1 : U*(c0*m+1) + m = 3^h*m + U := by
      have e0 : (U*c0+1)*m = 3^h*m := by rw [hU]
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc] at e0
      rw [Nat.mul_add, Nat.mul_one]; omega
    rw [ht, Nat.mul_left_comm U] at e1
    have h3 : m < U*t := by
      have : 3^h*m < 3^h*(U*t) := by omega
      exact Nat.lt_of_mul_lt_mul_left this
    have h4 : 3^h*(m+1) ≤ 3^h*(U*t) := Nat.mul_le_mul_left _ h3
    rw [Nat.mul_add, Nat.mul_one] at h4
    omega

/-! ### Every way of peeling off a multiple of the coefficient costs `n+2` -/

theorem wrap_cond {ℓ h n i U c0 x T y v : Nat} (hU : U*c0 + 1 = 3^h) (hsU : s U = n) (hUn : U < 3^n)
    (hnh : n ≤ h) (hi1 : 1 ≤ i) (hih : i ≤ h) (hℓ : h + n + 1 ≤ ℓ)
    (hx : 3^i*x = U*(3^ℓ + (3^h + c0)) + 1) (hy : 0 < y)
    (he : x = T + 3^v*((3^ℓ + (3^h + c0))*y)) : n + 2 ≤ s T + s y := by
  have e1 : 3^i*T + (3^ℓ + (3^h + c0))*(3^(i+v)*y) = U*(3^ℓ + (3^h + c0)) + 1 := by
    rw [← hx, he, Nat.mul_add, Nat.pow_add]; ac_rfl
  have hc0 : c0 < 3^h := by
    have hU1 : 0 < U := by
      rcases Nat.eq_zero_or_pos U with h0 | h0
      · rw [h0, Nat.zero_mul] at hU
        have := pm (show 1 ≤ h by omega); rw [Nat.pow_one] at this; omega
      · exact h0
    have : c0 ≤ U*c0 := Nat.le_mul_of_pos_left _ hU1
    omega
  have hUh : U < 3^h := Nat.lt_of_lt_of_le hUn (pm hnh)
  generalize hA : 3^ℓ + (3^h + c0) = A at e1
  generalize hP : 3^(i+v)*y = P at e1
  have hA2 : 2 ≤ A := by
    have := pp ℓ; have := pp h; omega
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
  have hmU : m < U := by omega
  have hd : 3^i ∣ (3^h + c0)*m + 1 := by
    have e3 : A*m + 1 = 3^ℓ*m + ((3^h + c0)*m + 1) := by rw [← hA, Nat.add_mul]; omega
    have h1 : 3^i ∣ A*m + 1 := ⟨T, e2.symm⟩
    rw [e3] at h1
    exact (Nat.dvd_add_right (Nat.dvd_trans (Nat.pow_dvd_pow 3 (by omega : i ≤ ℓ))
      (Nat.dvd_mul_right _ _))).mp h1
  obtain ⟨W, hW⟩ := hd
  have hil : i + (ℓ - i) = ℓ := Nat.add_sub_of_le (by omega)
  have e4 : 3^i*T = 3^i*(3^(ℓ-i)*m + W) := by
    rw [e2, Nat.mul_add, ← Nat.mul_assoc, ← Nat.pow_add, hil, ← hW, ← hA, Nat.add_mul]; omega
  have hT : T = 3^(ℓ-i)*m + W := Nat.eq_of_mul_eq_mul_left (pp i) e4
  have hWlt : W < 3^(ℓ-i) := by
    have a1 : (3^h + c0)*m ≤ (3^h + c0)*3^n := Nat.mul_le_mul_left _ (by omega)
    have a2 : (3^h + c0)*3^n < (2*3^h)*3^n := Nat.mul_lt_mul_of_pos_right (by omega) (pp n)
    have a3 : 2*(3^h*3^n) < 3^ℓ := by
      have h1 : 3^(h+n+1) ≤ 3^ℓ := pm hℓ
      have h2 := Nat.mul_pos (pp h) (pp n)
      rw [Nat.pow_succ, Nat.pow_add] at h1; omega
    rw [Nat.mul_assoc] at a2
    have : 3^i*W < 3^i*3^(ℓ-i) := by rw [← Nat.pow_add, hil, ← hW]; omega
    exact Nat.lt_of_mul_lt_mul_left this
  have hsT : s T = s m + s W := by rw [hT, blocks m hWlt]
  have hsUm : s U ≤ s m + s y := by
    have := sa m P
    rw [← hP, sp] at this
    rw [hm, ← hP]; exact this
  have hW0 : W ≠ 0 := by intro h0; rw [h0, Nat.mul_zero] at hW; omega
  have hs0 : s W ≠ 0 := fun h0 => hW0 (s_eq_zero W h0)
  have hs1 : s W ≠ 1 := by
    intro h1
    obtain ⟨e, he'⟩ := s_eq_one W h1
    rw [he', ← Nat.pow_add] at hW
    exact no_pow hU hUh hm1 hmU hW
  omega

/-! ### The two sides of the wrap -/

/-- The wrap identity `3^h*b = U*a + 1`. -/
theorem wrap_id (n q ℓ : Nat) (hℓ : q*n ≤ ℓ) :
    3^(q*n)*(3^(ℓ-q*n)*qOnes n + (qOnes n + 1)) = qOnes n*(3^ℓ + (3^(q*n) + qTail n q)) + 1 := by
  have hs := qTail_spec n q
  rw [Nat.mul_add, ← Nat.mul_assoc, ← Nat.pow_add, Nat.add_sub_of_le hℓ, Nat.mul_add (3^(q*n)),
    Nat.mul_one, Nat.mul_add, Nat.mul_add]
  have c1 : 3^ℓ*qOnes n = qOnes n*3^ℓ := Nat.mul_comm _ _
  have c2 : 3^(q*n)*qOnes n = qOnes n*3^(q*n) := Nat.mul_comm _ _
  omega

/-- Below the wrap (`j < h`) every certificate pays `star a + n + 2`. -/
theorem quad_lower {n q ℓ j : Nat} (hn : 1 ≤ n) (hq : 1 ≤ q) (hℓ : q*n + n + 1 ≤ ℓ) (hj : j < q*n)
    (hg : Gap (3^ℓ + (3^(q*n) + qTail n q)) (n+1)) :
    star (3^ℓ + (3^(q*n) + qTail n q)) + (n+2) ≤
      F (3^ℓ + (3^(q*n) + qTail n q)) (3^j*(3^(ℓ-q*n)*qOnes n + (qOnes n + 1))) := by
  have hnh : n ≤ q*n := Nat.le_mul_of_pos_left n hq
  have hsx : n+2 ≤ s (3^j*(3^(ℓ-q*n)*qOnes n + (qOnes n + 1))) := by
    have h1 : qOnes n + 1 < 3^(ℓ-q*n) := by
      have := qOnes_lt n
      have := pm (show n+1 ≤ ℓ - q*n by omega)
      rw [Nat.pow_succ] at this; omega
    rw [sp, blocks _ h1, qOnes_s, qOnes_succ_s hn]; omega
  have hapos : 0 < 3^ℓ + (3^(q*n) + qTail n q) := Nat.lt_of_lt_of_le (pp ℓ) (Nat.le_add_right _ _)
  have key := F_gen_lower (G := n+2) (H := n+1) hapos hg hsx (by
    intro T y v hy he
    have hji : q*n - j + j = q*n := Nat.sub_add_cancel (by omega)
    refine wrap_cond (ℓ := ℓ) (h := q*n) (i := q*n - j) (qTail_spec n q) (qOnes_s n) (qOnes_lt n) hnh
      (by omega) (by omega) hℓ ?_ hy he
    rw [← Nat.mul_assoc, ← Nat.pow_add, hji, wrap_id n q ℓ (by omega)])
  have : min (n+2) (n+1+1) = n+2 := by omega
  rw [this] at key
  exact key

/-- At the wrap the offset `U*a + 1` costs at most `C a + s U + 1`. -/
theorem wrap_upper {a U : Nat} (ha : 1 < a) (h3 : ¬3 ∣ a) (hU : 0 < U) :
    F a (U*a + 1) ≤ C a + s U + 1 := by
  have p1 := pure 1 U
  have p2 := Path.times (u := a) (c := 1) (r := 0) (by omega) h3 (by simpa using ha) hU p1
  have p3 := Path.plus (x := 1) (by decide) p2
  rw [Nat.mul_one, Nat.pow_zero, Nat.one_mul, Lzero, star_one, one] at p3
  have := p3.bound
  rw [show U*a + 1 = 1 + a*U by rw [Nat.mul_comm]; omega]
  omega

/-! ### From columns to the stabilization index -/

/-- If every column below `h` costs more than `z` and column `h` costs at most `z`, then arbitrarily large
`N = 3^k*a + b` have `K N ≥ h`; with `3^z ≤ 3^E a^3` they also satisfy `3^(star N) ≤ 3^E N^3`. -/
theorem K_of_columns {a b h z E : Nat} (ha : 0 < a) (hz : 3^z ≤ 3^E * a^3)
    (hlow : ∀ j, j < h → z + 1 ≤ F a (3^j*b)) (hup : F a (3^h*b) ≤ z) (X : Nat) :
    ∃ N, X ≤ N ∧ h ≤ K N ∧ 3^(star N) ≤ 3^E * N^3 := by
  obtain ⟨r, hr⟩ := trajectory ha b
  have hcol := hr (r + X) (by omega)
  refine ⟨3^(r+X)*a + b, ?_, ?_, ?_⟩
  · have h1 := le_pow3 (r+X)
    have h2 : 3^(r+X) ≤ 3^(r+X)*a := Nat.le_mul_of_pos_right _ ha
    omega
  · rcases Nat.lt_or_ge (K (3^(r+X)*a + b)) h with hK | hK
    · exfalso
      have e1 := attains (3^(r+X)*a + b)
      have e2 := star_le (3^(r+X)*a + b) h
      have e3 := hcol (K (3^(r+X)*a + b))
      have e4 := hcol h
      have e5 := hlow _ hK
      omega
    · exact hK
  · have e2 := star_le (3^(r+X)*a + b) h
    have e4 := hcol h
    have hs : star (3^(r+X)*a + b) ≤ 3*(r+X) + z := by omega
    apply Nat.le_trans (pm hs)
    rw [Nat.pow_add]
    have h1 := Nat.pow_le_pow_left (show 3^(r+X)*a ≤ 3^(r+X)*a+b by omega) 3
    rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm (r+X) 3] at h1
    calc 3^(3*(r+X)) * 3^z ≤ 3^(3*(r+X)) * (3^E * a^3) := Nat.mul_le_mul_left _ hz
      _ = 3^E * (3^(3*(r+X)) * a^3) := Nat.mul_left_comm _ _ _
      _ ≤ 3^E * (3^(r+X)*a+b)^3 := Nat.mul_le_mul_left _ h1

/-! ### The family -/

/-- T0044 Věta 1 (integer form): for `n, q ≥ 1` and every `X` there is `N ≥ X` with `K N ≥ q*n` and
`3^(star N) ≤ 3^(2q+n+2) N^3`, i.e. `δ_st(N) ≤ 2q+n+2`. -/
theorem quad_family (n q X : Nat) (hn : 1 ≤ n) (hq : 1 ≤ q) :
    ∃ N, X ≤ N ∧ q*n ≤ K N ∧ 3^(star N) ≤ 3^(2*q+n+2) * N^3 := by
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
  refine K_of_columns (b := 3^(ℓ-q*n)*qOnes n + (qOnes n + 1)) (Nat.lt_trans (by decide) ha1) hz
    (fun j hj => ?_) ?_ X
  · have := quad_lower hn hq hℓ2 hj hg
    omega
  · rw [wrap_id n q ℓ (by omega)]
    have := wrap_upper ha1 ha3 (qOnes_pos hn)
    rw [hC, qOnes_s] at this
    rw [hstar]; omega

/-! ### Consequences -/

/-- No linear bound `K ≤ c·δ_st` (integer form: `3^(star N) ≤ 3^D N^3` means `δ_st(N) ≤ D`). -/
theorem not_linear (c X : Nat) : ∃ N D, X ≤ N ∧ 3^(star N) ≤ 3^D * N^3 ∧ c*D < K N := by
  obtain ⟨N, hX, hK, hs⟩ := quad_family (2*(3*c+3)) (3*c+3) X (by omega) (by omega)
  refine ⟨N, 2*(3*c+3) + 2*(3*c+3) + 2, hX, hs, ?_⟩
  have h1 : c*(2*(3*c+3) + 2*(3*c+3) + 2) ≤ c*(6*(3*c+3)) := Nat.mul_le_mul_left _ (by omega)
  have h2 : c*(6*(3*c+3)) = 6*(c*(3*c+3)) := Nat.mul_left_comm _ _ _
  have h3 : (3*c+3)*(2*(3*c+3)) = 2*((3*c+3)*(3*c+3)) := Nat.mul_left_comm _ _ _
  have h4 : (3*c+3)*(3*c+3) = 3*(c*(3*c+3)) + 3*(3*c+3) := by rw [Nat.add_mul, Nat.mul_assoc]
  omega

/-- H-0008 (a) in integer form: every unstable `n ≠ 1` has `K(n) ≤ 2 δ_st(n) − 2`, i.e.
`3^(K n + 2) n^6 ≤ 3^(2 star n)`. -/
def H0008 : Prop := ∀ n, n ≠ 1 → Unstable n → 3^(K n + 2) * n^6 ≤ 3^(2 * star n)

theorem not_H0008 : ¬ H0008 := by
  intro hH
  obtain ⟨N, hX, hK, hs⟩ := quad_family 7 7 2 (by decide) (by decide)
  have hN : 0 < N := by omega
  have hU : Unstable N := by
    refine ⟨hN, ?_⟩
    rcases Nat.lt_or_ge (star N) (C N) with h1 | h1
    · exact h1
    · exfalso
      have h2 : L N 0 = star N := by rw [Lzero]; have := starC N; omega
      have := first h2
      omega
  have h := hH N (by omega) hU
  have h2 : 3^(2 * star N) ≤ 3^46 * N^6 := by
    have := Nat.pow_le_pow_left hs 2
    rw [← Nat.pow_mul, Nat.mul_pow, ← Nat.pow_mul, ← Nat.pow_mul, Nat.mul_comm (star N) 2] at this
    simpa using this
  have h3 : 3^(K N + 2) ≤ 3^46 :=
    Nat.le_of_mul_le_mul_right (Nat.le_trans h h2) (Nat.pow_pos hN)
  have h4 : K N + 2 ≤ 46 := by
    rcases Nat.lt_or_ge 46 (K N + 2) with h5 | h5
    · have := Nat.pow_lt_pow_right (show 1 < 3 by decide) h5; omega
    · exact h5
  omega

end IntegerComplexity.Atlas

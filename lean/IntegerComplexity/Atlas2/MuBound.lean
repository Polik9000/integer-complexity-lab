import IntegerComplexity.Atlas2.Runs
import IntegerComplexity.Atlas.Primes

/-! The μ-refinement of the gap lower bound (T0039 Věta 1, loop task T0042).

* `Path.one_lower` (T0039 Lemma 1a): a score certificate for a coefficient `e ≥ 2` and an offset `1 ≤ x < e` costs at
  least `star e + 1`.
* `MuGe a b M`: every `1 ≤ t < b` with `gcd(3t−1, a) > 1` has digit sum `≥ M` (so `M ≤ μ(a)` of T0039).
* `Path.mu_lower` (T0039 Věta 1): for `a ≥ 2`, `3b = a+1`, `Gap a H` and `MuGe a b M`, every score certificate for
  `(a, b)` costs at least `star a + min (s b) (M+H+2)`; with `γ = H+1` this is `C_*(a) + min(s(b), 1+μ(a)+γ(a))`.
* `muGe_two` (T0039 Lemma 2b, the direction used): if `3^(j+1)−1` is coprime to `a` whenever `3^j < b`, then `MuGe a b 2`.
* `muGe_prime`, `gap_prime`: for prime `a` (`IsPrime` of `Atlas/Primes.lean`) with `3b = a+1`, `MuGe a b M` and `Gap a H`
  hold for every `M` and `H` (so Věta 1 gives `star a + s b`, the bound that `F_prime` of `DipsPrime.lean` already has). -/
namespace IntegerComplexity.Atlas

/-! ### Lemma 1a -/

theorem Path.one_lower {e x z : Nat} (h : Path e x z) : 2 ≤ e → 1 ≤ x → x < e → star e + 1 ≤ z := by
  induction h with
  | stop a =>
    intro _ hx _
    omega
  | @plus a x y z hx p ih =>
    intro he _ hlt
    by_cases hy : y = 0
    · subst hy
      have h1 := p.lower (by omega)
      have h2 := cp hx
      omega
    · have h1 := ih he (by omega) (by omega)
      omega
  | @times u c r y z hu _ _ hy p ih =>
    intro he _ hlt
    have hc : 0 < c := by
      rcases Nat.eq_zero_or_pos c with h0 | h0
      · subst h0; rw [Nat.mul_zero] at he; omega
      · exact h0
    have h3r := pp r
    have huy : u*y ≤ 3^r*u*y := by
      rw [Nat.mul_assoc]; exact Nat.le_mul_of_pos_left _ h3r
    by_cases hu1 : u = 1
    · subst hu1
      rw [Nat.one_mul] at he ⊢
      rw [Nat.one_mul] at huy
      have hyc : y < c := by
        have : 3^r*1*y < c := by simpa using hlt
        omega
      have h1 := ih he hy hyc
      omega
    · have hu2 : 1 < u := by omega
      by_cases hc1 : c = 1
      · subst hc1
        have : u ≤ u*y := Nat.le_mul_of_pos_right _ hy
        rw [Nat.mul_one] at hlt
        omega
      · have hc2 : 2 ≤ c := by omega
        have hyc : y < c := by
          have : u*y < u*c := by omega
          exact Nat.lt_of_mul_lt_mul_left this
        have h1 := ih hc2 hy hyc
        have h2 := star_le u r
        have h4 := star_mul (show 0 < u by omega) hc
        omega

/-! ### Věta 1 (the μ-bound) -/

/-- `M` is a lower bound for `μ(a)` (relative to the offset `b`): every `1 ≤ t < b` with `gcd(3t−1, a) > 1` has `s t ≥ M`. -/
def MuGe (a b M : Nat) : Prop := ∀ t, 1 ≤ t → t < b → 1 < Nat.gcd (3*t-1) a → M ≤ s t

theorem mu_aux {a b M H : Nat} (ha : 2 ≤ a) (hab : 3*b = a+1) (hg : Gap a H) (hm : MuGe a b M) :
    ∀ {a' y z : Nat}, Path a' y z → a' = a → ∀ T w, b = T + 3^w*y →
      star a + min (s b) (M+H+2) ≤ s T + z := by
  intro a' y z h
  induction h with
  | stop a' =>
    intro ha' T w hb
    subst ha'
    have hbT : b = T := by rw [Nat.mul_zero, Nat.add_zero] at hb; exact hb
    rw [hbT]
    have := Nat.min_le_left (s T) (M+H+2)
    omega
  | @plus a' x y z hx p ih =>
    intro ha' T w hb
    have h1 := ih ha' (T + 3^w*x) w (by rw [hb, Nat.mul_add, Nat.add_assoc])
    have h2 : s (T + 3^w*x) ≤ s T + s x := by
      have := sa T (3^w*x)
      rwa [sp] at this
    have h3 := sC hx
    omega
  | @times u c r y z hu h3 hd hy p ih =>
    intro ha' T w hb
    have hblt : b < a := by omega
    have h3w := pp w
    have h3r := pp r
    by_cases hu1 : u = 1
    · subst hu1
      rw [Nat.one_mul] at ha'
      have h1 := ih ha' T (w+r) (by rw [hb, Nat.pow_add, Nat.mul_one, Nat.mul_assoc])
      omega
    · have hu2 : 1 < u := by omega
      -- the subtracted part X = 3^w * (3^r*u*y) is at least u
      have hX : u ≤ 3^w*(3^r*u*y) := by
        have e1 : u ≤ u*y := Nat.le_mul_of_pos_right _ hy
        have e2 : u*y ≤ 3^r*u*y := by rw [Nat.mul_assoc]; exact Nat.le_mul_of_pos_left _ h3r
        have e3 : 3^r*u*y ≤ 3^w*(3^r*u*y) := Nat.le_mul_of_pos_left _ h3w
        omega
      have hc : 0 < c := by
        rcases Nat.eq_zero_or_pos c with h0 | h0
        · subst h0; rw [Nat.mul_zero] at ha'; omega
        · exact h0
      by_cases hc1 : c = 1
      · subst hc1
        rw [Nat.mul_one] at ha'
        omega
      · have hc2 : 2 ≤ c := by omega
        have hyc : y < c := by
          have e2 : u*y ≤ 3^r*u*y := by rw [Nat.mul_assoc]; exact Nat.le_mul_of_pos_left _ h3r
          have e3 : 3^r*u*y ≤ 3^w*(3^r*u*y) := Nat.le_mul_of_pos_left _ h3w
          have : u*y < u*c := by omega
          exact Nat.lt_of_mul_lt_mul_left this
        have h1 := p.one_lower hc2 hy hyc
        have h2 := star_le u r
        have hgap := hg u c hu2 (by omega) ha'.symm
        -- the prefix T
        have hua : u ∣ a := ⟨c, ha'.symm⟩
        have huX : u ∣ 3^w*(3^r*u*y) :=
          Nat.dvd_trans (Nat.dvd_mul_left u (3^r))
            (Nat.dvd_trans (Nat.dvd_mul_right (3^r*u) y) (Nat.dvd_mul_left (3^r*u*y) (3^w)))
        have hTlt : T < b := by omega
        have hT1 : 1 ≤ T := by
          rcases Nat.eq_zero_or_pos T with hT0 | hT0
          · exfalso
            rw [hT0, Nat.zero_add] at hb
            have hub : u ∣ b := by rw [hb]; exact huX
            have hu1' : u ∣ 1 := by
              have e1 : u ∣ 3*b := Nat.dvd_trans hub (Nat.dvd_mul_left b 3)
              rw [hab] at e1
              exact (Nat.dvd_add_right hua).mp e1
            have := Nat.le_of_dvd (by decide) hu1'
            omega
          · exact hT0
        have hsum : (3*T - 1) + 3*(3^w*(3^r*u*y)) = a := by omega
        have hdvd : u ∣ 3*T - 1 := by
          have e1 : u ∣ 3*(3^w*(3^r*u*y)) := Nat.dvd_trans huX (Nat.dvd_mul_left _ 3)
          rw [← hsum] at hua
          exact (Nat.dvd_add_left e1).mp hua
        have hgcd : 1 < Nat.gcd (3*T-1) a := by
          have hpos : 0 < Nat.gcd (3*T-1) a := Nat.gcd_pos_of_pos_right _ (by omega)
          have := Nat.le_of_dvd hpos (Nat.dvd_gcd hdvd hua)
          omega
        have hsT := hm T hT1 hTlt hgcd
        have := Nat.min_le_right (s b) (M+H+2)
        omega

/-- T0039 Věta 1: `F(a,b) ≥ C_*(a) + min(s(b), 1 + μ(a) + γ(a))`, with `M ≤ μ(a)` and `γ(a) = H+1`. -/
theorem Path.mu_lower {a b M H z : Nat} (h : Path a b z) (ha : 2 ≤ a) (hab : 3*b = a+1) (hg : Gap a H)
    (hm : MuGe a b M) : star a + min (s b) (M+H+2) ≤ z := by
  have := mu_aux ha hab hg hm h rfl 0 0 (by simp)
  simpa using this

theorem F_mu_lower {a b M H : Nat} (ha : 2 ≤ a) (hab : 3*b = a+1) (hg : Gap a H) (hm : MuGe a b M) :
    star a + min (s b) (M+H+2) ≤ F a b :=
  (best a b).mu_lower ha hab hg hm

/-! ### Lemma 2b (the direction used) and the prime case -/

theorem s_eq_zero : ∀ n, s n = 0 → n = 0 := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro h
    by_cases hn : n = 0
    · exact hn
    rw [digit] at h
    have h1 : n/3 = 0 := ih (n/3) (by omega) (by omega)
    omega

theorem s_eq_one : ∀ n, s n = 1 → ∃ j, n = 3^j := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro h
    have hd := digit n
    by_cases hm : n % 3 = 0
    · have h1 : s (n/3) = 1 := by omega
      have hn : n ≠ 0 := by
        intro h0; subst h0; simp at h
      obtain ⟨j, hj⟩ := ih (n/3) (by omega) h1
      exact ⟨j+1, by rw [Nat.pow_succ]; omega⟩
    · have h1 : s (n/3) = 0 := by omega
      have h2 := s_eq_zero (n/3) h1
      exact ⟨0, by omega⟩

/-- T0039 Lemma 2b, sufficient direction: if `3^(j+1) − 1` is coprime to `a` whenever `3^j < b`, then `μ(a) ≥ 2`. -/
theorem muGe_two {a b : Nat} (hcop : ∀ j, 3^j < b → Nat.Coprime (3^(j+1) - 1) a) : MuGe a b 2 := by
  intro t ht htb hg
  rcases Nat.lt_or_ge (s t) 2 with hlt | hge
  case inr => exact hge
  exfalso
  have hs : s t ≤ 1 := by omega
  have hs1 : s t = 1 := by
    rcases Nat.eq_zero_or_pos (s t) with h0 | h0
    · have := s_eq_zero t h0; omega
    · omega
  obtain ⟨j, rfl⟩ := s_eq_one t hs1
  have hc := hcop j htb
  rw [show 3*3^j = 3^(j+1) by rw [Nat.pow_succ, Nat.mul_comm]] at hg
  rw [Nat.Coprime] at hc
  omega

/-- For prime `a` with `3b = a+1`, no `1 ≤ t < b` has `gcd(3t−1, a) > 1`, so `μ(a) = ∞`. -/
theorem muGe_prime {a b : Nat} (hp : IsPrime a) (hab : 3*b = a+1) (M : Nat) : MuGe a b M := by
  intro t ht htb hg
  exfalso
  have hga : Nat.gcd (3*t-1) a ∣ a := Nat.gcd_dvd_right _ _
  rcases hp.2 _ hga with h1 | h1
  · omega
  · have hd : a ∣ 3*t-1 := h1 ▸ Nat.gcd_dvd_left _ _
    have := Nat.le_of_dvd (by omega) hd
    omega

theorem gap_prime {a : Nat} (hp : IsPrime a) (H : Nat) : Gap a H := by
  intro d f hd hf hdf
  exfalso
  have : d ∣ a := ⟨f, hdf⟩
  rcases hp.2 _ this with h | h
  · omega
  · rw [← h] at hdf
    have : d*2 ≤ d*f := Nat.mul_le_mul_left d hf
    omega

end IntegerComplexity.Atlas

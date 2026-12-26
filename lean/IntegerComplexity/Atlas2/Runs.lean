import IntegerComplexity.Atlas2.SuperCount

/-! Long runs of unstable and of stable numbers (T0030).

* `Path.gap_lower`: for a coefficient with a gap `H` and an offset below it, every score certificate
  pays `min (s y) (H+1)` on top of `star a` (T0030 Lemma 4).
* `unstable_runs`: for every `L` there are arbitrarily large `N` with `N, …, N+L-1` all unstable.
* `stable_runs`: for every `L` there are arbitrarily large `N` with `N, …, N+L-1` all stable.

Hence neither the unstable nor the stable numbers have bounded gaps (both sets contain arbitrarily long
intervals). The statements are `UnstableRuns` and `StableRuns` below. -/
namespace IntegerComplexity.Atlas

/-- `n` is stable: `‖3^j n‖ = ‖n‖ + 3j` for all `j`, i.e. `‖n‖_st = ‖n‖`. -/
def Stable (n : Nat) : Prop := 0 < n ∧ star n = C n

/-- For every `L`, arbitrarily far out there are `L` consecutive unstable numbers. -/
def UnstableRuns : Prop := ∀ L X₀ : Nat, ∃ N, X₀ ≤ N ∧ ∀ i, i < L → Unstable (N+i)

/-- For every `L`, arbitrarily far out there are `L` consecutive stable numbers. -/
def StableRuns : Prop := ∀ L X₀ : Nat, ∃ N, X₀ ≤ N ∧ ∀ i, i < L → Stable (N+i)

/-! ### Lemma 4: the gap lower bound for score certificates -/

theorem Path.gap_lower {a y z H : Nat} (h : Path a y z) (ha : 0 < a) :
    Gap a H → y < a → star a + min (s y) (H+1) ≤ z := by
  induction h with
  | stop a =>
    intro _ _
    rw [sz, Nat.zero_min, Nat.add_zero]
    exact Nat.le_refl _
  | @plus a x y z hx p ih =>
    intro hg hy
    have h1 := ih ha hg (by omega)
    have h2 := sC hx
    have h3 := sa x y
    have h4 : min (s (x+y)) (H+1) ≤ s x + min (s y) (H+1) := by
      rcases Nat.le_total (s y) (H+1) with e | e
      · rw [Nat.min_eq_left e]; exact Nat.le_trans (Nat.min_le_left _ _) h3
      · rw [Nat.min_eq_right e]; exact Nat.le_trans (Nat.min_le_right _ _) (Nat.le_add_left _ _)
    omega
  | @times u c r y z hu _ _ hy p ih =>
    intro hg hlt
    have hc : 0 < c := Nat.pos_of_mul_pos_left ha
    have h3r := pp r
    by_cases hu1 : u = 1
    · subst hu1
      rw [Nat.one_mul] at hg ha ⊢
      rw [Nat.mul_one] at hlt ⊢
      have hyc : y < c := by
        have : y ≤ 3^r*y := Nat.le_mul_of_pos_left y h3r
        omega
      have h2 := ih hc hg hyc
      rw [sp]
      omega
    · have hu2 : 1 < u := by omega
      by_cases hc1 : c = 1
      · subst hc1
        have : u ≤ 3^r*u*y := by
          have e1 : u ≤ 3^r*u := Nat.le_mul_of_pos_left u h3r
          have e2 : 3^r*u ≤ 3^r*u*y := Nat.le_mul_of_pos_right _ hy
          omega
        rw [Nat.mul_one] at hlt
        omega
      · have hc2 : 1 < c := by omega
        have hgap := hg u c hu2 hc2 rfl
        have h1 := star_le u r
        have h2 := p.lower hc
        have := Nat.min_le_right (s (3^r*u*y)) (H+1)
        omega

/-! ### Small digit facts -/

theorem s_le_len3 : ∀ n, s n ≤ 2 * len3 n := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hn : n = 0
    · subst hn; simp
    rw [digit n, len3_pos (by omega)]
    have := ih (n/3) (by omega)
    omega

theorem U_lt : ∀ R, U R < 3^R := by
  intro R
  induction R with
  | zero => simp [U]
  | succ R ih => rw [U, Nat.pow_succ]; omega

theorem U_pos (R : Nat) : 0 < U (R+1) := by rw [U]; omega

/-! ### Stable runs: `3^k + b` is stable for `1 ≤ b ≤ L` once `k` is large -/

theorem stable_pow_add {b D k : Nat} (hD : s b ≤ D)
    (hk : (3^(D+4))^13 + 2*len3 b + 1 ≤ k) : Stable (3^k*1+b) := by
  have hN : 0 < 3^k*1+b := aff_pos (by decide) k b
  have h9 := nine13 D
  have hDp : 3^(star 1 + s b) ≤ 3^D * 1^3 := by
    rw [star_one, Nat.zero_add, Nat.one_pow, Nat.mul_one]; exact pm hD
  have hup := pure_upper (by decide) hDp (show len3 b + (3^(D+2))^13 ≤ k by
    have := pow13_mono (show D+2 ≤ D+4 by omega); omega)
  have hdl := defect_upper hDp hup
  have htr := trajectory_explicit D b 1 k (by decide) (by rw [len3_one]; exact hk) hdl
  refine ⟨hN, ?_⟩
  have e : ∀ j, L (3^k*1+b) j = 3*k + s b := by
    intro j; rw [htr j, F_one, sp]
  have h1 := tail hN (Nat.le_refl (K (3^k*1+b)))
  have h2 := e 0
  rw [Lzero] at h2
  rw [← h1, e]
  omega

theorem stable_runs : StableRuns := by
  intro L X₀
  obtain ⟨D, hD⟩ : ∃ D, D = 2 * len3 L := ⟨_, rfl⟩
  obtain ⟨k, hk⟩ : ∃ k, k = (3^(D+4))^13 + 2*len3 L + 1 + X₀ := ⟨_, rfl⟩
  refine ⟨3^k*1+1, ?_, ?_⟩
  · have : k < 3^k := Nat.lt_pow_self (by decide)
    omega
  · intro i hi
    have hb : 0 < i+1 := by omega
    have hl : len3 (i+1) ≤ len3 L := len3_mono (by omega)
    have hs := s_le_len3 (i+1)
    have := stable_pow_add (b := i+1) (D := D) (k := k) (by omega) (by omega)
    rwa [show 3^k*1+(i+1) = 3^k*1+1+i by omega] at this

/-! ### Unstable runs -/

/-- The run construction: `b = 3^(l-1) + 3^E·U R`, `a = 3b - 1 = 3^l + c`, `c = 3^(E+1)·U R - 1`. -/
theorem run_info {E R l : Nat} (hR : 0 < R) (hl : E + R + 1 ≤ l) :
    let c := 3^(E+1) * U R - 1
    let b := 3^(l-1) + 3^E * U R
    ¬3 ∣ c ∧ 3*b = 3^l + c + 1 ∧ 0 < c ∧ (∀ i, i < 3^E → R ≤ s (b+i)) := by
  intro c b
  obtain ⟨R', rfl⟩ : ∃ R', R = R'+1 := ⟨R-1, by omega⟩
  have hU := U_pos R'
  have hUlt := U_lt (R'+1)
  have h3 : 3^(E+1) = 3*3^E := by rw [Nat.pow_succ, Nat.mul_comm]
  have hpos : 1 ≤ 3^(E+1) * U (R'+1) := Nat.mul_pos (pp _) hU
  have hl1 : 3^l = 3*3^(l-1) := by
    have e : 3^(l-1+1) = 3^(l-1)*3 := Nat.pow_succ 3 (l-1)
    rw [show l-1+1 = l by omega] at e
    rw [e, Nat.mul_comm]
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro hd
    have : 3 ∣ 3^(E+1) * U (R'+1) := by rw [h3, Nat.mul_assoc]; exact Nat.dvd_mul_right _ _
    have e : 3^(E+1) * U (R'+1) = c + 1 := by omega
    rw [e] at this
    omega
  · have e : 3 * (3^E * U (R'+1)) = 3^(E+1) * U (R'+1) := by rw [h3, Nat.mul_assoc]
    show 3*(3^(l-1) + 3^E * U (R'+1)) = 3^l + (3^(E+1) * U (R'+1) - 1) + 1
    rw [Nat.mul_add, e, hl1]
    omega
  · have : 3 ≤ 3^(E+1) * U (R'+1) := by
      have := Nat.mul_le_mul_right (U (R'+1)) (pm (show 1 ≤ E+1 by omega))
      rw [Nat.pow_one] at this; omega
    omega
  · intro i hi
    have hy : 3^E * U (R'+1) + i < 3^(l-1) := by
      have e1 : 3^E * U (R'+1) + i < 3^E * (U (R'+1) + 1) := by rw [Nat.mul_add, Nat.mul_one]; omega
      have e2 : 3^E * (U (R'+1) + 1) ≤ 3^E * 3^(R'+1) := Nat.mul_le_mul_left _ (by omega)
      have e3 : 3^E * 3^(R'+1) ≤ 3^(l-1) := by rw [← Nat.pow_add]; exact pm (by omega)
      omega
    have hb1 := blocks (k := l-1) 1 hy
    have hb2 := blocks (k := E) (U (R'+1)) hi
    rw [Nat.mul_one] at hb1
    show R'+1 ≤ s (3^(l-1) + 3^E * U (R'+1) + i)
    rw [Nat.add_assoc, hb1, hb2, Uweight]
    omega

theorem unstable_runs : UnstableRuns := by
  intro L X₀
  -- R pays for C(3i+1) + 3 ≤ 3L + 4 at every offset i < L
  obtain ⟨R, hR⟩ : ∃ R, R = 3*L + 4 := ⟨_, rfl⟩
  obtain ⟨E, hE⟩ : ∃ E, E = L := ⟨_, rfl⟩
  have hEL : L < 3^E := hE ▸ Nat.lt_pow_self (by decide)
  obtain ⟨c, hc⟩ : ∃ c, c = 3^(E+1) * U R - 1 := ⟨_, rfl⟩
  obtain ⟨l, hl⟩ : ∃ l, l = 2*(3^(s c+(R-1)+4))^13 + 2*len3 c + 1 + E + R + 1 := ⟨_, rfl⟩
  obtain ⟨hc3, hab, hc0, hsb⟩ := run_info (E := E) (R := R) (l := l) (by omega) (by omega)
  rw [← hc] at hc3 hab hc0
  obtain ⟨a, ha⟩ : ∃ a, a = 3^l + c := ⟨_, rfl⟩
  obtain ⟨b, hb⟩ : ∃ b, b = 3^(l-1) + 3^E * U R := ⟨_, rfl⟩
  rw [← hb] at hab hsb
  rw [← ha] at hab
  have hseed := seed_explicit c (R-1) hc3 l (by omega)
  rw [← ha] at hseed
  obtain ⟨hgap, hLa⟩ := hseed
  have ha0 : 0 < a := by omega
  have hCa : C a = 3*l + s c := by have := hLa 0; rwa [Lzero] at this
  have hsa : star a = 3*l + s c := by
    have := tail ha0 (Nat.le_refl (K a)); rw [hLa] at this; exact this.symm
  have hal : 3^l ≤ a := by omega
  have hba : ∀ i, i < L → b + i < a := by
    intro i hi
    have h1 : 3^(E+1) ≤ 3^l := pm (by omega)
    have h2 : 3^(E+1) = 3*3^E := by rw [Nat.pow_succ, Nat.mul_comm]
    omega
  -- uniform defect level and onset
  obtain ⟨D, hD⟩ : ∃ D, D = s c + 3*L + 3 := ⟨_, rfl⟩
  obtain ⟨k, hk⟩ : ∃ k, k = (3^(D+4))^13 + 2*len3 (b+L) + len3 a + X₀ := ⟨_, rfl⟩
  refine ⟨3^k*a+b, ?_, ?_⟩
  · have h1 : k < 3^k := Nat.lt_pow_self (by decide)
    have h2 : 3^k ≤ 3^k*a := Nat.le_mul_of_pos_right _ ha0
    omega
  intro i hi
  have hN : 0 < 3^k*a+b+i := by have := aff_pos ha0 k b; omega
  refine ⟨hN, ?_⟩
  -- upper bound for 3N: 3N = a(3^(k+1)+1) + (3i+1)
  have e3 : 3*(3^k*a+b+i) = a*(3^(k+1)*1+1) + (3*i+1) := by
    have h1 : a*(3^(k+1)*1+1) = 3*(3^k*a) + a := by
      rw [Nat.mul_one, Nat.mul_add, Nat.mul_one, Nat.pow_succ, Nat.mul_comm a,
        Nat.mul_comm (3^k) 3, Nat.mul_assoc]
    rw [h1]; omega
  have hc31 := aff_cost (a := 1) (by decide) (k+1) 1
  rw [one] at hc31
  have hup : C (3*(3^k*a+b+i)) ≤ C a + (3*(k+1)+2) + C (3*i+1) := by
    rw [e3]
    have := ca (Nat.mul_pos ha0 (aff_pos (a := 1) (by decide) (k+1) 1)) (show 0 < 3*i+1 by omega)
    have := cm ha0 (aff_pos (a := 1) (by decide) (k+1) 1)
    omega
  have hci : C (3*i+1) ≤ 3*L + 1 := by have := cu (show 0 < 3*i+1 by omega); omega
  have hstar : star (3^k*a+b+i) ≤ C (3*(3^k*a+b+i)) - 3 := by
    have h1 := star_le (3^k*a+b+i) 1
    have h2 := price hN 1
    rw [Nat.pow_one] at h2
    omega
  apply Nat.lt_of_le_of_lt hstar
  apply Nat.lt_of_not_ge
  intro hge
  -- then C N ≤ 3k + (C a + 2 + C(3i+1)), so the defect is at most D
  have hCN : C (3^k*a+(b+i)) ≤ 3*k + (C a + 2 + C (3*i+1)) := by
    rw [← Nat.add_assoc]; omega
  have hDa : 3^(C a + 2 + C (3*i+1)) ≤ 3^D * a^3 := by
    rw [hCa]
    have e : 3*l + s c + 2 + C (3*i+1) ≤ D + 3*l := by omega
    calc 3^(3*l + s c + 2 + C (3*i+1)) ≤ 3^(D + 3*l) := pm e
      _ = 3^D * (3^l)^3 := by rw [Nat.pow_add, ← Nat.pow_mul, Nat.mul_comm l 3]
      _ ≤ 3^D * a^3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hal 3)
  have hdl := defect_upper hDa hCN
  have hlen : len3 (b+i) ≤ len3 (b+L) := len3_mono (by omega)
  have haff := affine_explicit D (b+i) a k ha0 (by omega) hdl
  have hF := (best a (b+i)).gap_lower ha0 hgap (hba i hi)
  have hs := hsb i (by omega)
  have hmin : min (s (b+i)) (R-1+1) = R := by
    rw [show R-1+1 = R by omega]; exact Nat.min_eq_right hs
  rw [hmin, hsa] at hF
  rw [← Nat.add_assoc] at haff
  omega

/-! ### Runs inside every arithmetic progression (T0033) -/

/-- A run of `q*L` consecutive integers contains `L` consecutive terms of every progression `ρ + qℕ`. -/
theorem run_progression {P : Nat → Prop} (q ρ L N : Nat) (hq : 0 < q)
    (h : ∀ i, i < q*L + q → P (N+i)) :
    ∃ M, N ≤ M ∧ M % q = ρ % q ∧ ∀ i, i < L → P (M + q*i) := by
  obtain ⟨d, hd⟩ : ∃ d, d = (ρ % q + q - N % q) % q := ⟨_, rfl⟩
  have hdq : d < q := by rw [hd]; exact Nat.mod_lt _ hq
  refine ⟨N + d, by omega, ?_, ?_⟩
  · rw [hd, Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
    have h1 := Nat.mod_lt ρ hq
    have h2 := Nat.mod_lt N hq
    have e : N % q + (ρ % q + q - N % q) = ρ % q + q := by omega
    have e2 : N = N % q + q * (N / q) := (Nat.mod_add_div N q).symm
    rw [show N + (ρ % q + q - N % q) = q * (N / q) + (ρ % q + q) by omega]
    rw [Nat.mul_add_mod, Nat.add_mod_right, Nat.mod_mod]
  · intro i hi
    have := h (d + q*i) (by
      have : q*i + q ≤ q*L := by
        have := Nat.mul_le_mul_left q (show i+1 ≤ L by omega)
        rw [Nat.mul_add, Nat.mul_one] at this; exact this
      omega)
    rwa [← Nat.add_assoc] at this

/-- For every progression `ρ + qℕ` and every `L`: arbitrarily far out, `L` consecutive terms are unstable. -/
theorem unstable_runs_progression (q ρ L X₀ : Nat) (hq : 0 < q) :
    ∃ M, X₀ ≤ M ∧ M % q = ρ % q ∧ ∀ i, i < L → Unstable (M + q*i) := by
  obtain ⟨N, hN, h⟩ := unstable_runs (q*L + q) X₀
  obtain ⟨M, hM, hr, h2⟩ := run_progression q ρ L N hq h
  exact ⟨M, by omega, hr, h2⟩

/-- For every progression `ρ + qℕ` and every `L`: arbitrarily far out, `L` consecutive terms are stable. -/
theorem stable_runs_progression (q ρ L X₀ : Nat) (hq : 0 < q) :
    ∃ M, X₀ ≤ M ∧ M % q = ρ % q ∧ ∀ i, i < L → Stable (M + q*i) := by
  obtain ⟨N, hN, h⟩ := stable_runs (q*L + q) X₀
  obtain ⟨M, hM, hr, h2⟩ := run_progression q ρ L N hq h
  exact ⟨M, by omega, hr, h2⟩

end IntegerComplexity.Atlas

import IntegerComplexity.Atlas2.Dichotomy
import IntegerComplexity.Atlas2.ShiftPrime

/-!
# Atlas II, loop T0055: T0052 Tvrzení 1 (first inequality) and T0053 Věta 1 (counting form)

* `barrier_family` (T0052 Tvrzení 1, first inequality, integer form). For a prime `a` with `3^h·A = a + 1` (`h ≥ 1`) and
  `3^(C a + 2) < 3^(s A)·a^3` (that is `δ(a) + 2 < s(A)`, equivalently `s(A) ≥ ⌊δ(a)⌋ + 3`), arbitrarily large `N` have
  `K N ≥ h` and `3^(star N)·a^3 < 3^(C a + 2)·N^3` (`δ_st(N) < δ(a) + 2`). Hence `h ≤ K_max(δ(a) + 2)`.
  This is `shift_family` with `γ(a) = ∞` for primes (`gap_prime`) and `Δ(a) ≤ δ(a)` (`cube_L`).
* `unstable_of_margin` (T0053 Lemma E = R-0350): for `a ≡ 2 (mod 3)`, `b = (a+1)/3`, the margin
  `C(a 3^k + b) ≥ 3k + C(a) + 3` makes `a 3^k + b` unstable.
* `nval_inj`: the numbers `N_a = a 3^(k_a) + (a+1)/3` are pairwise distinct when `3 ∤ a` and `a < 3^(k_a)`.
* `dichotomy_count` (T0053 Věta 1, counting form): for a duplicate-free list of heads `a ≡ 2 (mod 3)`, if every head is
  unstable or satisfies the margin (L1*) at `k_a` (with `a < 3^(k_a)` for the stable ones), then there is a
  duplicate-free list of unstable numbers, each a head or some `N_a`, at least half as long as the list of heads.
* `dichotomy_count_Q`: the same with an abstract hypothesis `Q a k` ("(Q)(a;2,T_a) and the conditions of Věta 1") and the
  implication `Q → (L1*)` for stable heads as an assumption. That implication is T0047 Věta 6′, which is not formalized.
-/

namespace IntegerComplexity.Atlas

/-! ### T0052 Tvrzení 1, first inequality -/

theorem cube_star {a : Nat} (ha : 0 < a) : a^3 ≤ 3^(star a) := by
  have h := cube_L (r := K a) ha
  rwa [attains] at h

/-- T0052 Tvrzení 1 (first inequality, integer form): `h ≤ K_max(δ(a) + 2)` for primes `a ≡ −1 (mod 3^h)` with
`s((a+1)/3^h) ≥ ⌊δ(a)⌋ + 3`, stated as the existence of arbitrarily large witnesses. -/
theorem barrier_family {a A h : Nat} (hp : IsPrime a) (hh : 1 ≤ h) (hA : 3^h * A = a + 1)
    (hs : 3^(C a + 2) < 3^(s A) * a^3) (X : Nat) :
    ∃ N, X ≤ N ∧ h ≤ K N ∧ 3^(star N) * a^3 < 3^(C a + 2) * N^3 := by
  have ha : 1 < a := hp.1
  have hcube := cube_star (show 0 < a by omega)
  have hlt : 3^(C a + 2) < 3^(s A + star a) :=
    calc 3^(C a + 2) < 3^(s A) * a^3 := hs
      _ ≤ 3^(s A) * 3^(star a) := Nat.mul_le_mul_left _ hcube
      _ = 3^(s A + star a) := (Nat.pow_add 3 (s A) (star a)).symm
  have hexp : C a + 2 < s A + star a := (Nat.pow_lt_pow_iff_right (by decide)).mp hlt
  have hmin : min (s A) (s A + 1) = s A := Nat.min_eq_left (by omega)
  have hcond : C a + 2 < star a + min (s A) (s A + 1) := by rw [hmin]; omega
  exact shift_family ha hh hA (gap_prime hp (s A)) hcond X

/-! ### T0053 Lemma E and the distinctness of the numbers `N_a` -/

/-- T0053 Lemma E (= R-0350): the margin (L1*) gives instability, for every `a ≡ 2 (mod 3)`. -/
theorem unstable_of_margin {a k : Nat} (ha : 2 ≤ a) (h3 : a % 3 = 2)
    (h : 3*k + C a + 3 ≤ C (3^k * a + (a+1)/3)) : Unstable (3^k * a + (a+1)/3) := by
  have hb : 3 * ((a+1)/3) = a + 1 := by omega
  have hN : 0 < 3^k * a + (a+1)/3 := by
    have := Nat.mul_le_mul (pp k) (show 1 ≤ a by omega); omega
  refine ⟨hN, ?_⟩
  have e : 3 * (3^k * a + (a+1)/3) = a * (3^(k+1) + 1) + 1 := by
    rw [Nat.mul_add, hb, Nat.mul_add, Nat.mul_one, Nat.pow_succ]
    have : 3 * (3^k * a) = a * (3^k * 3) := by
      rw [Nat.mul_comm (3^k) 3, Nat.mul_comm a, Nat.mul_assoc]
    omega
  have hp : 0 < 3^(k+1) + 1 := Nat.succ_pos _
  have h1 := ca (Nat.mul_pos (show 0 < a by omega) hp) (show 0 < 1 by decide)
  have h2 := cm (show 0 < a by omega) hp
  have h4 := pow_add_one_cost k
  rw [one] at h1
  have h5 := star_le (3^k * a + (a+1)/3) 1
  have h6 := price hN 1
  rw [Nat.pow_one, e] at h6
  omega

/-- The numbers `N_a = a 3^(k_a) + (a+1)/3` are pairwise distinct for `3 ∤ a` and `a < 3^(k_a)`. -/
theorem nval_inj {a a' k k' : Nat} (ha : 2 ≤ a) (ha' : 2 ≤ a') (h3 : a % 3 ≠ 0) (h3' : a' % 3 ≠ 0)
    (hk : a < 3^k) (hk' : a' < 3^k')
    (he : 3^k * a + (a+1)/3 = 3^k' * a' + (a'+1)/3) : a = a' := by
  have hb : (a+1)/3 < a := by omega
  have hb' : (a'+1)/3 < a' := by omega
  -- the case `k < k'` (the case `k' < k` is symmetric)
  have key : ∀ {a a' k k' : Nat}, 2 ≤ a → 2 ≤ a' → a % 3 ≠ 0 → a < 3^k → k < k' →
      3^k * a + (a+1)/3 = 3^k' * a' + (a'+1)/3 → False := by
    intro a a' k k' ha ha' h3 hk hkk he
    obtain ⟨m, rfl⟩ : ∃ m, k' = k + (m+1) := ⟨k' - k - 1, by omega⟩
    have hb : (a+1)/3 < a := by omega
    have hb' : (a'+1)/3 < a' := by omega
    -- `a' 3^(m+1) ≤ a`, so `a' < 3^k`
    have hpow : 3^(k + (m+1)) = 3^k * 3^(m+1) := Nat.pow_add 3 k (m+1)
    have h1 : 3^k * (a' * 3^(m+1)) < 3^k * (a + 1) := by
      have : 3^k * (a' * 3^(m+1)) = 3^(k+(m+1)) * a' := by rw [hpow]; ac_rfl
      rw [this, Nat.mul_add, Nat.mul_one]; omega
    have h2 : a' * 3^(m+1) < a + 1 := Nat.lt_of_mul_lt_mul_left h1
    have h3m : 3 ≤ 3^(m+1) := by
      have := Nat.pow_le_pow_right (show 0 < 3 by decide) (show 1 ≤ m+1 by omega); simpa using this
    have h4 : a' * 3 ≤ a' * 3^(m+1) := Nat.mul_le_mul_left _ h3m
    have hlt' : (a'+1)/3 < 3^k := by omega
    have hlt : (a+1)/3 < 3^k := by omega
    -- reduce modulo `3^k`
    have m1 : (3^k * a + (a+1)/3) % 3^k = (a+1)/3 := by
      rw [Nat.mul_add_mod]; exact Nat.mod_eq_of_lt hlt
    have m2 : (3^(k+(m+1)) * a' + (a'+1)/3) % 3^k = (a'+1)/3 := by
      rw [hpow, Nat.mul_assoc, Nat.mul_add_mod]; exact Nat.mod_eq_of_lt hlt'
    have hbb : (a+1)/3 = (a'+1)/3 := by rw [← m1, ← m2, he]
    rw [hbb, Nat.add_right_cancel_iff, hpow, Nat.mul_assoc] at he
    have he2 := Nat.eq_of_mul_eq_mul_left (pp k) he
    rw [he2, Nat.pow_succ] at h3
    rw [show 3^m * 3 * a' = 3 * (3^m * a') by ac_rfl] at h3
    simp at h3
  rcases Nat.lt_trichotomy k k' with hkk | hkk | hkk
  · exact (key ha ha' h3 hk hkk he).elim
  · subst hkk
    -- same exponent: `(a - a') 3^k = b' - b` with `|b' - b| < 3^k`
    rcases Nat.lt_trichotomy a a' with h | h | h
    · exfalso
      have : 3^k * a + 3^k ≤ 3^k * a' := by
        have := Nat.mul_le_mul_left (3^k) (show a + 1 ≤ a' by omega); rwa [Nat.mul_add, Nat.mul_one] at this
      omega
    · exact h
    · exfalso
      have : 3^k * a' + 3^k ≤ 3^k * a := by
        have := Nat.mul_le_mul_left (3^k) (show a' + 1 ≤ a by omega); rwa [Nat.mul_add, Nat.mul_one] at this
      omega
  · exact (key ha' ha h3' hk' hkk he.symm).elim

/-! ### T0053 Věta 1, counting form -/

open Classical in
/-- T0053 Věta 1 (counting form): unstable heads count directly; stable heads with (L1*) give distinct unstable `N_a`.
At least half as many distinct unstable numbers as heads, each a head or some `N_a`. -/
theorem dichotomy_count {heads : List Nat} {k : Nat → Nat} (hnd : heads.Nodup)
    (h2 : ∀ a ∈ heads, 2 ≤ a ∧ a % 3 = 2)
    (hk : ∀ a ∈ heads, ¬ Unstable a → a < 3^(k a))
    (hgood : ∀ a ∈ heads, Unstable a ∨ 3 * k a + C a + 3 ≤ C (3^(k a) * a + (a+1)/3)) :
    ∃ lst : List Nat, lst.Nodup ∧ heads.length ≤ 2 * lst.length ∧
      ∀ n ∈ lst, Unstable n ∧ (n ∈ heads ∨ ∃ a ∈ heads, n = 3^(k a) * a + (a+1)/3) := by
  let hU := heads.filter (fun a => decide (Unstable a))
  let hS := heads.filter (fun a => !decide (Unstable a))
  let lS := hS.map (fun a => 3^(k a) * a + (a+1)/3)
  have hmemS : ∀ a ∈ hS, a ∈ heads ∧ ¬ Unstable a := by
    intro a ha
    have h := List.mem_filter.mp ha
    exact ⟨h.1, by simpa using h.2⟩
  have hUnd : hU.Nodup := hnd.sublist List.filter_sublist
  have hSnd : lS.Nodup := by
    unfold lS List.Nodup
    apply List.pairwise_map.mpr
    refine List.Pairwise.imp_of_mem ?_ (hnd.sublist List.filter_sublist)
    intro a a' ha ha' hne he
    obtain ⟨ha1, ha2⟩ := hmemS a ha
    obtain ⟨ha1', ha2'⟩ := hmemS a' ha'
    have e1 := h2 a ha1
    have e2 := h2 a' ha1'
    exact hne (nval_inj e1.1 e2.1 (by omega) (by omega) (hk a ha1 ha2) (hk a' ha1' ha2') he)
  have hUmem : ∀ n ∈ hU, Unstable n ∧ (n ∈ heads ∨ ∃ a ∈ heads, n = 3^(k a) * a + (a+1)/3) := by
    intro n hn
    have h := List.mem_filter.mp hn
    exact ⟨by simpa using h.2, Or.inl h.1⟩
  have hSmem : ∀ n ∈ lS, Unstable n ∧ (n ∈ heads ∨ ∃ a ∈ heads, n = 3^(k a) * a + (a+1)/3) := by
    intro n hn
    obtain ⟨a, ha, rfl⟩ := List.mem_map.mp hn
    obtain ⟨ha1, ha2⟩ := hmemS a ha
    have e1 := h2 a ha1
    rcases hgood a ha1 with h | h
    · exact absurd h ha2
    · exact ⟨unstable_of_margin e1.1 e1.2 h, Or.inr ⟨a, ha1, rfl⟩⟩
  have hsplit : heads.length = hS.length + hU.length := by
    have := length_filter_split (fun _ : Nat => true) (fun a => decide (Unstable a)) heads
    have e : heads.filter (fun _ : Nat => true) = heads := List.filter_eq_self.mpr (fun _ _ => rfl)
    rw [e] at this
    simpa [hS, hU] using this
  have hSlen : lS.length = hS.length := by unfold lS; rw [List.length_map]
  by_cases hc : hU.length ≤ lS.length
  · exact ⟨lS, hSnd, by omega, hSmem⟩
  · exact ⟨hU, hUnd, by omega, hUmem⟩

/-- T0053 Věta 1 with (Q) as an abstract hypothesis: `Q a (k a)` stands for "(Q)(a;2,T_a) and the remaining conditions of
Věta 1 at the point `k_a`"; `hV6` (T0047 Věta 6′, on paper) turns it into (L1*) for stable heads. -/
theorem dichotomy_count_Q {heads : List Nat} {k : Nat → Nat} (Q : Nat → Nat → Prop) (hnd : heads.Nodup)
    (h2 : ∀ a ∈ heads, 2 ≤ a ∧ a % 3 = 2)
    (hk : ∀ a ∈ heads, ¬ Unstable a → a < 3^(k a))
    (hV6 : ∀ a ∈ heads, ¬ Unstable a → Q a (k a) → 3 * k a + C a + 3 ≤ C (3^(k a) * a + (a+1)/3))
    (hQ : ∀ a ∈ heads, Unstable a ∨ Q a (k a)) :
    ∃ lst : List Nat, lst.Nodup ∧ heads.length ≤ 2 * lst.length ∧
      ∀ n ∈ lst, Unstable n ∧ (n ∈ heads ∨ ∃ a ∈ heads, n = 3^(k a) * a + (a+1)/3) := by
  refine dichotomy_count hnd h2 hk (fun a ha => ?_)
  by_cases hu : Unstable a
  · exact Or.inl hu
  · rcases hQ a ha with h | h
    · exact absurd h hu
    · exact Or.inr (hV6 a ha hu h)

end IntegerComplexity.Atlas

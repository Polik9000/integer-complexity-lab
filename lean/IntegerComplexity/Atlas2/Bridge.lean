import IntegerComplexity.Atlas2.MuBound

/-! Bridges over a zero block (T0041, Lemma 1 (b) and Lemma 2).

A number with a zero block is `Z = H * 3^(α+W) + L` with `L < 3^α`: its digits on positions `[α, α+W)` vanish.

* `sum_bridge` (Lemma 1 (b)): if `Z = x + y` with `L < x`, then `2(α+W) ≤ s y + 2 len3 x`.
* `prod_inherit` (Lemma 2 (a)): if `Z = u*y` and `u ∣ H`, then `u ∣ L` and `y = (H/u)*3^(α+W) + L/u` (the block is inherited).
* `prod_block` (Lemma 2 (b), exact form): if `Z = u*y`, `3 ∤ u` and `u ∤ H`, then the block digits
  `Y = (y mod 3^(α+W)) / 3^α` of `y` satisfy `e + u*Y = 3^W*(H mod u)` for some `0 < e < u`.
* `prod_bridge` (Lemma 2 (b), digit form): then `2W ≤ s u * s Y + 2k` whenever `u ≤ 3^k`, and `s Y ≤ s y` (`s_block_le`).
* `path_or_bridge` (Věta 4, structural form without thresholds): either `C Z ≥ 3(α+W) + z` for some `Path H L z`, or some
  `Z' ≤ Z` with defect at most that of `Z` (`DefectLe`) is a `SumBridge` or a `ProdBridge` (nodes (S) and (P)).
* `F_of_no_bridge`: without bridges, `C N ≥ 3(α+W) + F(H,L)`.
* `F_of_digit_bounds` (Důsledek 5): if all `n` with defect `≤ D` have `s n ≤ S` and all pairs with joint defect `≤ D` have
  `s x * s y ≤ S₂`, then `W ≥ S₂ + S + D + α + len3 H + 5` gives `C N ≥ 3(α+W) + F(H,L)`. `F_of_digit_bound`: uniform form
  with `S₂ = S²`. The digit-sum bounds (Věta W, R-0356) are hypotheses. -/
namespace IntegerComplexity.Atlas

/-- Lemma 1 (b) of T0041: a sum that does not inherit the block carries a block of 2s in the other summand. -/
theorem sum_bridge {H L x y β : Nat} (he : x + y = 3^β*H + L) (hL : L < x) : 2*β ≤ s y + 2*len3 x := by
  have h1 := borrow he hL
  have h2 : s (x-L-1) ≤ 2*len3 x := sl (Nat.lt_of_le_of_lt (by omega) (lt_len3 x))
  omega

/-- Lemma 2 (a) of T0041: a factor dividing the head passes the block on to the cofactor. -/
theorem prod_inherit {H L u y B : Nat} (hu : 0 < u) (he : u*y = H*B + L) (hd : u ∣ H) :
    u ∣ L ∧ y = (H/u)*B + L/u := by
  obtain ⟨g, rfl⟩ := hd
  have hg : u*g/u = g := Nat.mul_div_cancel_left g hu
  have hL : u ∣ L := by
    have h1 : u ∣ u*y := Nat.dvd_mul_right u y
    rw [he] at h1
    have h2 : u ∣ u*g*B := Nat.dvd_mul_right_of_dvd (Nat.dvd_mul_right u g) B
    exact (Nat.dvd_add_right h2).mp h1
  refine ⟨hL, ?_⟩
  obtain ⟨l, rfl⟩ := hL
  rw [hg, Nat.mul_div_cancel_left l hu]
  apply Nat.eq_of_mul_eq_mul_left hu
  rw [he, Nat.mul_add, Nat.mul_assoc]

/-- The block digits of `y` have digit sum at most `s y`. -/
theorem s_block_le (y α β : Nat) : s ((y % 3^β) / 3^α) ≤ s y := by
  have h1 := split y β
  have h2 := split (y % 3^β) α
  omega

/-- Lemma 2 (b) of T0041, exact form: the block digits `Y` of the cofactor satisfy `u*Y = 3^W*h₀ − e`, `0 < e < u`. -/
theorem prod_block {H L u y α W : Nat} (hL : L < 3^α) (hu : 0 < u) (h3 : ¬3 ∣ u)
    (he : u*y = H*3^(α+W) + L) (hh : ¬u ∣ H) :
    ∃ e, 0 < e ∧ e < u ∧ e + u*((y % 3^(α+W)) / 3^α) = 3^W*(H % u) := by
  have hA := pp α
  have hWp := pp W
  have hB : 3^(α+W) = 3^α*3^W := Nat.pow_add 3 α W
  have hh0 : 0 < H % u := by
    rcases Nat.eq_zero_or_pos (H % u) with h0 | h0
    · exact absurd (Nat.dvd_of_mod_eq_zero h0) hh
    · exact h0
  have hhu : H % u < u := Nat.mod_lt H hu
  have hdm : u*(H/u) + H % u = H := Nat.div_add_mod H u
  -- the remainder r = y mod 3^(α+W) satisfies u*r = (H mod u)*3^(α+W) + L
  have hAB : 3^α ≤ 3^(α+W) := by rw [hB]; exact Nat.le_mul_of_pos_right _ hWp
  have hlt : H % u * 3^(α+W) + L < u * 3^(α+W) := by
    have : (H % u + 1) * 3^(α+W) ≤ u * 3^(α+W) := Nat.mul_le_mul_right _ hhu
    rw [Nat.add_mul, Nat.one_mul] at this
    omega
  have hr : u * (y % 3^(α+W)) = H % u * 3^(α+W) + L := by
    rw [← Nat.mul_mod_mul_left, he]
    have : H*3^(α+W) + L = (H % u * 3^(α+W) + L) + (u*3^(α+W))*(H/u) := by
      conv => lhs; rw [← hdm]
      rw [Nat.add_mul, Nat.mul_assoc, Nat.mul_comm (H/u), Nat.mul_assoc u]
      omega
    rw [this, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hlt]
  -- split r = 3^α * Y + y₀
  generalize hY : (y % 3^(α+W)) / 3^α = Y
  generalize hr' : y % 3^(α+W) = r at hr hY
  have hry : 3^α * (r / 3^α) + r % 3^α = r := Nat.div_add_mod r (3^α)
  rw [hY] at hry
  have hy0 : r % 3^α < 3^α := Nat.mod_lt r hA
  generalize r % 3^α = y0 at hry hy0
  -- u*(3^α*Y + y0) = h₀*3^α*3^W + L
  have key : 3^α*(u*Y) + u*y0 = 3^α*(3^W*(H % u)) + L := by
    rw [← hry, hB] at hr
    have e1 : u*(3^α*Y + y0) = 3^α*(u*Y) + u*y0 := by
      rw [Nat.mul_add, Nat.mul_left_comm]
    have e2 : H % u * (3^α*3^W) = 3^α*(3^W*(H % u)) := by
      rw [Nat.mul_comm, Nat.mul_assoc]
    rw [← e1, ← e2, hr]
  -- upper bound: u*Y ≤ 3^W*h₀
  have hup : u*Y < 3^W*(H % u) + 1 := by
    apply Nat.lt_of_mul_lt_mul_left (a := 3^α)
    rw [Nat.mul_add, Nat.mul_one]
    omega
  -- lower bound: 3^W*h₀ < u*Y + u
  have hlo : 3^W*(H % u) < u*Y + u := by
    apply Nat.lt_of_mul_lt_mul_left (a := 3^α)
    have : u*y0 < u*3^α := Nat.mul_lt_mul_of_pos_left hy0 hu
    rw [Nat.mul_add, Nat.mul_comm u (3^α)] at *
    omega
  -- strictness: u*Y = 3^W*h₀ would force u ∣ h₀
  have hne : u*Y ≠ 3^W*(H % u) := by
    intro heq
    have h1 : u ∣ 3^W*(H % u) := ⟨Y, heq.symm⟩
    have h2 := Nat.le_of_dvd hh0 (cancel3 h3 h1)
    omega
  exact ⟨3^W*(H % u) - u*Y, by omega, by omega, by omega⟩

/-- Lemma 2 (b) of T0041, digit form: a factor not dividing the head forces `s(u) s(Y) ≥ 2W − 2k` for `u ≤ 3^k`. -/
theorem prod_bridge {H L u y α W k : Nat} (hL : L < 3^α) (hu : 0 < u) (h3 : ¬3 ∣ u)
    (he : u*y = H*3^(α+W) + L) (hh : ¬u ∣ H) (hk : u ≤ 3^k) :
    2*W ≤ s u * s ((y % 3^(α+W)) / 3^α) + 2*k := by
  obtain ⟨e, he0, heu, hsum⟩ := prod_block hL hu h3 he hh
  have h1 := borrow (k := W) (a := H % u) (b := 0) (x := e) (y := u*((y % 3^(α+W)) / 3^α))
    (by rw [hsum, Nat.add_zero]) he0
  have h2 : s (e-0-1) ≤ 2*k := sl (by omega)
  have h3' := sm u ((y % 3^(α+W)) / 3^α)
  omega

/-! ### The path theorem (T0041 Věta 4, structural form) -/

/-- A tight sum at `Z'` that does not inherit a block of length `W` (node (S) of T0041 Věta 4). -/
def SumBridge (W Z' : Nat) : Prop :=
  ∃ x y, 0 < x ∧ x ≤ y ∧ Z' = x + y ∧ C Z' = C x + C y ∧ 2*W ≤ s y + 2*len3 x

/-- A tight product at `Z'` whose 3-free part `u` does not divide the head (node (P) of T0041 Věta 4). -/
def ProdBridge (W Z' : Nat) : Prop :=
  ∃ r u y, 0 < u ∧ ¬3 ∣ u ∧ 1 < 3^r*u ∧ 3^r*u ≤ y ∧ Z' = 3^r*u*y ∧ C Z' = C (3^r*u) + C y ∧
    2*W ≤ s u * s y + 2*len3 u

/-- T0041 Věta 4 (structural form, no thresholds): for `Z = 3^(α+W) H + L` with `L < 3^α`, either an optimal
expression follows the affine grammar down to the bottom, `C Z ≥ 3(α+W) + z` with `Path H L z`, or it contains a
conversion node `Z' ≤ Z` (a sum or product bridge) whose defect is at most that of `Z`. -/
theorem path_or_bridge (W : Nat) : ∀ Z H L α, 0 < H → L < 3^α → Z = 3^(α+W)*H + L →
    (∃ z, Path H L z ∧ 3*(α+W) + z ≤ C Z) ∨
    (∃ Z', Z' ≤ Z ∧ (∀ D, DefectLe Z D → DefectLe Z' D) ∧ (SumBridge W Z' ∨ ProdBridge W Z')) := by
  intro Z
  induction Z using Nat.strongRecOn with
  | ind Z ih =>
  intro H L α hH hL hZ
  have hB := pp (α+W)
  rcases Nat.eq_zero_or_pos L with hL0 | hLp
  · -- bottom: L = 0
    left
    subst hL0
    refine ⟨star H, .stop H, ?_⟩
    rw [hZ, Nat.add_zero, price hH]
    have := star_le H (α+W)
    omega
  have hα : 1 ≤ α := by
    rcases Nat.eq_zero_or_pos α with h0 | h0
    · rw [h0] at hL; simp at hL; omega
    · exact h0
  have h3B : 3 ≤ 3^(α+W) := by
    have := pm (show 1 ≤ α+W by omega); simpa using this
  have hHB : 3^(α+W) ≤ 3^(α+W)*H := Nat.le_mul_of_pos_right _ hH
  have hZ4 : 4 ≤ Z := by omega
  obtain ⟨x, y, hx, hxy, hc, hr⟩ := root (n := Z) (by omega)
  rcases hr with hs | ⟨hx1, hp⟩
  · -- tight sum Z = x + y
    by_cases hxL : x ≤ L
    · have hy : y = 3^(α+W)*H + (L - x) := by omega
      have hD : ∀ D, DefectLe Z D → DefectLe y D := by
        intro D hN
        rw [hs] at hN hc
        exact hN.sum hx hxy (by omega) hc
      rcases ih y (by omega) H (L - x) α hH (by omega) hy with ⟨z, p, hz⟩ | ⟨Z', hle, hZ', hbr⟩
      · left
        have hp := Path.plus hx p
        rw [show x + (L - x) = L by omega] at hp
        exact ⟨_, hp, by omega⟩
      · right
        exact ⟨Z', by omega, fun D hN => hZ' D (hD D hN), hbr⟩
    · right
      refine ⟨Z, Nat.le_refl Z, fun D h => h, .inl ⟨x, y, hx, hxy, hs, hc, ?_⟩⟩
      have := sum_bridge (x := x) (y := y) (H := H) (L := L) (β := α+W) (by omega) (by omega)
      omega
  · -- tight product Z = x * y
    obtain ⟨r, u, hu, h3, rfl⟩ := strip hx
    have hy : 0 < y := by
      rcases Nat.eq_zero_or_pos y with h0 | h0
      · rw [h0, Nat.mul_zero] at hp; omega
      · exact h0
    have h3rZ : 3^r ∣ Z := ⟨u*y, by rw [hp, Nat.mul_assoc]⟩
    have hrα : r < α := by
      apply Nat.lt_of_not_le
      intro hra
      have h1 : 3^α ∣ Z := Nat.dvd_trans (Nat.pow_dvd_pow 3 hra) h3rZ
      have h2 : 3^α ∣ 3^(α+W)*H := Nat.dvd_mul_right_of_dvd (Nat.pow_dvd_pow 3 (by omega)) H
      rw [hZ] at h1
      have h4 := Nat.le_of_dvd hLp ((Nat.dvd_add_right h2).mp h1)
      omega
    obtain ⟨a', rfl⟩ := Nat.exists_eq_add_of_lt hrα
    -- α = r + a' + 1; write α₁ = a' + 1
    have h3r := pp r
    have hsplit : 3^(r + a' + 1 + W) = 3^r * 3^(a' + 1 + W) := by
      rw [← Nat.pow_add]; congr 1; omega
    have h3rL : 3^r ∣ L := by
      have h2 : 3^r ∣ 3^(r+a'+1+W)*H := Nat.dvd_mul_right_of_dvd ⟨3^(a'+1+W), hsplit⟩ H
      rw [hZ] at h3rZ
      exact (Nat.dvd_add_right h2).mp h3rZ
    obtain ⟨L₁, rfl⟩ := h3rL
    have hL₁ : L₁ < 3^(a'+1) := by
      have : 3^(r+a'+1) = 3^r*3^(a'+1) := by rw [← Nat.pow_add]; congr 1
      rw [this] at hL
      exact Nat.lt_of_mul_lt_mul_left hL
    have huy : u*y = H*3^(a'+1+W) + L₁ := by
      apply Nat.eq_of_mul_eq_mul_left h3r
      rw [← Nat.mul_assoc, ← hp, hZ, hsplit, Nat.mul_add]
      ac_rfl
    have hL₁p : 0 < L₁ := by
      rcases Nat.eq_zero_or_pos L₁ with h0 | h0
      · rw [h0, Nat.mul_zero] at hLp; omega
      · exact h0
    by_cases hdH : u ∣ H
    · obtain ⟨huL, hyeq⟩ := prod_inherit hu huy hdH
      have hc0 : 0 < H/u := Nat.div_pos (Nat.le_of_dvd hH hdH) hu
      have hl0 : 0 < L₁/u := Nat.div_pos (Nat.le_of_dvd hL₁p huL) hu
      have hyZ : y < Z := by
        rw [hp]
        have : 1*y < 3^r*u*y := Nat.mul_lt_mul_of_pos_right hx1 hy
        omega
      have hD : ∀ D, DefectLe Z D → DefectLe y D := by
        intro D hN
        rw [hp] at hN hc
        exact hN.prod (by omega) hc
      have hyeq' : y = 3^(a'+1+W)*(H/u) + L₁/u := by rw [hyeq, Nat.mul_comm (H/u)]
      have hlt' : L₁/u < 3^(a'+1) := Nat.lt_of_le_of_lt (Nat.div_le_self _ _) hL₁
      rcases ih y hyZ (H/u) (L₁/u) (a'+1) hc0 hlt' hyeq' with ⟨z, p, hz⟩ | ⟨Z', hle, hZ', hbr⟩
      · left
        have hq := Path.times hu h3 hx1 hl0 p
        rw [Nat.mul_div_cancel' hdH, Nat.mul_assoc, Nat.mul_div_cancel' huL] at hq
        refine ⟨_, hq, ?_⟩
        have hpr := price hu r
        have : 3*(r+a'+1+W) = 3*r + 3*(a'+1+W) := by omega
        omega
      · right
        exact ⟨Z', by omega, fun D hN => hZ' D (hD D hN), hbr⟩
    · right
      refine ⟨Z, Nat.le_refl Z, fun D h => h, .inr ⟨r, u, y, hu, h3, hx1, hxy, hp, hc, ?_⟩⟩
      have h1 := prod_bridge hL₁ hu h3 huy hdH (Nat.le_of_lt (lt_len3 u))
      have h2 := Nat.mul_le_mul_left (s u) (s_block_le y (a'+1) (a'+1+W))
      omega

/-- If no number `Z' ≤ N` with defect at most `D` is a bridge for block length `W`, the affine bound holds at `N`. -/
theorem F_of_no_bridge {H L α W D : Nat} (hH : 0 < H) (hL : L < 3^α) (hN : DefectLe (3^(α+W)*H + L) D)
    (hno : ∀ Z', Z' ≤ 3^(α+W)*H + L → DefectLe Z' D → ¬SumBridge W Z' ∧ ¬ProdBridge W Z') :
    3*(α+W) + F H L ≤ C (3^(α+W)*H + L) := by
  rcases path_or_bridge W _ H L α hH hL rfl with ⟨z, p, hz⟩ | ⟨Z', hle, hZ', hbr⟩
  · have := p.bound
    omega
  · exfalso
    have h := hno Z' hle (hZ' D hN)
    rcases hbr with hb | hb
    · exact h.1 hb
    · exact h.2 hb

/-! ### Conditional threshold (T0041 Důsledek 5, uniform form) -/

theorem len3_le_of_lt {n k : Nat} (h : n < 3^k) : len3 n ≤ k := by
  apply Nat.le_of_not_gt
  intro hk
  rcases Nat.eq_zero_or_pos n with h0 | h0
  · subst h0; simp [len3] at hk
  · have h1 := len3_lower h0
    have h2 : 3^k ≤ 3^(len3 n - 1) := pm (by omega)
    omega

/-- In a tight sum with defect at most `D`, the smaller summand has `3 len3 x ≤ D + 4` (so `x ≤ 2·3^(D/3)` up to rounding). -/
theorem tight_sum_small {x y D : Nat} (hx : 0 < x) (hxy : x ≤ y) (h : DefectLe (x+y) D)
    (hc : C (x+y) = C x + C y) : 3*len3 x ≤ D + 4 := by
  unfold DefectLe at h
  rw [hc, Nat.pow_add] at h
  have hy : 0 < y := by omega
  have h3 : x^3 * y^3 ≤ (8*3^D) * y^3 := by
    calc x^3 * y^3 ≤ 3^C x * 3^C y := Nat.mul_le_mul (cube hx) (cube hy)
      _ ≤ 3^D * (x+y)^3 := h
      _ ≤ 3^D * (2*y)^3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by omega) 3)
      _ = (8*3^D) * y^3 := by rw [Nat.mul_pow, ← Nat.mul_assoc, Nat.mul_comm (3^D)]
  have h4 : x^3 ≤ 8*3^D := Nat.le_of_mul_le_mul_right h3 (Nat.pow_pos hy)
  have h5 : (3^(len3 x - 1))^3 ≤ x^3 := Nat.pow_le_pow_left (len3_lower hx) 3
  rw [← Nat.pow_mul] at h5
  have h6 : 3^((len3 x - 1)*3) < 3^(D+2) := by
    rw [Nat.pow_add]
    have := pp D
    omega
  have h7 : (len3 x - 1)*3 < D+2 := (Nat.pow_lt_pow_iff_right (by decide)).mp h6
  omega

/-- The smaller factor of a number `≤ N` has at most `(len3 N + 1)/2` ternary digits. -/
theorem sq_len3 {u N : Nat} (hu : 0 < u) (h : u*u ≤ N) : 2*len3 u ≤ len3 N + 1 := by
  have h1 := len3_lower hu
  have h2 : 3^(len3 u - 1) * 3^(len3 u - 1) ≤ u*u := Nat.mul_le_mul h1 h1
  rw [← Nat.pow_add] at h2
  have h3 := lt_len3 N
  have h4 : len3 u - 1 + (len3 u - 1) < len3 N := by
    apply Nat.lt_of_not_le
    intro hle
    have := pm hle
    omega
  omega

/-- T0041 Důsledek 5, relative to digit-sum bounds: `S` bounds `s n` for every `n` with defect at most `D`, and `S₂` bounds
`s x * s y` for every pair whose joint defect `δ(x)+δ(y)` is at most `D` (Věta W, R-0356, applied to both factors gives
`S = 2^(D+ψ(D))` and `S₂ = 2^(D+2ψ(D))`). Then a block of length `W ≥ S₂ + S + D + α + len3 H + 5` is never bridged and
`C N ≥ 3(α+W) + F(H,L)`. -/
theorem F_of_digit_bounds {H L α W D S S₂ : Nat} (hH : 0 < H) (hL : L < 3^α)
    (hN : DefectLe (3^(α+W)*H + L) D) (hS : ∀ n, 0 < n → DefectLe n D → s n ≤ S)
    (hS₂ : ∀ x y, 0 < x → 0 < y → 3^(C x + C y) ≤ 3^D * (x*y)^3 → s x * s y ≤ S₂)
    (hW : S₂ + S + D + α + len3 H + 5 ≤ W) :
    3*(α+W) + F H L ≤ C (3^(α+W)*H + L) := by
  apply F_of_no_bridge hH hL hN
  intro Z' hle hD
  constructor
  · rintro ⟨x, y, hx, hxy, rfl, hc, hb⟩
    have h1 := tight_sum_small hx hxy hD hc
    by_cases h4 : 4 ≤ x + y
    · have h2 := hS y (by omega) (hD.sum hx hxy h4 hc)
      omega
    · have h2 := sw y
      have h3 : len3 x ≤ 1 := len3_le_of_lt (show x < 3^1 by omega)
      omega
  · rintro ⟨r, u, y, hu, h3, hd, hxy, rfl, hc, hb⟩
    have hy : 0 < y := by omega
    have hss : s u * s y ≤ S₂ := by
      have h1 : 3^(C (3^r*u) + C y) ≤ 3^D * (3^r*u*y)^3 := by
        unfold DefectLe at hD; rw [hc] at hD; exact hD
      have := hS₂ (3^r*u) y (by omega) hy h1
      rwa [sp] at this
    have hu3 : u ≤ 3^r*u := Nat.le_mul_of_pos_left u (pp r)
    have huu : u*u ≤ 3^(α+W)*H + L := by
      have : u*u ≤ 3^r*u*y := Nat.mul_le_mul hu3 (by omega)
      omega
    have hl := sq_len3 hu huu
    have hN3 : 3^(α+W)*H + L < 3^(α+W+len3 H) := by
      have e1 : H + 1 ≤ 3^(len3 H) := lt_len3 H
      have e2 : 3^(α+W)*(H+1) ≤ 3^(α+W)*3^(len3 H) := Nat.mul_le_mul_left _ e1
      have e3 : 3^α ≤ 3^(α+W) := pm (by omega)
      rw [Nat.pow_add 3 (α+W)]
      rw [Nat.mul_add, Nat.mul_one] at e2
      omega
    have hlN := len3_le_of_lt hN3
    omega

/-- A joint defect bound `δ(x)+δ(y) ≤ D` bounds each defect. -/
theorem defect_left {x y D : Nat} (hy : 0 < y) (h : 3^(C x + C y) ≤ 3^D * (x*y)^3) : DefectLe x D := by
  unfold DefectLe
  apply Nat.le_of_mul_le_mul_right (a := 3^C x) (c := y^3) _ (Nat.pow_pos hy)
  calc 3^C x * y^3 ≤ 3^C x * 3^C y := Nat.mul_le_mul_left _ (cube hy)
    _ = 3^(C x + C y) := (Nat.pow_add 3 _ _).symm
    _ ≤ 3^D * (x*y)^3 := h
    _ = 3^D * x^3 * y^3 := by rw [Nat.mul_pow, Nat.mul_assoc]

/-- Uniform form: a single bound `s n ≤ S` for defect `≤ D` gives the threshold `W ≥ S² + S + D + α + len3 H + 5`. -/
theorem F_of_digit_bound {H L α W D S : Nat} (hH : 0 < H) (hL : L < 3^α)
    (hN : DefectLe (3^(α+W)*H + L) D) (hS : ∀ n, 0 < n → DefectLe n D → s n ≤ S)
    (hW : S*S + S + D + α + len3 H + 5 ≤ W) :
    3*(α+W) + F H L ≤ C (3^(α+W)*H + L) := by
  refine F_of_digit_bounds hH hL hN hS (S₂ := S*S) ?_ hW
  intro x y hx hy h
  have h' : 3^(C y + C x) ≤ 3^D * (y*x)^3 := by rw [Nat.add_comm, Nat.mul_comm y x]; exact h
  exact Nat.mul_le_mul (hS x hx (defect_left hy h)) (hS y hy (defect_left hx h'))

end IntegerComplexity.Atlas

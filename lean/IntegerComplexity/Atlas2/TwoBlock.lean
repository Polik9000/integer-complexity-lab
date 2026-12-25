import IntegerComplexity.Atlas2.Bridge

/-! Blocks of twos (T0047, Lemma 2⁻ and the inheriting steps of Věta 1).

A number with a block of twos is `Z = H * 3^(α+W) − c` with `1 ≤ c ≤ 3^α`; we write it additively as `Z + c = H*3^(α+W)`.
Its digits on positions `[α, α+W)` are all `2`, since `Z = (H−1)*3^(α+W) + 2*(3^α+…+3^(α+W−1)) + (3^α − c)`.

* `sum_neg` (Věta 1, step (+)): subtracting a summand keeps the shape, the offset grows: `c ↦ c + x`.
* `prod_inherit_neg` (Lemma 2⁻ (a), step (×)): if `Z = u*y` and `u ∣ H`, then `u ∣ c` and `y = (H/u)*3^(α+W) − c/u`.
* `pow_inherit_neg` (step (×) for the factor `3^r`): if `Z = 3^r*y` and `0 < c < 3^K`, then `r < K`, `3^r ∣ c` and
  `y = H*3^(K−r) − c/3^r`.
* `prod_block_neg` (Lemma 2⁻ (b), exact form): if `Z = u*y`, `3 ∤ u` and `u ∤ H`, then the block digits
  `Y = (y mod 3^(α+W)) / 3^α` of `y` satisfy `e + u*Y = 3^W*(H mod u)` for some `0 < e < u` — the same identity as
  `prod_block` for a zero block, so a product bridge over a block of twos is periodic too.
* `prod_bridge_neg` (digit form): then `2W ≤ s u * s Y + 2k` whenever `u ≤ 3^k`. -/
namespace IntegerComplexity.Atlas

/-- Věta 1 (+) of T0047: a tight sum keeps the block of twos; the offset grows by the summand. -/
theorem sum_neg {H B c x y : Nat} (he : x + y + c = H*B) : y + (c + x) = H*B := by omega

/-- Lemma 2⁻ (a) of T0047: a factor dividing the head divides the offset, and the cofactor keeps the block of twos. -/
theorem prod_inherit_neg {H c u y B : Nat} (hu : 0 < u) (he : u*y + c = H*B) (hd : u ∣ H) :
    u ∣ c ∧ y + c/u = (H/u)*B := by
  obtain ⟨g, rfl⟩ := hd
  have hc : u ∣ c := by
    have h1 : u ∣ u*g*B := Nat.dvd_mul_right_of_dvd (Nat.dvd_mul_right u g) B
    rw [← he] at h1
    exact (Nat.dvd_add_right (Nat.dvd_mul_right u y)).mp h1
  refine ⟨hc, ?_⟩
  obtain ⟨l, rfl⟩ := hc
  rw [Nat.mul_div_cancel_left g hu, Nat.mul_div_cancel_left l hu]
  apply Nat.eq_of_mul_eq_mul_left hu
  rw [Nat.mul_add, he, Nat.mul_assoc]

/-- The factor `3^r` of a tight product over a block of twos: `r < K`, `3^r ∣ c`, and the block is inherited. -/
theorem pow_inherit_neg {H c r y K : Nat} (hc0 : 0 < c) (hcK : c < 3^K) (he : 3^r*y + c = H*3^K) :
    r < K ∧ 3^r ∣ c ∧ y + c/3^r = H*3^(K-r) := by
  have hrK : r < K := by
    rcases Nat.lt_or_ge r K with h | h
    · exact h
    · exfalso
      have h1 : 3^K ∣ 3^r*y := Nat.dvd_mul_right_of_dvd (Nat.pow_dvd_pow 3 h) y
      have h2 : 3^K ∣ H*3^K := Nat.dvd_mul_left _ _
      rw [← he] at h2
      have h3 : 3^K ∣ c := (Nat.dvd_add_right h1).mp h2
      have := Nat.le_of_dvd hc0 h3
      omega
  have hp : 3^K = 3^r * 3^(K-r) := by rw [← Nat.pow_add]; congr 1; omega
  have hc : 3^r ∣ c := by
    have h1 : 3^r ∣ H*3^K := by
      rw [hp]; exact Nat.dvd_mul_left_of_dvd (Nat.dvd_mul_right _ _) H
    rw [← he] at h1
    exact (Nat.dvd_add_right (Nat.dvd_mul_right _ y)).mp h1
  refine ⟨hrK, hc, ?_⟩
  obtain ⟨l, hl⟩ := hc
  rw [hl, Nat.mul_div_cancel_left l (pp r)]
  apply Nat.eq_of_mul_eq_mul_left (pp r)
  rw [Nat.mul_add, ← hl, he, hp]
  ac_rfl

/-- Lemma 2⁻ (b) of T0047, exact form: over a block of twos the block digits `Y` of the cofactor satisfy
`e + u*Y = 3^W*h₀` with `0 < e < u` and `h₀ = H mod u`. -/
theorem prod_block_neg {H c u y α W : Nat} (hc0 : 0 < c) (hc : c ≤ 3^α) (hu : 0 < u) (h3 : ¬3 ∣ u)
    (he : u*y + c = H*3^(α+W)) (hh : ¬u ∣ H) :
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
  have hAB : 3^α ≤ 3^(α+W) := by rw [hB]; exact Nat.le_mul_of_pos_right _ hWp
  generalize hP : 3^(α+W) = P at he hAB
  generalize hG : H/u = G at hdm
  generalize hR : H % u = ρ at hdm hh0 hhu
  -- H*P = u*G*P + ρ*P
  have hHP : H*P = u*(G*P) + ρ*P := by rw [← hdm, Nat.add_mul, Nat.mul_assoc]
  have hρP : P ≤ ρ*P := Nat.le_mul_of_pos_left P hh0
  -- y ≥ G*P
  have hge : G*P ≤ y := by
    have h : u*(G*P) ≤ u*y := by omega
    exact Nat.le_of_mul_le_mul_left h hu
  obtain ⟨r, hr⟩ : ∃ r, y = G*P + r := ⟨y - G*P, by omega⟩
  have hur : u*r + c = ρ*P := by
    rw [hr, Nat.mul_add] at he
    omega
  have hρu : ρ*P < u*P := Nat.mul_lt_mul_of_pos_right hhu (by omega)
  have hrP : r < P := Nat.lt_of_mul_lt_mul_left (a := u) (by omega)
  have hmod : y % P = r := by
    rw [hr, Nat.add_comm, Nat.mul_comm, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hrP]
  rw [hmod]
  -- split r = 3^α * Y + y₀
  have hry : 3^α * (r / 3^α) + r % 3^α = r := Nat.div_add_mod r (3^α)
  generalize hY : r / 3^α = Y at hry
  have hy0 : r % 3^α < 3^α := Nat.mod_lt r hA
  generalize r % 3^α = y0 at hry hy0
  rw [← hP, hB] at hur
  have key : 3^α*(u*Y) + u*y0 + c = 3^α*(3^W*ρ) := by
    rw [← hry] at hur
    have e1 : u*(3^α*Y + y0) = 3^α*(u*Y) + u*y0 := by rw [Nat.mul_add, Nat.mul_left_comm]
    have e2 : ρ*(3^α*3^W) = 3^α*(3^W*ρ) := by rw [Nat.mul_comm, Nat.mul_assoc]
    rw [← e1, ← e2, hur]
  have hup : u*Y < 3^W*ρ := by
    apply Nat.lt_of_mul_lt_mul_left (a := 3^α)
    omega
  have hlo : 3^W*ρ < u*Y + u + 1 := by
    apply Nat.lt_of_mul_lt_mul_left (a := 3^α)
    have h1 : u*y0 < u*3^α := Nat.mul_lt_mul_of_pos_left hy0 hu
    have e3 : 3^α*(u*Y + u + 1) = 3^α*(u*Y) + u*3^α + 3^α := by
      rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, Nat.mul_comm (3^α) u]
    rw [e3]
    omega
  have hne : u*Y + u ≠ 3^W*ρ := by
    intro heq
    have h1 : u ∣ 3^W*ρ := ⟨Y + 1, by rw [← heq, Nat.mul_add, Nat.mul_one]⟩
    have h2 := Nat.le_of_dvd hh0 (cancel3 h3 h1)
    omega
  exact ⟨3^W*ρ - u*Y, by omega, by omega, by omega⟩

/-- Lemma 2⁻ (b) of T0047, digit form: a factor not dividing the head forces `s(u) s(Y) ≥ 2W − 2k` for `u ≤ 3^k`. -/
theorem prod_bridge_neg {H c u y α W k : Nat} (hc0 : 0 < c) (hc : c ≤ 3^α) (hu : 0 < u) (h3 : ¬3 ∣ u)
    (he : u*y + c = H*3^(α+W)) (hh : ¬u ∣ H) (hk : u ≤ 3^k) :
    2*W ≤ s u * s ((y % 3^(α+W)) / 3^α) + 2*k := by
  obtain ⟨e, he0, heu, hsum⟩ := prod_block_neg hc0 hc hu h3 he hh
  have h1 := borrow (k := W) (a := H % u) (b := 0) (x := e) (y := u*((y % 3^(α+W)) / 3^α))
    (by rw [hsum, Nat.add_zero, Nat.mul_comm]) he0
  have h2 : s (e-0-1) ≤ 2*k := sl (by omega)
  have h3' := sm u ((y % 3^(α+W)) / 3^α)
  omega

end IntegerComplexity.Atlas

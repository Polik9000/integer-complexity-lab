import IntegerComplexity.Atlas2.Barrier

/-!
# Atlas III A. Dyadic lower bound on stabilization length

All comparisons with stable defect are cross-multiplied over natural numbers.
The construction uses no primality assumptions and no sharp digit estimate.
-/

namespace IntegerComplexity.Atlas.BaseTwo

/-- Neither a prime test nor knowledge of the cost of the new coefficient is needed.
A cheap proper split would force the smaller factor to divide consecutive integers. -/
theorem consecutive_gap {B : Nat} (hB : 0 < B) (h3 : ¬ 3 ∣ B + 1) (G : Nat) :
    Ev (fun l => Gap (3^l * B + (B + 1)) G) := by
  let D := C B + (B + 1) + G
  refine ⟨2*((3^D)^13 + (B+1)) + B + (B+1), fun l hl => ?_⟩
  have aux : ∀ u v, 1 < u → u ≤ v → 3^l * B + (B + 1) = u * v →
      star (3^l * B + (B + 1)) + G < star u + star v := by
    intro u v hu huv he
    apply Nat.lt_of_not_ge
    intro hcost
    have := aff_cost hB l (B+1)
    have := starC (3^l * B + (B+1))
    obtain ⟨hu1, hmul⟩ := sep_mul (D := D) hB hl (by omega) huv he.symm (by unfold D; omega)
    have hn : ¬ 3 ∣ u := fun h => h3 (Nat.dvd_trans h hu1)
    have hud : u ∣ B := cancel3 hn hmul
    have huone : u ∣ 1 := (Nat.dvd_add_iff_right hud).mpr hu1
    have := Nat.dvd_one.mp huone
    omega
  intro u v hu hv he
  rcases Nat.le_total u v with h | h
  · exact aux u v hu h he
  · rw [Nat.add_comm (star u)]
    exact aux v u hv h (he.trans (Nat.mul_comm u v))

def block (h : Nat) := 2 * (3^h - 1)

theorem block_facts {h : Nat} (hh : 1 ≤ h) :
    0 < block h ∧ ¬ 3 ∣ block h + 1 ∧ s (block h) = 2*h := by
  obtain ⟨m, hm⟩ := Nat.exists_eq_add_of_le hh
  rw [hm, Nat.add_comm 1]
  have hpow := pp m
  have he : block (m+1) = 3 * (2 * 3^m - 1) + 1 := by
    unfold block
    rw [Nat.pow_succ]
    omega
  rw [he, low _ _ (by decide)]
  have he' : 2 * 3^m - 1 = 3^m * 1 + (3^m - 1) := by omega
  rw [he', blocks 1 (by omega), full, s1]
  omega

theorem block_succ {h : Nat} (hh : 1 ≤ h) :
    block (h*2) = block h * (3^h + 1) := by
  have := pm hh
  have hsq : 3^(h*2) - 1 = (3^h - 1) * (3^h + 1) := by
    rw [Nat.pow_mul, Nat.pow_two, Nat.sub_mul, Nat.one_mul, Nat.mul_add, Nat.mul_one]
    omega
  unfold block
  rw [hsq, Nat.mul_assoc]

theorem plus_one {l : Nat} (hl : 1 ≤ l) : C (3^l + 1) ≤ 3*l + 1 := by
  have := ca (pp l) (show 0 < 1 by decide)
  rwa [power_cost hl, one] at this

/-- Cost of 4 times the product of the r binomials. Only an upper bound. -/
theorem block_cost (r : Nat) : C (block (2^r)) ≤ 3 * 2^r + r + 1 := by
  induction r with
  | zero => exact cu (by decide : 0 < 4)
  | succ r ih =>
    have hh : 1 ≤ 2^r := Nat.pow_pos (by decide)
    rw [Nat.pow_succ, block_succ hh]
    have := cm (block_facts hh).1 (show 0 < 3^(2^r) + 1 from Nat.succ_pos _)
    have := plus_one hh
    omega

/-- One integer unit of extra logarithmic size from the leading 2. -/
theorem block_size {h : Nat} (hh : 2 ≤ h) : 3^(3*h + 1) ≤ (block h)^3 := by
  have hp : 9 ≤ 3^h := pm hh
  have hlo : 16 * 3^h ≤ 9 * block h := by unfold block; omega
  have hc := Nat.pow_le_pow_left hlo 3
  rw [Nat.mul_pow, Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm h 3] at hc
  rw [Nat.pow_succ]
  omega

theorem coeff_cost {B l : Nat} (hB : 0 < B) (hl : 1 ≤ l) :
    C (3^l * B + (B+1)) ≤ 3*l + C B + 2 := by
  have he : 3^l * B + (B+1) = (3^l+1)*B + 1 := by
    rw [Nat.add_mul, Nat.one_mul, Nat.add_assoc]
  have hp : 0 < 3^l + 1 := Nat.succ_pos _
  have := cm hp hB
  have := plus_one hl
  have hsum := ca (Nat.mul_pos hp hB) (by decide : 0 < 1)
  rw [one] at hsum
  rw [he]
  omega

/-- Input interface for alternative costs of the same low block. -/
theorem from_block {h t : Nat} (hh : 2 ≤ h) (hcost : C (block h) ≤ 3*h + t + 1)
    (ht : t + 4 < 2*h + 2) (X : Nat) :
    ∃ N, X ≤ N ∧ 1 < N ∧ h ≤ K N ∧ 3^(star N) < 3^(t+4) * N^3 := by
  obtain ⟨hb, h3, hs⟩ := block_facts (show 1 ≤ h by omega)
  obtain ⟨m, hm⟩ := consecutive_gap hb h3 (2*h+2)
  let l := h + (m+1)
  let a := 3^l * block h + (block h + 1)
  let b := 3^(m+1) * block h + 2
  have ha : 1 < a := by unfold a; omega
  have hg : Gap a (2*h+2) := hm l (by unfold l; omega)
  have had : 3^h * b = a + 1 := by
    unfold a b l
    rw [Nat.mul_add, ← Nat.mul_assoc, ← Nat.pow_add]
    have hi := pp h
    unfold block
    omega
  have hsb : s b = 2*h + 2 := by
    have hpow : 3 ≤ 3^(m+1) := pm (show 1 ≤ m+1 by omega)
    unfold b
    rw [blocks _ (by omega), hs, s2]
  let w := 3*l + (3*h+1)
  have hlo : 3^w ≤ a^3 := by
    have hle : 3^l * block h ≤ a := by unfold a; omega
    refine Nat.le_trans ?_ (Nat.pow_le_pow_left hle 3)
    unfold w
    rw [Nat.mul_pow, ← Nat.pow_mul, Nat.mul_comm l 3, Nat.pow_add]
    exact Nat.mul_le_mul_left _ (block_size hh)
  have hst : w ≤ star a :=
    (Nat.pow_le_pow_iff_right (by decide : 1 < 3)).mp (Nat.le_trans hlo (cube_star (by omega)))
  have hprice : C a + 2 ≤ t + 4 + w := by
    have hc := coeff_cost hb (show 1 ≤ l by unfold l; omega)
    unfold a w
    omega
  have hcond : C a + 2 < star a + min (s b) (2*h+2+1) := by rw [hsb]; omega
  obtain ⟨N, hN, hk, hd⟩ := shift_family ha (by omega) had hg hcond (X+2)
  refine ⟨N, by omega, by omega, hk, ?_⟩
  have he : 3^(C a+2) ≤ 3^(t+4)*a^3 := by
    refine Nat.le_trans (pm hprice) ?_
    rw [Nat.pow_add]
    exact Nat.mul_le_mul_left _ hlo
  apply Nat.lt_of_mul_lt_mul_right (a := a^3)
  have hu := Nat.lt_of_lt_of_le hd (Nat.mul_le_mul_right (N^3) he)
  rw [Nat.mul_right_comm] at hu
  exact hu

/-- Atlas III A, Theorem A: arbitrarily large witnesses with stable defect
strictly below r+4 and stabilization length at least 2^r. -/
theorem dyadic_lower (r X : Nat) (hr : 2 ≤ r) :
    ∃ N, X ≤ N ∧ 1 < N ∧ 2^r ≤ K N ∧ 3^(star N) < 3^(r+4) * N^3 := by
  have hp : r < 2^r := Nat.lt_pow_self (by decide)
  exact from_block (by omega) (block_cost r) (by omega) X

end IntegerComplexity.Atlas.BaseTwo

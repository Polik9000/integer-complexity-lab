import IntegerComplexity.Atlas3.ExponentialBase
import IntegerComplexity.Atlas2.PlusCost

/-! Exact profiles, with the input block's stability made explicit.
This file is NOT used in the proof of the limiting rate. -/

namespace IntegerComplexity.Atlas.BaseTwo

/-- An offset which is a nontrivial unit modulo three, coprime to the
coefficient, still needs at least two additions after any ternary shift. -/
theorem offset_price {A b : Nat} (hA : 0 < A) (hb : 1 < b) (hu : ¬ 3 ∣ b)
    (hc : ∀ u, u ∣ A → u ∣ b → u = 1) (j : Nat) :
    star A + 2 ≤ F A (3^j * b) := by
  rcases (best A (3^j*b)).plus_cost hA with h | ⟨⟨r,U,hU,he⟩,_⟩ | h | h
  · have := pos (show 0 < b by omega) j
    omega
  · have hj : j ≤ r := by
      apply Nat.le_of_not_gt
      intro hr
      have hdiv : b ∣ U := by
        obtain ⟨i,hi⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt hr)
        rw [hi,shift] at he
        exact ⟨3^i, by rw [Nat.mul_comm]; exact (Nat.mul_left_cancel (pp _) he).symm⟩
      have := hc b (Nat.dvd_trans hdiv hU) (Nat.dvd_refl _)
      omega
    obtain ⟨i,hi⟩ := Nat.exists_eq_add_of_le hj
    rw [hi,shift] at he
    have hu' := Nat.mul_left_cancel (pp _) he
    have hd : U ∣ b := ⟨3^i, by rw [Nat.mul_comm]; exact hu'⟩
    have hi0 := r_zero hu hu'
    have h1 := hc U hU hd
    rw [hi0,Nat.pow_zero,Nat.one_mul] at hu'
    omega
  · exact h.2
  · omega

/-- Stability is preserved by the special lift B(3^l+1)+1, for all large l. -/
theorem lift_stable {B : Nat} (hp : 0 < B) (hu : ¬ 3 ∣ B+1) (hst : C B = star B) :
    Ev (fun l => C (3^l*B+(B+1)) = star (3^l*B+(B+1)) ∧
      star (3^l*B+(B+1)) = 3*l + C B + 2) := by
  obtain ⟨i,hi⟩ := trajectory hp (B+1)
  refine ⟨i+1, fun l hl => ?_⟩
  have cop : ∀ u, u ∣ B → u ∣ B+1 → u = 1 :=
    fun u hd he => Nat.dvd_one.mp ((Nat.dvd_add_iff_right hd).mpr he)
  have he := hi l (by omega) (K (3^l*B+(B+1)))
  rw [attains] at he
  have := offset_price hp (by omega : 1 < B+1) hu cop (K (3^l*B+(B+1)))
  have := coeff_cost hp (show 1 ≤ l by omega)
  have := starC (3^l*B+(B+1))
  omega

/-- Exact profile assuming stability and the stated cost of the block.
The hand proof of this premise for h = 2^r, r ≥ 2, is in PROFILE.md. -/
theorem pulse_from_block {h t : Nat} (hh : 1 ≤ h)
    (hs : C (block h) = star (block h)) (hc : C (block h) = 3*h+t+1) :
    Ev (fun l => ∃ a b, a = 3^l * block h + (block h + 1) ∧
      3^h*b = a+1 ∧ ¬ 3 ∣ b ∧
      Ev (fun k => K (3^k*a+b) = h ∧
        ∀ j, L (3^k*a+b) j = 3*(k+l+h)+t+5+(if j < h then 2*h else 0))) := by
  obtain ⟨hp,hu,hw⟩ := block_facts hh
  obtain ⟨i,hi⟩ := lift_stable hp hu hs
  obtain ⟨m,hm⟩ := consecutive_gap hp hu (2*h+2)
  refine ⟨i+m+h+1, fun l hl => ?_⟩
  let a := 3^l * block h + (block h+1)
  let b := 3^(l-h)*block h + 2
  have ha : 1 < a := by unfold a; omega
  have hb : 0 < b := by unfold b; omega
  have hb3 : ¬ 3 ∣ b := prime_shift (by omega : 0 < l-h) (by decide : ¬ 3 ∣ 2) _
  have he : 3^h*b = a+1 := by
    unfold a b
    rw [Nat.mul_add, ← Nat.mul_assoc, ← Nat.pow_add, Nat.add_sub_of_le (by omega : h ≤ l)]
    have := pp h
    unfold block
    omega
  have h3 : ¬ 3 ∣ a := prime_shift (by omega : 0 < l) hu _
  have hsb : s b = 2*h + 2 := by
    have he' : 3 ≤ 3^(l-h) := pm (show 1 ≤ l-h by omega)
    unfold b
    rw [blocks _ (by omega),hw,s2]
  have hst : C a = star a ∧ star a = 3*l+C (block h)+2 := hi l (by omega)
  obtain ⟨q,hq⟩ := single_prices hh ha h3 hb he hsb (hm l (by omega)) hst.1
  refine ⟨a,b,rfl,he,hb3,q, fun k hk => ?_⟩
  have hf : ∀ j, L (3^k*a+b) j = 3*(k+l+h)+t+5+(if j < h then 2*h else 0) := by
    intro j
    rw [hq k hk j,hst.2,hc]
    omega
  refine ⟨?_,hf⟩
  have hlh := hf h
  rw [ite_eq_right (Nat.lt_irrefl _)] at hlh
  have hmin := hf (K (3^k*a+b))
  rw [attains] at hmin
  have := star_le (3^k*a+b) h
  split at hmin
  · omega
  · have := first (show L (3^k*a+b) h = star (3^k*a+b) by omega)
    omega

end IntegerComplexity.Atlas.BaseTwo

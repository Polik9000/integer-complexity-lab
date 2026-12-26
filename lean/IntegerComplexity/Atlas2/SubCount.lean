import IntegerComplexity.Atlas2.Reduction

/-!
# Atlas II, loop T0039: the counting reduction for a sub-family

`l1star_count` (T0034) needs the one-point margin (L1*) for *every* gapped member.  Here (L1*) is assumed only for the
members selected by a Boolean test `good` (for instance "Δ(a) ≤ μ(a) + γ(a) − 2 and no long bridge", T0039; any
proposition can be used through classical decidability).  The conclusion counts exactly the selected members of the
block family of `redList`: each gives a distinct unstable number `≤ X`.
-/

namespace IntegerComplexity.Atlas

/-- (L1*) of T0025 at `k = P ℓ r`, only for ℓ ≥ 3 and members passing the test `good`. -/
def L1StarOn (G : Nat) (P : Nat → Nat → Nat) (good : List Nat → Nat → Bool) : Prop :=
  ∀ (es : List Nat) (l : Nat), 3 ≤ l → Asc 3 es → (∀ e ∈ es, e < l) → GapsGe G (es ++ [l]) → good es l = true →
    3 * P l (famr es) + C (fama es l) + 3 ≤ C (famN es l (P l (famr es)))

/-- The selected exponent lists of the block family (`es = G·u`, `u ∈ blk 2 3 n`). -/
def goodBlk (G n : Nat) (good : List Nat → Nat → Bool) : List (List Nat) :=
  (blk 2 3 n).filter (fun u => good (u.map (G * ·)) (G*(3+2*n)+1))

/-- The members of the sub-family, as numbers `N = a 3^k + b`. -/
def subList (G n k : Nat) (good : List Nat → Nat → Bool) : List Nat :=
  (goodBlk G n good).map (fun u => famN (u.map (G * ·)) (G*(3+2*n)+1) k)

theorem subList_sublist (G n k : Nat) (good : List Nat → Nat → Bool) :
    (subList G n k good).Sublist (redList G n k) := by
  unfold subList goodBlk redList
  exact (List.filter_sublist).map _

/-- Sub-family version of `l1star_count`: (L1*) at a polynomial point on the selected members gives as many distinct
unstable numbers `≤ X` as there are selected members. -/
theorem l1star_count_sub {G A d : Nat} {P : Nat → Nat → Nat} {good : List Nat → Nat → Bool} (hG : 1 ≤ G)
    (hL : L1StarOn G P good)
    (hP1 : ∀ l r, l + 1 ≤ P l r) (hP2 : ∀ l r, 1 ≤ r → P l r + l + 1 ≤ A * (l + r)^d) :
    ∀ X n, A * ((5*G+2)*(n+1))^d < len3 X →
      ∃ lst : List Nat, lst.Nodup ∧ lst.length = (goodBlk G n good).length ∧
        ∀ N ∈ lst, Unstable N ∧ N ≤ X := by
  intro X n hX
  obtain ⟨l, hl⟩ : ∃ l, l = G*(3+2*n)+1 := ⟨_, rfl⟩
  obtain ⟨k, hk⟩ : ∃ k, k = P l (n+1) := ⟨_, rfl⟩
  have hkl : l + 1 ≤ k := by rw [hk]; exact hP1 l (n+1)
  refine ⟨subList G n k good, (redList_nodup G n k hG).sublist (subList_sublist G n k good),
    by unfold subList; rw [List.length_map], ?_⟩
  intro N hN
  -- the selected list `u` behind `N`
  obtain ⟨u, hu, rfl⟩ := List.mem_map.mp hN
  have hu' := List.mem_filter.mp hu
  have hR : famN (u.map (G * ·)) (G*(3+2*n)+1) k ∈ redList G n k := by
    unfold redList; exact List.mem_map.mpr ⟨u, hu'.1, rfl⟩
  obtain ⟨es, hes, hA, hlt, hgap, hr, hsz⟩ := redList_mem G n k hG (by omega) _ hR
  -- `es` is `G·u`
  obtain ⟨hu1, -, -⟩ := blk_mem 2 3 n u hu'.1
  have hAu := Asc.weaken (show 3 ≤ G*3 by omega) (Asc.scale hG u 3 hu1)
  have heq : u.map (G * ·) = es := famN_inj _ _ hAu hA hes
  have hgood : good es l = true := by rw [← heq, hl]; exact hu'.2
  rw [hes] at hsz ⊢
  rw [← hl] at hgap hsz ⊢
  have hM : 3 ≤ G*(3+2*n) := by have := Nat.mul_le_mul_left G (show 3 ≤ 3+2*n by omega); omega
  have hL' := hL es l (by omega) hA (fun e he => by have := hlt e he; omega) hgap hgood
  rw [hr, ← hk] at hL'
  refine ⟨l1star_unstable hA hM hlt (by omega) hL', ?_⟩
  have h1 := hP2 l (n+1) (by omega)
  rw [← hk] at h1
  have h2 : l + (n+1) ≤ (5*G+2)*(n+1) := by
    rw [hl, Nat.add_mul, Nat.mul_assoc]
    have : G*(3+2*n) ≤ 5*(G*(n+1)) := by
      rw [show 5*(G*(n+1)) = G*(5*n+5) by rw [Nat.mul_left_comm, Nat.mul_add, Nat.mul_one]]
      exact Nat.mul_le_mul_left G (by omega)
    omega
  have h3 : A*(l + (n+1))^d ≤ A*((5*G+2)*(n+1))^d :=
    Nat.mul_le_mul_left A (Nat.pow_le_pow_left h2 d)
  have hX0 : 0 < X := by
    apply Nat.pos_of_ne_zero; intro e; rw [e, len3_zero] at hX; omega
  have h4 := len3_lower hX0
  have h5 : 3^(k + l + 1) ≤ 3^(len3 X - 1) := pm (by omega)
  omega

/-- With every member selected, the sub-family count is the full count `2^n` (consistency with `l1star_count`). -/
theorem goodBlk_all (G n : Nat) : (goodBlk G n (fun _ _ => true)).length = 2^n := by
  unfold goodBlk
  rw [List.filter_eq_self.mpr (fun _ _ => rfl), blk_length]

end IntegerComplexity.Atlas

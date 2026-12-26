import IntegerComplexity.Atlas2.SubCount

/-!
# Atlas II, loop T0053: the dichotomy count for the block family

T0053 Lemma D: a head `a` with `Δ(a) ≥ 1` is itself unstable; in Lean this is the definition
`Unstable a := 0 < a ∧ star a < C a`. So (L1*) is needed only for the selected members whose head is *not* unstable.
The unstable heads are counted directly. The count loses at most a factor 2, because an unstable head and a number
`N = a 3^k + b` of another member may coincide.

`dichotomy_count_sub` is `l1star_count_sub` with the hypothesis "(L1*) for every selected member" weakened to
"the head is unstable, or (L1*) holds".
-/

namespace IntegerComplexity.Atlas

/-- Splitting a filter by a second test. -/
theorem length_filter_split {α : Type} (f p : α → Bool) : ∀ L : List α,
    (L.filter f).length = (L.filter (fun x => f x && !p x)).length + (L.filter (fun x => f x && p x)).length
  | [] => rfl
  | a :: L => by
    have ih := length_filter_split f p L
    cases hf : f a <;> cases hp : p a <;> simp [hf, hp, ih] <;> omega

theorem fama_inj {es es' : List Nat} (l : Nat) (h1 : Asc 3 es) (h2 : Asc 3 es')
    (h : fama es l = fama es' l) : es = es' := by
  apply val_inj es es' 3 h1 h2
  unfold fama famc at h
  omega

open Classical in
/-- T0053, Důsledek 3 (counting part): if every selected member of the block family has an unstable head or satisfies
(L1*) at the polynomial point, then at least half as many distinct unstable numbers `≤ X` exist as there are selected
members. -/
theorem dichotomy_count_sub {G A d : Nat} {P : Nat → Nat → Nat} {good : List Nat → Nat → Bool} (hG : 1 ≤ G)
    (hL : ∀ (es : List Nat) (l : Nat), 3 ≤ l → Asc 3 es → (∀ e ∈ es, e < l) → GapsGe G (es ++ [l]) → good es l = true →
      Unstable (fama es l) ∨ 3 * P l (famr es) + C (fama es l) + 3 ≤ C (famN es l (P l (famr es))))
    (hP1 : ∀ l r, l + 1 ≤ P l r) (hP2 : ∀ l r, 1 ≤ r → P l r + l + 1 ≤ A * (l + r)^d) :
    ∀ X n, A * ((5*G+2)*(n+1))^d < len3 X →
      ∃ lst : List Nat, lst.Nodup ∧ (goodBlk G n good).length ≤ 2 * lst.length ∧
        ∀ N ∈ lst, Unstable N ∧ N ≤ X := by
  intro X n hX
  -- members with a stable head: (L1*) gives the numbers `N`
  let goodS : List Nat → Nat → Bool := fun es l => good es l && !(decide (Unstable (fama es l)))
  let goodU : List Nat → Nat → Bool := fun es l => good es l && decide (Unstable (fama es l))
  have hLS : L1StarOn G P goodS := by
    intro es l hl ha hlt hgap hg
    have hg' : good es l = true ∧ ¬ Unstable (fama es l) := by
      simpa [goodS] using hg
    rcases hL es l hl ha hlt hgap hg'.1 with h | h
    · exact absurd h hg'.2
    · exact h
  obtain ⟨lS, hSnd, hSlen, hSmem⟩ := l1star_count_sub hG hLS hP1 hP2 X n hX
  -- members with an unstable head: the heads themselves
  let l := G*(3+2*n)+1
  let lU : List Nat := (goodBlk G n goodU).map (fun u => fama (u.map (G * ·)) l)
  have hmemU : ∀ u ∈ goodBlk G n goodU, u ∈ blk 2 3 n ∧ Unstable (fama (u.map (G * ·)) l) := by
    intro u hu
    have hu' := List.mem_filter.mp hu
    refine ⟨hu'.1, ?_⟩
    have h2 := hu'.2
    simp only [goodU, Bool.and_eq_true, decide_eq_true_eq] at h2
    exact h2.2
  have hUnd : lU.Nodup := by
    unfold lU List.Nodup
    apply List.pairwise_map.mpr
    have hnd : (goodBlk G n goodU).Nodup := (blk_nodup 2 3 n).sublist List.filter_sublist
    refine List.Pairwise.imp_of_mem ?_ hnd
    intro u v hu hv hne he
    obtain ⟨hu1, -, -⟩ := blk_mem 2 3 n u (hmemU u hu).1
    obtain ⟨hv1, -, -⟩ := blk_mem 2 3 n v (hmemU v hv).1
    have h1 := Asc.weaken (show 3 ≤ G*3 by omega) (Asc.scale hG u 3 hu1)
    have h2 := Asc.weaken (show 3 ≤ G*3 by omega) (Asc.scale hG v 3 hv1)
    exact hne (map_scale_inj hG u v (fama_inj _ h1 h2 he))
  -- the bound `l + 1 ≤ len3 X - 1`
  have hlX : l + 2 ≤ len3 X := by
    have h1 := hP2 l (n+1) (by omega)
    have h0 := hP1 l (n+1)
    have h2 : l + (n+1) ≤ (5*G+2)*(n+1) := by
      show G*(3+2*n)+1 + (n+1) ≤ (5*G+2)*(n+1)
      rw [Nat.add_mul, Nat.mul_assoc]
      have : G*(3+2*n) ≤ 5*(G*(n+1)) := by
        rw [show 5*(G*(n+1)) = G*(5*n+5) by rw [Nat.mul_left_comm, Nat.mul_add, Nat.mul_one]]
        exact Nat.mul_le_mul_left G (by omega)
      omega
    have h3 : A*(l + (n+1))^d ≤ A*((5*G+2)*(n+1))^d :=
      Nat.mul_le_mul_left A (Nat.pow_le_pow_left h2 d)
    omega
  have hUmem : ∀ N ∈ lU, Unstable N ∧ N ≤ X := by
    intro N hN
    obtain ⟨u, hu, rfl⟩ := List.mem_map.mp hN
    obtain ⟨hub, hun⟩ := hmemU u hu
    refine ⟨hun, ?_⟩
    obtain ⟨hu1, hu2, -⟩ := blk_mem 2 3 n u hub
    have hA := Asc.weaken (show 3 ≤ G*3 by omega) (Asc.scale hG u 3 hu1)
    have hlt : ∀ e ∈ u.map (G * ·), e < G*(3+2*n) := by
      intro e he
      obtain ⟨x, hx, rfl⟩ := List.mem_map.mp he
      have := hu2 x hx
      exact Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
    have hM : 3 ≤ G*(3+2*n) := by
      have := Nat.mul_le_mul_left G (show 3 ≤ 3+2*n by omega); omega
    obtain ⟨-, -, -, -, -, -, -, -, hlen, -⟩ := fam_info hA hM hlt (show G*(3+2*n) < l by omega)
    have h1 : fama (u.map (G * ·)) l < 3^(l+1) := len3_le_iff.mp (Nat.le_of_eq hlen)
    have hX0 : 0 < X := by
      apply Nat.pos_of_ne_zero; intro e; rw [e, len3_zero] at hlX; omega
    have h2 := len3_lower hX0
    have h3 : 3^(l+1) ≤ 3^(len3 X - 1) := pm (by omega)
    omega
  -- the two halves partition the selection
  have hsplit : (goodBlk G n good).length = (goodBlk G n goodS).length + (goodBlk G n goodU).length := by
    unfold goodBlk
    exact length_filter_split (fun u : List Nat => good (u.map (G * ·)) (G*(3+2*n)+1))
      (fun u : List Nat => decide (Unstable (fama (u.map (G * ·)) (G*(3+2*n)+1)))) _
  have hUlen : lU.length = (goodBlk G n goodU).length := by
    unfold lU; rw [List.length_map]
  by_cases hc : lU.length ≤ lS.length
  · exact ⟨lS, hSnd, by omega, hSmem⟩
  · exact ⟨lU, hUnd, by omega, hUmem⟩

end IntegerComplexity.Atlas

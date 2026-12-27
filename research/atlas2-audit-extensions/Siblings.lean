import IntegerComplexity
open IntegerComplexity.Atlas

/-! Review of PR #33, item 5. The repaired `DomainMargin` (repair.py) adds `3 ≤ l` only to `L1StarAt`.
The two sibling reductions `l1star_count_sub` (SubCount.lean) and `dichotomy_count_sub` (Dichotomy.lean) keep the
old domain. Here we check that with the trivial filter their premises are refutable by the same member
`es = [], l = 0` (a = 12, b = 4), so the defect found by the audit is not confined to Reduction.lean. -/
namespace Review

/-- The margin of (L1*) fails at `a = 12`, `b = 4` for every `k`. -/
theorem margin_fails (k : Nat) : ¬ (3 * k + C 12 + 3 ≤ C (3^k*12 + 4)) := by
  intro bad
  have hc : 6 ≤ C 12 := by
    have e := cube (n := 12) (by decide)
    apply Nat.le_of_not_gt
    intro hlow
    have h5 := pm (show C 12 ≤ 5 by omega)
    omega
  have eq : 3^k * 12 + 4 = 4 * (3^(k+1)+1) := by
    rw [Nat.pow_succ, Nat.mul_add, Nat.mul_comm 4 (3^k * 3)]
    omega
  rw [eq] at bad
  have := cm (a := 4) (b := 3^(k+1)+1) (by decide) (by omega)
  have := cu (n := 4) (by decide)
  have := pow_add_one_cost k
  omega

/-- 12 is stable, so the disjunct `Unstable (fama [] 0)` of Dichotomy.lean is unavailable. -/
theorem twelve_not_unstable : ¬ Unstable 12 := by
  rintro ⟨-, h⟩
  have h1 := cube_star (a := 12) (by decide)
  have h2 : C 12 ≤ C 3 + C 4 := cm (a := 3) (b := 4) (by decide) (by decide)
  have h3 := cu (n := 3) (by decide)
  have h4 := cu (n := 4) (by decide)
  have h6 : star 12 ≤ 6 := by omega
  have h7 := pm h6
  have : (3:Nat)^6 = 729 := by decide
  have : (12:Nat)^3 = 1728 := by decide
  omega

/-- SubCount.lean with the filter that is always `true` has an impossible premise. -/
theorem subcount_true_impossible (G : Nat) (P : Nat → Nat → Nat) :
    ¬ L1StarOn G P (fun _ _ => true) := by
  intro h
  have bad := h [] 0 (by trivial) (by simp) (by trivial) rfl
  change 3 * P 0 1 + C 12 + 3 ≤ C (3^(P 0 1)*12 + 4) at bad
  exact margin_fails _ bad

/-- Dichotomy.lean with the filter that is always `true` has an impossible premise. -/
theorem dichotomy_true_impossible (G : Nat) (P : Nat → Nat → Nat) :
    ¬ (∀ (es : List Nat) (l : Nat), Asc 3 es → (∀ e ∈ es, e < l) → GapsGe G (es ++ [l]) →
      (fun (_ : List Nat) (_ : Nat) => true) es l = true →
      Unstable (fama es l) ∨ 3 * P l (famr es) + C (fama es l) + 3 ≤ C (famN es l (P l (famr es)))) := by
  intro h
  rcases h [] 0 (by trivial) (by simp) (by trivial) rfl with hu | bad
  · exact twelve_not_unstable hu
  · change 3 * P 0 1 + C 12 + 3 ≤ C (3^(P 0 1)*12 + 4) at bad
    exact margin_fails _ bad

end Review

#print axioms Review.subcount_true_impossible
#print axioms Review.dichotomy_true_impossible

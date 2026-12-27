import IntegerComplexity
open IntegerComplexity.Atlas

/-! Review of PR #33, item 1 (first-step variant of the 1/ln 2 count). The audit uses
`F(1, 3^j c) = s(c)` without proof. Here: for head 1 the path score is exactly the ternary digit sum,
`F 1 b = s b` for every `b` (lower bound: `s x ≤ C x` and subadditivity of `s`; upper bound: the pure path). -/
namespace Review

theorem path_one_ge {a b z : Nat} (p : Path a b z) : a = 1 → s b ≤ z := by
  induction p with
  | stop a => intro _; simp
  | @plus a x y z hx _ ih =>
    intro ha
    have h1 := sa x y
    have h2 := sC hx
    have h3 := ih ha
    omega
  | @times u c r y z hu _ _ _ _ ih =>
    intro ha
    have hc : c = 1 := Nat.eq_one_of_mul_eq_one_left ha
    have hu1 : u = 1 := Nat.eq_one_of_mul_eq_one_right ha
    subst hc hu1
    have h3 := ih rfl
    rw [Nat.mul_one, sp]
    omega

theorem F_one (b : Nat) : F 1 b = s b := by
  apply Nat.le_antisymm
  · have h := (pure 1 b).bound
    rw [star_one, Nat.zero_add] at h
    exact h
  · exact path_one_ge (best 1 b) rfl

end Review

#print axioms Review.F_one

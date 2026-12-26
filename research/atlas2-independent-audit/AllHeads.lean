import IntegerComplexity
open IntegerComplexity.Atlas

namespace Audit

-- Stronger than the digit-family specialization. Only the residue is needed.
theorem residue {a t : Nat} (ht : 0 < t) (ha : a = 27*t+11) :
    star a + 3 ≤ F a ((a+1)/3) := by
  apply (best a ((a+1)/3)).plus_three (by omega) (by omega) (by omega) (by omega)
  intro r u hu he
  cases r with
  | zero => simp at he; omega
  | succ r =>
    cases r with
    | zero => simp at he; omega
    | succ r =>
      have h9 : 3^(r+2)*u = 9*(3^r*u) := by
        rw [Nat.pow_add, show (3:Nat)^2 = 9 by decide]
        ac_rfl
      rw [h9] at he
      omega

theorem allHeads {es : List Nat} {l : Nat} (he : Asc 3 es) (hl : 3 ≤ l) :
    star (fama es l) + 3 ≤ F (fama es l) (famb es l) := by
  obtain ⟨q,hq,_⟩ := Asc.digits es 3 he
  obtain ⟨m,rfl⟩ := Nat.exists_eq_add_of_le hl
  have hp := pp m
  unfold famb
  apply residue (t := 3^m + q) (by omega)
  unfold fama famc
  rw [hq,Nat.pow_add, show (3:Nat)^3 = 27 by decide]
  omega

-- Pointwise in the head. This does not furnish a uniform linear threshold.
theorem dichotomy {a t : Nat} (ht : 0 < t) (ha : a = 27*t+11) :
    star a < C a ∨ ∃ k₀, ∀ k ≥ k₀, ∀ n : Nat, n = 3^k*a + (a+1)/3 →
      C (3*n) < C n + 3 := by
  by_cases h : star a < C a
  · exact Or.inl h
  right
  have pos : 0 < a := by omega
  obtain ⟨k₀,hr⟩ := affine pos ((a+1)/3)
  refine ⟨k₀, ?_⟩
  intro k hk n hn
  have cost := hr k hk
  have low := residue ht ha
  have hb : 3*((a+1)/3) = a+1 := by omega
  have he : 3*n = a*(3^(k+1)+1)+1 := by
    rw [hn,Nat.mul_add,hb,Nat.mul_add,Nat.mul_one,Nat.pow_succ]
    have hc : 3*(3^k*a) = a*(3^k*3) := by ac_rfl
    omega
  have hp : 0 < 3^(k+1)+1 := Nat.succ_pos _
  have h1 := ca (Nat.mul_pos pos hp) (show 0 < 1 by decide)
  rw [one] at h1
  have h2 := cm pos hp
  have h3 := pow_add_one_cost k
  rw [he,hn]
  omega

#print axioms residue
#print axioms allHeads
#print axioms dichotomy
end Audit

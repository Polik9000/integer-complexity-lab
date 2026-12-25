import IntegerComplexity
-- red team: axioms of the Cubic.lean declarations not listed in scripts/CheckAxioms.lean, plus a statement echo
open IntegerComplexity.Atlas
#print axioms IntegerComplexity.Atlas.rep_s
#print axioms IntegerComplexity.Atlas.rep_add
#print axioms IntegerComplexity.Atlas.rep_lt
#print axioms IntegerComplexity.Atlas.rep_mod
#print axioms IntegerComplexity.Atlas.qTail_rep
#print axioms IntegerComplexity.Atlas.c0_eq
#check @IntegerComplexity.Atlas.cubic_family
#check @IntegerComplexity.Atlas.not_quadratic
#print IntegerComplexity.Atlas.K
#print IntegerComplexity.Atlas.star
-- the stronger corollary form "arbitrarily large D" follows from cubic_t directly:
example (c X Y : Nat) : ∃ N D, X ≤ N ∧ Y ≤ D ∧ 3^(star N) ≤ 3^D * N^3 ∧ c*D*D < K N := by
  obtain ⟨N, hX, hK, hs⟩ := cubic_t (12*c+12+Y) X (by omega)
  refine ⟨N, 8*(12*c+12+Y)+2, hX, by omega, hs, ?_⟩
  generalize ht : 12*c+12+Y = t at hK
  have h1 : c*(8*t+2)*(8*t+2) ≤ c*(10*t)*(10*t) :=
    Nat.mul_le_mul (Nat.mul_le_mul_left _ (by omega)) (by omega)
  have h2 : c*(10*t)*(10*t) = 100*(c*(t*t)) := by grind
  have h3 : t*(3*t+1)*(3*t) = 9*(t*(t*t)) + 3*(t*t) := by grind
  have h4 : 12*(c*(t*t)) + 12*(t*t) ≤ t*(t*t) := by
    have : 12*c+12 ≤ t := by omega
    have := Nat.mul_le_mul_right (t*t) this
    grind
  have h5 : 1 ≤ t*t := Nat.mul_pos (by omega) (by omega)
  omega

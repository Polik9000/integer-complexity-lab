import AtlasReal
import IntegerComplexity.Atlas2.Exponential.Regression

open IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential

-- Repeat the statements independently of the packaging definitions.
example (D : ℝ) (hd : 9 ≤ D) :
    (3 : ℝ) ^ (⌊D / 3⌋₊ - 1) ≤
      sSup {z : ℝ | ∃ n : ℕ, 0 < n ∧
        (IntegerComplexity.Atlas.star n : ℝ) - 3 * Real.logb 3 (n : ℝ) ≤ D ∧ z = (K n : ℝ)} :=
  R0399 D hd

example (n q : ℕ) (qs : List ℕ) (hn : 0 < n) (hq : 0 < q)
    (ht : qs ≠ []) (hs : ∀ i ∈ qs, 0 < i) :
    ∃ a b k₀ : ℕ, 1 < a ∧ 0 < b ∧ ∀ k ≥ k₀,
      n*q*qs.prod ≤ K (3^k*a+b) ∧
      3^IntegerComplexity.Atlas.star (3^k*a+b) ≤ 3^(2*q+qs.sum+n+1)*(3^k*a+b)^3 := by
  obtain ⟨l,b,he,_,hb,_,k,h⟩ := theorem_R hn hq qs ht hs
  have hh := congrArg List.length he
  rw [List.length_map,(constants_spec hn hq qs hs).1] at hh
  exact ⟨A l,b,k,Abig (by intro hz; rw [hz,List.length_nil] at hh; omega),hb,h⟩

example (D : ℝ) (hd : 0 ≤ D) :
    Kmax D ≤ (2 : ℝ)^D * (4096 * (D + 2)^2) :=
  le_trans (upper_ceil D hd) (envelope_bound D (by linarith))

#print axioms IntegerComplexity.Atlas.Exponential.lemma_P
#print axioms IntegerComplexity.Atlas.Exponential.lemma_F
#print axioms IntegerComplexity.Atlas.Exponential.theorem_Z
#print axioms IntegerComplexity.Atlas.Exponential.Z_cut
#print axioms IntegerComplexity.Atlas.Exponential.theorem_N
#print axioms IntegerComplexity.Atlas.Exponential.R_at
#print axioms IntegerComplexity.Atlas.Exponential.theorem_R
#print axioms IntegerComplexity.Atlas.Exponential.exponential_family
#print axioms IntegerComplexity.Atlas.Exponential.real_witnesses
#print axioms IntegerComplexity.Atlas.Exponential.R0399
#print axioms IntegerComplexity.Atlas.Exponential.attained_max
#print axioms IntegerComplexity.Atlas.Exponential.continuous_lower
#print axioms IntegerComplexity.Atlas.Exponential.upper_integer
#print axioms IntegerComplexity.Atlas.Exponential.upper_real
#print axioms IntegerComplexity.Atlas.Exponential.stabilizes_iff
#print axioms IntegerComplexity.Atlas.Exponential.real_R
#print axioms IntegerComplexity.Atlas.Exponential.stableDefect_nonneg
#print axioms IntegerComplexity.Atlas.Exponential.upper_pointwise
#print axioms IntegerComplexity.Atlas.Exponential.Z_recurrence
#print axioms IntegerComplexity.Atlas.Exponential.N_recurrence
#print axioms IntegerComplexity.Atlas.Exponential.final_step_chain

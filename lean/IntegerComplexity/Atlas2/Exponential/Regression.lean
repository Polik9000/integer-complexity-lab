import IntegerComplexity.Atlas2.Exponential.Family
import IntegerComplexity.Atlas2.Exponential.Recurrence

namespace IntegerComplexity.Atlas.Exponential
variable {l p q r t : Seeds} {b : Seed} {x y z a w v W k B U : Nat}

/-- The audit example n = 3, q = (1,1). The levels may be arbitrarily
far apart. Peeling both seeds in a single step leaves X₂ = U-1 = 12.
The truncated sum is 5, below the target 6. The actual sum is 7. -/
theorem final_step_regression (i j : Nat) (hi : 2 ≤ i) (hj : i+2 ≤ j) :
    let a := (3^j+1)*(3^i+2)
    let X₁ := a+1
    let X₂ := 12
    X₁ + a*X₂ = a*13+1 ∧ 3 ∣ X₁ ∧ 3 ∣ X₂ ∧
    s X₁ = 5 ∧ s X₁ < 3+2+1 ∧ s X₁+s X₂ = 7 ∧ Flow [] X₂ 2 0 := by
  let a := (3^j+1)*(3^i+2)
  have he : a+1 = 3^j*(3^i+2)+(3^i+3) := by
    unfold a; rw [Nat.add_mul,Nat.one_mul]; omega
  have h9 := pm hi
  change 9 ≤ 3^i at h9
  have hj' := pm hj
  rw [Nat.pow_add] at hj'
  change 3^i*9 ≤ 3^j at hj'
  have hu : 3 ∣ a+1 := by
    have d1 : 3 ∣ 3^i := by simpa using Nat.pow_dvd_pow 3 (show 1 ≤ i by omega)
    have d2 : 3 ∣ 3^j := by simpa using Nat.pow_dvd_pow 3 (show 1 ≤ j by omega)
    rw [he]
    exact Nat.dvd_add (Nat.dvd_mul_right_of_dvd d2 _) (Nat.dvd_add d1 (Nat.dvd_refl _))
  have h3 : s 3 = 1 := (triple 1).trans s1
  have ha : s (a+1) = 5 := by
    rw [he,blocks _ (by omega),show 3^i = 3^i*1 by simp,blocks _ (by omega),
      blocks _ (by omega),s1,s2,h3]
  have hb : s 12 = 2 := by
    rw [show 12 = 3^2*1+3 by decide,blocks _ (by decide),s1,h3]
  change a+1+a*12 = a*13+1 ∧ 3 ∣ a+1 ∧ 3 ∣ 12 ∧ s (a+1) = 5 ∧
    s (a+1) < 3+2+1 ∧ s (a+1)+s 12 = 7 ∧ Flow [] 12 2 0
  refine ⟨by omega,hu,by decide,ha,by omega,by omega,?_⟩
  simpa [hb,loss] using Flow.put (x := 12) Part.nil Flow.done

/-- Realize the same example as a full two-step D-recurrence. -/
theorem final_step_chain (i j : Nat) (hi : 2 ≤ i) (hj : i+2 ≤ j) :
    ∃ l : Seeds, l.map Seed.c = constants 3 1 [1] ∧ l.map Seed.k = [j,i] ∧
      DChain l 0 13 7 1 ∧ s (A l+1) < s 13+2+loss l ∧ s 13+2+loss l ≤ 7 := by
  let a : Seed := ⟨i,2,by omega,by decide,fun t ht => by rw [s2]; exact two_le_s_two_mul ht⟩
  let b : Seed := ⟨j,1,by omega,by decide,fun t ht => by rw [s1,Nat.one_mul]; exact weight_pos ht⟩
  let l := [b,a]
  have hl : loss l = 1 := by simp [l,a,b,loss]
  have ha : A l = (3^j+1)*(3^i+2) := by simp [l,a,b,A,Seed.a]
  obtain ⟨_,div,_,hs,_⟩ := final_step_regression i j hi hj
  rw [← ha] at div hs
  obtain ⟨T,eq⟩ := div
  have ht : s T = 5 := by rw [eq] at hs; rwa [triple] at hs
  have hu : s 13 = 3 := qOnes_s 3
  have hc : s 4 = 2 := qOnes_s 2
  refine ⟨l,rfl,rfl,?_,by omega,by omega⟩
  have fin : DChain [] (1+1) 13 (s 4) (loss []) :=
    .last (i := 1) (by decide) (by decide) (by decide)
  have both := DChain.peel (d := 0) (T := T) (i := 1) (Part.all l) (by simp [l])
    (by decide) (by decide) (by simpa using eq.symm) fin
  simpa [ht,hc,hl,show loss [] = 0 from rfl] using both

/-- Check the paper's small spacing examples by reduction in the kernel. -/
theorem spacing_regression :
    gamma 2 2 1 4 = 1001 ∧ gamma 3 4 1 6 = 5107 ∧ gamma 4 16 1 8 = 41128 := by
  decide +kernel

end IntegerComplexity.Atlas.Exponential

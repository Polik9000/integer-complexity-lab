import IntegerComplexity.Atlas2.Exponential.Regression
/-! verify2-dolni-jadro: own statement checks against the pristine build of afaa260. -/
open IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential

-- (1) elaborated statements (hypotheses read off the kernel types)
#check @DChain.last
#check @DChain.peel
#check @N_recurrence
#check @Z_recurrence
#check @Z_cut
#check @theorem_N
#check @theorem_N_at
#check @theorem_Z
#check @no_carry
#check @IntegerComplexity.Atlas.borrow
#check @compare_windows
#print Flow
#print Separated
#print loss

-- (2) thresholds evaluated by the kernel
example : gamma 2 2 1 4 = 1001 := by decide +kernel
example : gamma 3 4 1 6 = 5107 := by decide +kernel
example : gamma 4 16 1 8 = 41128 := by decide +kernel
theorem v_gamma_cx : gamma 2 3 3 5 = 1496 := by decide +kernel
example : paperPad 2 3 5 = 245 ∧ starWidth 2 3 3 245 = 750 := by decide +kernel
example : constants 3 1 [1] = [1, 2] := by decide
example : Exponential.loss [] = 0 := rfl

-- (3) own instance: PR #33 chain at separated levels (1496, 4488) satisfies
-- every hypothesis of N_recurrence; the truncated sum is 5 < 6, full sum 7.
theorem v_separated_instance :
    ∃ l : Seeds, l.map Seed.k = [4488, 1496] ∧ l.map Seed.c = [1, 2] ∧
      0 < 13 ∧ 13 < 3^3 ∧ 0 < 3 ∧ coeff l < 3^3 ∧ 2 ≤ l.length ∧
      Separated (gamma l.length 3 3 (s 13 + 1 + Exponential.loss l)) l ∧
      DChain l 0 13 7 1 ∧ s 13 + 2 + 1 ≤ 7 ∧
      s ((A l + 1) / 3) = 5 ∧ 5 < s 13 + 2 + Exponential.loss l := by
  obtain ⟨l, hc, hk, chain, -, -⟩ := final_step_chain 1496 4488 (by omega) (by omega)
  have hc' : l.map Seed.c = [1, 2] := by rw [hc]; decide
  rcases l with _ | ⟨b, _ | ⟨a, _ | ⟨x, l⟩⟩⟩
  · simp at hc'
  · simp at hc'
  rotate_left
  · simp at hc'
  simp only [List.map_cons, List.map_nil, List.cons.injEq, and_true] at hc' hk
  obtain ⟨hb, ha⟩ := hc'
  obtain ⟨hbk, hak⟩ := hk
  have hloss : Exponential.loss [b, a] = 1 := by simp [Exponential.loss, hb]
  have h13 : s 13 = 3 := qOnes_s 3
  have hsep : Separated (gamma [b, a].length 3 3 (s 13 + 1 + Exponential.loss [b, a])) [b, a] := by
    rw [hloss, h13]
    show Separated (gamma 2 3 3 5) [b, a]
    rw [v_gamma_cx]
    exact ⟨by simp only [lev]; omega, by simp only [lev]; omega, trivial⟩
  have hco : coeff [b, a] = 2 := by simp [coeff, hb, ha]
  have hN := N_recurrence (n := 3) (h := 3) (by decide) (by decide) (by decide)
    (by rw [hco]; decide) (by simp) hsep chain
  have hA : A [b, a] = (3^4488+1)*(3^1496+2) := by simp [A, Seed.a, hb, ha, hbk, hak]
  have R := final_step_regression 1496 4488 (by omega) (by omega)
  dsimp only at R
  obtain ⟨-, ⟨T, hT⟩, -, h5, -⟩ := R
  have hsT : s ((A [b, a] + 1) / 3) = 5 := by
    rw [hA, hT, Nat.mul_div_cancel_left _ (by decide), ← triple, ← hT, h5]
  exact ⟨[b, a], by simp [hbk, hak], by simp [hb, ha], by decide, by decide, by decide,
    by rw [hco]; decide, by simp, hsep, chain, hN, hsT, by rw [hloss, h13]; decide⟩

#print axioms v_gamma_cx
#print axioms v_separated_instance

import IntegerComplexity.Atlas2.Exponential.Regression
open IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential
-- each must be REJECTED
example : gamma 3 4 1 6 = 5106 := by decide +kernel
example : gamma 4 16 1 8 = 41129 := by decide +kernel
example : gamma 2 3 3 5 = 1495 := by decide +kernel
-- the truncated reading at the PR #33 levels must not be provable
example : s 13 + 2 + 1 ≤ s ((3^4488+1)*(3^1496+2)+1) := by
  have h := final_step_regression 1496 4488 (by omega) (by omega)
  dsimp only at h
  obtain ⟨-, -, -, h5, -⟩ := h
  have h13 : s 13 = 3 := qOnes_s 3
  omega

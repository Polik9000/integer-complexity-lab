import IntegerComplexity.Atlas2.TwoBlock
/-! Red team T0047: the hypotheses of the TwoBlock theorems are satisfiable (concrete instances), so the statements are
not vacuous. 26 = 1*3^3 - 1 = 2*13 (u = 2 does not divide H = 1); 32*3^2 - 6 = 282 = 2*141 with u = 2 ∣ H = 32;
3*8 + 3 = 1*3^3 (factor 3^1, c = 3). Only `decide` on small closed Nat facts; no sorry, no native_decide. -/
open IntegerComplexity.Atlas

-- Lemma 2⁻ (b), exact form, on 26 = 2*13, H = 1, c = 1, α = 0, W = 3: e = 1 and Y = 13.
example : ∃ e, 0 < e ∧ e < 2 ∧ e + 2*((13 % 3^(0+3)) / 3^0) = 3^3*(1 % 2) :=
  prod_block_neg (H := 1) (c := 1) (u := 2) (y := 13) (α := 0) (W := 3)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
-- Lemma 2⁻ (b), digit form, same instance, k = 1 (2 ≤ 3^1): 2*3 ≤ s 2 * s 13 + 2.
example : 2*3 ≤ s 2 * s ((13 % 3^(0+3)) / 3^0) + 2*1 :=
  prod_bridge_neg (H := 1) (c := 1) (u := 2) (y := 13) (α := 0) (W := 3) (k := 1)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
-- Lemma 2⁻ (a): 2*141 + 6 = 32*9, 2 ∣ 32, so 2 ∣ 6 and 141 + 3 = 16*9.
example : 2 ∣ 6 ∧ 141 + 6/2 = (32/2)*9 :=
  prod_inherit_neg (H := 32) (c := 6) (u := 2) (y := 141) (B := 9) (by decide) (by decide) (by decide)
-- factor 3^r: 3^1*8 + 3 = 1*3^3 gives 1 < 3, 3 ∣ 3, 8 + 1 = 3^2.
example : 1 < 3 ∧ 3^1 ∣ 3 ∧ 8 + 3/3^1 = 1*3^(3-1) :=
  pow_inherit_neg (H := 1) (c := 3) (r := 1) (y := 8) (K := 3) (by decide) (by decide) (by decide)
-- sum step: 5 + 21 + 1 = 1*27 gives 21 + (1 + 5) = 27.
example : 21 + (1 + 5) = 1*27 := sum_neg (H := 1) (B := 27) (c := 1) (x := 5) (y := 21) (by decide)

import IntegerComplexity.Atlas2.Width

/-! Target statement: unstable numbers are polylogarithmically frequent at every order.

Only definitions, no proofs. The proof is `many_unstable` in `Atlas2/Count.lean`.

* `C n` (`Atlas/Spec.lean`): the integer complexity ‖n‖ for `n > 0` (and `C 0 = 0`).
* `L n j = C (3^j*n) - 3*j` and `star n = min_j L n j` (`Atlas/Stable.lean`):
  the stable complexity ‖n‖_st.
* `len3 n` (`Atlas2/Width.lean`): the number of ternary digits of `n` (`len3 0 = 0`),
  so `3^(len3 n - 1) ≤ n < 3^(len3 n)` for `n > 0`. -/
namespace IntegerComplexity.Atlas

/-- `n` is unstable: `‖3^j n‖ < ‖n‖ + 3j` for some `j`, i.e. `‖n‖_st < ‖n‖`. -/
def Unstable (n : Nat) : Prop := 0 < n ∧ star n < C n

/-- For every r: for all large X there are at least (len3 X)^(r+1)/c distinct unstable numbers n ≤ X. -/
def ManyUnstable : Prop :=
  ∀ r : Nat, ∃ c X₀ : Nat, 0 < c ∧ ∀ X, X₀ ≤ X →
    ∃ l : List Nat, l.Nodup ∧ (len3 X)^(r+1) ≤ c * l.length ∧ ∀ n ∈ l, Unstable n ∧ n ≤ X

end IntegerComplexity.Atlas

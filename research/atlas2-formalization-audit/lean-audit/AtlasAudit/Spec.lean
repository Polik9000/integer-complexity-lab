import AtlasAudit.Imports

/-!
# Independent specification for the audit of PR #34

This file imports **only Mathlib** (through `AtlasAudit.Imports`). It does not import any module of
`IntegerComplexity` or `AtlasReal`. Every definition is written directly from
the mathematical statement:

* `‖n‖` is the least number of `1`s in an expression built from `1`, `+`, `*`;
* `L_j(m) = ‖3^j m‖ - 3j`, computed in `ℤ`, so no truncated subtraction occurs;
* `C_*(m) = min_{j ≥ 0} L_j(m)` (an infimum in `ℤ`);
* `K(m) = min {j ≥ 0 : L_j(m) = C_*(m)}` (an infimum in `ℕ`);
* `δ_st(m) = C_*(m) - 3 log_3 m` (real logarithm to base 3);
* `K_max(D) = sup {K(m) : m ∈ ℕ, m > 0, δ_st(m) ≤ D}` (a supremum in `ℝ`).

Junk values (`n = 0`, empty or unbounded sets) are never used by the pinned
statements: every statement either assumes `0 < m` or proves the relevant set
nonempty and bounded.
-/

namespace AtlasAudit

/-- Expressions over `1` with `+` and `*`. This is our own syntax; it is not
the type `IntegerComplexity.Expr` of PR #34. -/
inductive Tm : Type
  | one : Tm
  | plus : Tm → Tm → Tm
  | times : Tm → Tm → Tm

namespace Tm

/-- Value of an expression. -/
def val : Tm → ℕ
  | one => 1
  | plus a b => a.val + b.val
  | times a b => a.val * b.val

/-- Number of `1`s in an expression. -/
def ones : Tm → ℕ
  | one => 1
  | plus a b => a.ones + b.ones
  | times a b => a.ones + b.ones

end Tm

/-- `‖n‖`: the least number of ones of an expression with value `n`.
For `n = 0` the set is empty and `sInf ∅ = 0`; only `n > 0` is used. -/
noncomputable def cx (n : ℕ) : ℕ :=
  sInf {k : ℕ | ∃ e : Tm, e.val = n ∧ e.ones = k}

/-- `L_j(m) = ‖3^j m‖ - 3j`, as an integer. -/
noncomputable def Lj (m j : ℕ) : ℤ :=
  (cx (3 ^ j * m) : ℤ) - 3 * (j : ℤ)

/-- `C_*(m) = min_{j ≥ 0} L_j(m)`, the stable complexity. -/
noncomputable def cstar (m : ℕ) : ℤ :=
  ⨅ j : ℕ, Lj m j

/-- `K(m) = min {j ≥ 0 : L_j(m) = C_*(m)}`, the first stable index. -/
noncomputable def kst (m : ℕ) : ℕ :=
  sInf {j : ℕ | Lj m j = cstar m}

/-- `δ_st(m) = C_*(m) - 3 log_3 m`, the stable defect. -/
noncomputable def dst (m : ℕ) : ℝ :=
  (cstar m : ℝ) - 3 * Real.logb 3 (m : ℝ)

/-- The admissible indices `{K(m) : m ∈ ℕ, m > 0, δ_st(m) ≤ D}`. -/
def adm (D : ℝ) : Set ℕ :=
  {k : ℕ | ∃ m : ℕ, 0 < m ∧ dst m ≤ D ∧ kst m = k}

/-- `K_max(D) = sup {K(m) : m > 0, δ_st(m) ≤ D}`, taken in `ℝ`. -/
noncomputable def kmax (D : ℝ) : ℝ :=
  sSup ((fun k : ℕ => (k : ℝ)) '' adm D)

end AtlasAudit

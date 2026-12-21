/-!
# F5 audit: independent target statement for Theorem E

This module imports nothing beyond Lean's `Init`. It does not mention any
declaration of the audited formalization (PR #29). Everything a reader must
trust to understand the statement is on this page:

* `Fm`        formulas built from the constant 1 with `+` and `*`;
* `Fm.val`    the value of a formula;
* `Fm.size`   the number of occurrences of 1, counting repetitions;
* `IsCx n c`  `c` is the least size of a formula of value `n` (attained);
* `TargetE`   Theorem E of PR #27 (rev. 6dfb0af), all four parts.

The drop sequence is integer valued here (`Nat → Int`), so no truncated
subtraction occurs and the nonnegativity of drops is a conclusion, not an
encoding artefact. Only indices `j ≥ 1` are constrained; `d 0` is free.
-/

namespace F5Audit

/-- Formulas over the single constant 1. -/
inductive Fm : Type where
  | unit : Fm
  | sum : Fm → Fm → Fm
  | prod : Fm → Fm → Fm

/-- The value of a formula. -/
def Fm.val : Fm → Nat
  | .unit => 1
  | .sum f g => f.val + g.val
  | .prod f g => f.val * g.val

/-- The number of ones in a formula (leaves of the tree, with repetitions). -/
def Fm.size : Fm → Nat
  | .unit => 1
  | .sum f g => f.size + g.size
  | .prod f g => f.size + g.size

/-- `c` is the complexity of `n`: some formula of value `n` has size `c`,
and every formula of value `n` has size at least `c`. -/
def IsCx (n c : Nat) : Prop :=
  (∃ f : Fm, f.val = n ∧ f.size = c) ∧ ∀ f : Fm, f.val = n → c ≤ f.size

/-- Well-definedness: each positive integer has exactly one complexity;
zero has none (so the statements below are never about the value 0). -/
def TargetCx : Prop :=
  (∀ n : Nat, 0 < n → ∃ c, IsCx n c ∧ ∀ c', IsCx n c' → c' = c) ∧
  ∀ c : Nat, ¬ IsCx 0 c

/-- Theorem E, main clause: fixed affine family, one threshold for all k and all j. -/
def TargetSuff : Prop :=
  ∀ d : Nat → Int, (∀ j : Nat, 1 ≤ j → 0 ≤ d j) → (∃ H : Nat, ∀ j : Nat, H < j → d j = 0) →
    ∃ a b k₀ : Nat, 0 < a ∧ 0 < b ∧ 0 < k₀ ∧ ¬ 3 ∣ b ∧
      ∀ k : Nat, k₀ ≤ k → ∀ j : Nat, 1 ≤ j → ∀ c c' : Nat,
        IsCx (3 ^ (j - 1) * (a * 3 ^ k + b)) c →
        IsCx (3 ^ j * (a * 3 ^ k + b)) c' →
        (c : Int) + 3 - (c' : Int) = d j

/-- Theorem E, necessity: the drops of every positive integer are nonnegative
and vanish from some index on. -/
def TargetNec : Prop :=
  ∀ n : Nat, 0 < n → ∀ c : Nat → Nat, (∀ j : Nat, IsCx (3 ^ j * n) (c j)) →
    (∀ j : Nat, 1 ≤ j → 0 ≤ (c (j - 1) : Int) + 3 - (c j : Int)) ∧
    ∃ H : Nat, ∀ j : Nat, H < j → (c (j - 1) : Int) + 3 - (c j : Int) = 0

/-- Theorem E, "in particular": infinitely many realizations prime to three. -/
def TargetInf : Prop :=
  ∀ d : Nat → Int, (∀ j : Nat, 1 ≤ j → 0 ≤ d j) → (∃ H : Nat, ∀ j : Nat, H < j → d j = 0) →
    ∀ N : Nat, ∃ n : Nat, N < n ∧ ¬ 3 ∣ n ∧
      ∀ j : Nat, 1 ≤ j → ∀ c c' : Nat,
        IsCx (3 ^ (j - 1) * n) c → IsCx (3 ^ j * n) c' → (c : Int) + 3 - (c' : Int) = d j

/-- Theorem E of PR #27 in full. -/
def TargetE : Prop := TargetCx ∧ TargetSuff ∧ TargetNec ∧ TargetInf

end F5Audit

import ICLCert.KPilot.Core

/-!
# EXP-0007: optimised claim check and `Checked` pieces (definitions only; core Lean, no Mathlib)

Two changes against `Core.lean`, both proved sound in `FastSound.lean` (`kcertF_sound`):

1. **`lbF`: no Selfridge search on a table hit.** `lbK` always runs `guessK` (9 kernel `pow`s) and `selfFrom` even when
   the table lookup hits. `lbF` returns `j + 1` on a hit and computes `λ(v)` only on a miss. Any value it returns is a
   valid lower bound (a hit is a table claim, which is checked; a miss uses Selfridge), so soundness does not depend
   on the table. *Completeness* needs table entries with `j + 1 ≥ λ(m)`: the generator (`--checker fast`) raises every
   stored `j` to `jcube(m) = max {j : 3^j < m^3}` when it is smaller. Such an entry is checked by the cube rule in
   `claimChkF` at the cost of one comparison.
2. **`Checked f t`** is a one-field `structure` (an inductive `Prop`), not a definition. A piece theorem states
   `Checked (claimChkF G P) Gc0042`. The kernel cannot unfold `Checked`, so a join that receives a piece for the
   wrong subtree has to decide `Checked f A ≡ Checked f B`, which reduces to comparing the two tree literals `A`, `B`
   (fast, and false). With `allB … = true` statements, the same mismatch is resolved by *evaluating* both sides
   (EXP-0006 proof auditor: silent re-evaluation). Measured in EXP-0007 (`ICLCert/Test/AsmGuard*.lean`).
-/

namespace ICLCert.K

/-- The subtree `t` passes the check `f` (one field, so that the kernel compares `t` instead of evaluating). -/
structure Checked (f : Nat → Nat → Nat → Bool) (t : KTree) : Prop where
  ok : t.allB f = true

/-- Lower bound for `‖v‖` from table entries with key `< bound`: the stored value on a hit, else Selfridge. -/
def lbF (G : KTree) (bound v : Nat) : Nat :=
  match Nat.blt v bound with
  | true =>
    match G.find? v with
    | some (j, _) => j + 1
    | none => selfFrom (v ^ 3) 16 (startK (v ^ 3) 1)
  | false => selfFrom (v ^ 3) 16 (startK (v ^ 3) 1)

/-- `claimChk` with `lbF` in place of `lbK`. -/
def claimChkF (G P : KTree) (m j fac : Nat) : Bool :=
  let f := pairs (unpack 64 fac)
  decide (2 ≤ m) && sortedLt (f.map (·.1)) && f.all (fun pe => inP P pe.1) && fprod f == m &&
    (decide (3 ^ j < m ^ 3) ||
      (IntegerComplexity.sumsFrom (lbF G m) m j m 1 && prodsK (lbF G m) m j f))

end ICLCert.K

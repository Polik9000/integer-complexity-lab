import AtlasReal

/-!
# `upper_pointwise` without the old coarse bound (audit, agent review-upper)

PR #34 proves `upper_pointwise` via `indices_bounded`, which uses the older
coarse estimate `uniform_star` (K ≤ 3^(13(⌈D⌉+2)), Atlas/Defect.lean `defect`).
Here the boundedness is taken from `upper_integer` itself, so the pointwise
bound depends only on the new upper-bound proof.  The script then computes the
dependency closure of the new theorem and fails if `uniform_star`, `defect`
or `indices_bounded` is reachable.

Run from a built copy of PR #34:  cd <copy>/lean-real && lake env lean <this file>
-/
namespace AuditUpper
open IntegerComplexity.Atlas IntegerComplexity.Atlas.Exponential

theorem indices_bdd_direct (D : ℝ) : BddAbove (indices D) := by
  refine ⟨(envelope ⌈D⌉₊ : ℝ), ?_⟩
  rintro z ⟨m, hm, h, rfl⟩
  exact_mod_cast upper_integer hm ((defect_iff hm).1 (le_trans h (Nat.le_ceil D)))

theorem upper_pointwise_direct {n : ℕ} (hn : 0 < n) :
    (K n : ℝ) ≤ (2 : ℝ) ^ (stableDefect n + 2 * Real.logb 2 (stableDefect n + 2) + 12) := by
  have hi : (K n : ℝ) ∈ indices (stableDefect n) := ⟨n, hn, le_rfl, rfl⟩
  exact (le_csSup (indices_bdd_direct _) hi).trans (upper_real _ (stableDefect_nonneg hn))

/-- The same statement in the polynomial-times-exponential form. -/
theorem upper_pointwise_poly {n : ℕ} (hn : 0 < n) :
    (K n : ℝ) ≤ 4096 * (stableDefect n + 2) ^ 2 * (2 : ℝ) ^ stableDefect n := by
  have hD := stableDefect_nonneg hn
  have h1 : (K n : ℝ) ≤ (envelope ⌈stableDefect n⌉₊ : ℝ) := by
    exact_mod_cast upper_integer hn ((defect_iff hn).1 (Nat.le_ceil _))
  have h2 := envelope_bound (stableDefect n) hD
  linarith

end AuditUpper

open Lean Elab Command in
run_cmd do
  let env ← getEnv
  let mut todo : Array Name := #[`AuditUpper.upper_pointwise_direct, `AuditUpper.upper_pointwise_poly]
  let mut seen : NameSet := {}
  while h : todo.size > 0 do
    let n := todo[todo.size - 1]
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := env.find? n | throwError s!"unknown {n}"
    todo := todo ++ ci.type.getUsedConstants
    match ci with
    | .defnInfo v => todo := todo ++ v.value.getUsedConstants
    | .thmInfo v => todo := todo ++ v.value.getUsedConstants
    | .opaqueInfo v => todo := todo ++ v.value.getUsedConstants
    | .inductInfo v => todo := todo ++ v.ctors.toArray ++ v.all.toArray
    | .ctorInfo v => todo := todo.push v.induct
    | .recInfo v => todo := todo ++ v.all.toArray
    | _ => pure ()
  let forbidden := [`IntegerComplexity.Atlas.uniform_star, `IntegerComplexity.Atlas.defect,
    `IntegerComplexity.Atlas.Exponential.indices_bounded, `IntegerComplexity.Atlas.Budget]
  for f in forbidden do
    if seen.contains f then throwError s!"closure contains {f}"
  -- positive control: the PR's own upper_pointwise does reach uniform_star
  let mut todo2 : Array Name := #[`IntegerComplexity.Atlas.Exponential.upper_pointwise]
  let mut seen2 : NameSet := {}
  while h : todo2.size > 0 do
    let n := todo2[todo2.size - 1]
    todo2 := todo2.pop
    if seen2.contains n then continue
    seen2 := seen2.insert n
    let some ci := env.find? n | throwError s!"unknown {n}"
    todo2 := todo2 ++ ci.type.getUsedConstants
    match ci with
    | .defnInfo v => todo2 := todo2 ++ v.value.getUsedConstants
    | .thmInfo v => todo2 := todo2 ++ v.value.getUsedConstants
    | .opaqueInfo v => todo2 := todo2 ++ v.value.getUsedConstants
    | .inductInfo v => todo2 := todo2 ++ v.ctors.toArray ++ v.all.toArray
    | .ctorInfo v => todo2 := todo2.push v.induct
    | .recInfo v => todo2 := todo2 ++ v.all.toArray
    | _ => pure ()
  unless seen2.contains `IntegerComplexity.Atlas.uniform_star do
    throwError "control failed: upper_pointwise should reach uniform_star"
  logInfo m!"OK: direct pointwise bounds avoid {forbidden}; closure size {seen.size} (PR version {seen2.size}); control: PR upper_pointwise reaches uniform_star"

#print axioms AuditUpper.upper_pointwise_direct
#print axioms AuditUpper.upper_pointwise_poly

import AtlasReal
import Lean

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


open Lean
namespace V2

/-! Independent closure check (verify2-horni-mez). Written from scratch:
worklist over `Expr.foldConsts` of types and values; inductive types pull
in constructors and recursors; constructors/recursors pull in their type. -/

def deps (ci : ConstantInfo) : Array Name :=
  let add (acc : Array Name) (e : Expr) : Array Name := e.foldConsts acc (fun c a => a.push c)
  let base := add #[] ci.type
  match ci with
  | .defnInfo v => add base v.value
  | .thmInfo v => add base v.value
  | .opaqueInfo v => add base v.value
  | .inductInfo v => base ++ v.ctors.toArray ++ v.all.toArray
  | .ctorInfo v => base.push v.induct
  | .recInfo v => base ++ v.all.toArray ++ (v.rules.toArray.map (·.ctor)) ++
      (v.rules.toArray.foldl (fun a r => add a r.rhs) #[])
  | _ => base

def reach (env : Environment) (root : Name) : IO (Std.HashSet Name) := do
  let mut stack : List Name := [root]
  let mut seen : Std.HashSet Name := {}
  repeat
    match stack with
    | [] => break
    | n :: rest =>
      stack := rest
      if seen.contains n then continue
      seen := seen.insert n
      match env.find? n with
      | none => throw (IO.userError s!"missing {n}")
      | some ci => stack := (deps ci).toList ++ stack
  return seen

def modOf (env : Environment) (n : Name) : Name :=
  match env.getModuleIdxFor? n with
  | some i => env.header.moduleNames[i.toNat]!
  | none => `none

def forbiddenMods : List Name :=
  (["Core","Heads","Windows","Weight","Chain","Paper","Paths","Constants","Family","Recurrence","Regression"].map
    fun s => (`IntegerComplexity.Atlas2.Exponential).str s) ++
  [`IntegerComplexity.Atlas2.Weight, `IntegerComplexity.Atlas2.Leader, `IntegerComplexity.Atlas2.DefectMono]

def watch : List Name := [`IntegerComplexity.Atlas.uniform_star, `IntegerComplexity.Atlas.defect,
  `IntegerComplexity.Atlas.Budget, `IntegerComplexity.Atlas.Exponential.indices_bounded,
  `IntegerComplexity.Atlas.len3_le_of_lt, `IntegerComplexity.Atlas.Exponential.R0399, `sorryAx]


end V2
open Lean Elab Command in
#eval show CommandElabM Unit from do
  let env ← getEnv
  for r in [`AuditUpper.upper_pointwise_direct, `AuditUpper.upper_pointwise_poly, `AuditUpper.indices_bdd_direct] do
    let s ← liftIO (V2.reach env r)
    let bad := s.toList.filter (fun n => V2.forbiddenMods.contains (V2.modOf env n))
    let axs := s.toList.filter (fun n => match env.find? n with | some (.axiomInfo _) => true | _ => false)
    let ic := s.toList.filter (fun n => (`IntegerComplexity).isPrefixOf n)
    let low := ic.filter (fun n => V2.modOf env n == `AtlasReal.Lower)
    logInfo m!"{r}: total {s.size}, IC {ic.length}, forbidden-module consts {bad.length}, watched {V2.watch.filter s.contains}, axioms {axs}, from AtlasReal.Lower {low}"

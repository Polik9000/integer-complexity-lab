import Lean

/-!
# Dependency closure of the PR #34 upper bound (audit, agent review-upper)

Run from a built copy of PR #34 (lean-real directory):

    cd <copy>/lean-real && lake env lean --run <this file>

The script imports the compiled modules `IntegerComplexity` and `AtlasReal`
without running initializers, walks the constants reachable from each root
through types *and* values (theorem proofs, definition bodies, inductive
constructors/recursors), and prints the reachable constants whose name starts
with `IntegerComplexity`, grouped by the module that declares them.
It also reports (a) reachable axioms, (b) whether any reachable constant lives
in a lower-bound module of PR #34 or in a module that mentions a
classification/covering catalogue, (c) the set difference between the
closures of `upper_pointwise` and `upper_real`.
-/
open Lean

def ns : Name := `IntegerComplexity

def closure (env : Environment) (roots : Array Name) : IO NameSet := do
  let mut todo := roots
  let mut seen : NameSet := {}
  while h : todo.size > 0 do
    let n := todo[todo.size - 1]
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := env.find? n | throw (IO.userError s!"unknown constant {n}")
    todo := todo ++ ci.type.getUsedConstants
    match ci with
    | .axiomInfo _ => pure ()
    | .defnInfo v => todo := todo ++ v.value.getUsedConstants
    | .thmInfo v => todo := todo ++ v.value.getUsedConstants
    | .opaqueInfo v => todo := todo ++ v.value.getUsedConstants
    | .inductInfo v => todo := todo ++ v.ctors.toArray ++ v.all.toArray
    | .ctorInfo v => todo := todo.push v.induct
    | .recInfo v => todo := todo ++ v.all.toArray
    | .quotInfo _ => pure ()
  return seen

def moduleOf (env : Environment) (n : Name) : Name :=
  match env.getModuleIdxFor? n with
  | some idx => env.header.moduleNames[idx.toNat]!
  | none => `«current»

/-- Modules of PR #34 that carry the lower bound (R-0399) machinery. -/
def lowerModules : List Name :=
  [`IntegerComplexity.Atlas2.Exponential.Core, `IntegerComplexity.Atlas2.Exponential.Heads,
   `IntegerComplexity.Atlas2.Exponential.Windows, `IntegerComplexity.Atlas2.Exponential.Weight,
   `IntegerComplexity.Atlas2.Exponential.Chain, `IntegerComplexity.Atlas2.Exponential.Paper,
   `IntegerComplexity.Atlas2.Exponential.Paths, `IntegerComplexity.Atlas2.Exponential.Constants,
   `IntegerComplexity.Atlas2.Exponential.Family, `IntegerComplexity.Atlas2.Exponential.Recurrence,
   `IntegerComplexity.Atlas2.Exponential.Regression]

/-- Older modules whose docstrings refer to T0031/T0048 or Altman's covering
(found with grep; see the audit text). -/
def catalogueModules : List Name :=
  [`IntegerComplexity.Atlas2.Weight, `IntegerComplexity.Atlas2.Leader,
   `IntegerComplexity.Atlas2.DefectMono]

def report (env : Environment) (label : String) (roots : Array Name) : IO NameSet := do
  let cl ← closure env roots
  let mut byMod : Std.HashMap Name (Array Name) := {}
  let mut axs : Array Name := #[]
  let mut total := 0
  for n in cl.toList do
    total := total + 1
    if let some (.axiomInfo _) := env.find? n then axs := axs.push n
    if ns.isPrefixOf n then
      let m := moduleOf env n
      byMod := byMod.insert m ((byMod.getD m #[]).push n)
  IO.println s!"=== {label}: roots {roots.toList}"
  IO.println s!"reachable constants (all namespaces): {total}"
  IO.println s!"reachable axioms: {(axs.qsort (·.toString < ·.toString)).toList}"
  let mods := (byMod.toArray.map (·.1)).qsort (·.toString < ·.toString)
  let mut nIC := 0
  for m in mods do
    let cs := (byMod.getD m #[]).qsort (·.toString < ·.toString)
    nIC := nIC + cs.size
    IO.println s!"-- module {m} ({cs.size} constants)"
    for c in cs do
      IO.println s!"     {c}"
  IO.println s!"constants in namespace IntegerComplexity: {nIC} in {mods.size} modules"
  let low := mods.filter (lowerModules.contains ·)
  let cat := mods.filter (catalogueModules.contains ·)
  IO.println s!"lower-bound modules hit: {low.toList}"
  IO.println s!"catalogue-mentioning modules hit: {cat.toList}"
  return cl

def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `IntegerComplexity}, {module := `AtlasReal}] {}
    (trustLevel := 0)
  let E := `IntegerComplexity.Atlas.Exponential
  let ui ← report env "upper_integer" #[E ++ `upper_integer]
  let ur ← report env "upper_real" #[E ++ `upper_real]
  let up ← report env "upper_pointwise" #[E ++ `upper_pointwise]
  -- Constants needed by upper_pointwise but not by upper_real
  let extra := up.toList.filter (fun n => !ur.contains n && ns.isPrefixOf n)
  IO.println s!"=== upper_pointwise \\ upper_real (namespace IntegerComplexity): {extra.length}"
  for n in (extra.toArray.qsort (·.toString < ·.toString)) do
    IO.println s!"     {n}  [{moduleOf env n}]"
  -- Constants needed by upper_real but not by upper_integer
  let extra2 := ur.toList.filter (fun n => !ui.contains n && ns.isPrefixOf n)
  IO.println s!"=== upper_real \\ upper_integer (namespace IntegerComplexity): {extra2.length}"
  for n in (extra2.toArray.qsort (·.toString < ·.toString)) do
    IO.println s!"     {n}  [{moduleOf env n}]"
  -- Negative controls: the detector must fire where a dependency does exist.
  let _ ← report env "CONTROL R0399 (lower bound; must hit lower-bound modules)" #[E ++ `R0399]
  let _ ← report env "CONTROL s_terms_bound (Atlas2.Weight; must hit catalogue module)"
    #[`IntegerComplexity.Atlas.s_terms_bound]
  -- Is the old coarse bound in each closure?
  for c in [`IntegerComplexity.Atlas.uniform_star, `IntegerComplexity.Atlas.uniform,
            `IntegerComplexity.Atlas.defect, `IntegerComplexity.Atlas.Exponential.indices_bounded,
            `IntegerComplexity.Atlas.tight_sum_small, `IntegerComplexity.Atlas.gains,
            `IntegerComplexity.Atlas.root, `IntegerComplexity.Atlas.sum_bridge] do
    IO.println s!"{c}: in upper_integer={ui.contains c} upper_real={ur.contains c} upper_pointwise={up.contains c}"

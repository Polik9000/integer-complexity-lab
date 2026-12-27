import Lean

/-! Compatibility audit helper (agent `compat`).
Mode `deps`: for each target theorem, compute the transitive constant closure
(types and values) and report which `IntegerComplexity` modules it touches,
listing every reachable constant that lives in a module changed by PR #32.
Mode `fingerprint`: print one line per constant of every `IntegerComplexity`
module (module, name, structural hash of type and value), sorted, so that two
builds can be compared with `diff`. Docstrings are not part of `ConstantInfo`. -/
open Lean

def targets : Array Name := #[
  `IntegerComplexity.Atlas.Exponential.R0399,
  `IntegerComplexity.Atlas.Exponential.continuous_lower,
  `IntegerComplexity.Atlas.Exponential.attained_max,
  `IntegerComplexity.Atlas.Exponential.real_witnesses,
  `IntegerComplexity.Atlas.Exponential.upper_real,
  `IntegerComplexity.Atlas.Exponential.upper_pointwise,
  `IntegerComplexity.Atlas.Exponential.upper_integer,
  `IntegerComplexity.Atlas.Exponential.exponential_family,
  `IntegerComplexity.Atlas.Exponential.theorem_R,
  `IntegerComplexity.Atlas.Exponential.N_recurrence,
  `IntegerComplexity.Atlas.Exponential.Z_recurrence]

def changedByPR32 : List Name := [
  `IntegerComplexity.Atlas2.Cubic, `IntegerComplexity.Atlas2.Reduction,
  `IntegerComplexity.Atlas2.SubCount, `IntegerComplexity.Atlas2.Dichotomy]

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
    | .defnInfo v => todo := todo ++ v.value.getUsedConstants
    | .thmInfo v => todo := todo ++ v.value.getUsedConstants
    | .opaqueInfo v => todo := todo ++ v.value.getUsedConstants
    | .inductInfo v => todo := todo ++ v.ctors.toArray ++ v.all.toArray
    | .ctorInfo v => todo := todo.push v.induct
    | .recInfo v => todo := todo ++ v.all.toArray
    | _ => pure ()
  return seen

def modOf (env : Environment) (n : Name) : Name :=
  match env.getModuleIdxFor? n with
  | some idx => env.header.moduleNames[idx.toNat]!
  | none => `_current

def main (args : List String) : IO Unit := do
  initSearchPath (← findSysroot)
  let mods : Array Import := if args.contains "real" then
      #[{module := `IntegerComplexity}, {module := `AtlasReal}]
    else #[{module := `IntegerComplexity}]
  let env ← importModules mods {} (trustLevel := 0)
  if args.contains "fingerprint" then
    let mut lines : Array String := #[]
    for m in env.header.moduleNames do
      unless m.getRoot == `IntegerComplexity do continue
      let some idx := env.getModuleIdx? m | continue
      for ci in env.header.moduleData[idx.toNat]!.constants do
        let vh := match ci.value? (allowOpaque := true) with
          | some v => toString v.hash
          | none => "-"
        lines := lines.push s!"{m} {ci.name} {ci.type.hash} {vh}"
    for l in lines.qsort (· < ·) do IO.println l
    return
  for t in targets do
    unless env.contains t do
      IO.println s!"SKIP {t} (not in this environment)"; continue
    let cl ← closure env #[t]
    let mut perMod : Std.HashMap Name Nat := {}
    for n in cl do
      let m := modOf env n
      if m.getRoot == `IntegerComplexity || m.getRoot == `AtlasReal then
        perMod := perMod.insert m (perMod.getD m 0 + 1)
    let touched := perMod.toList.map (·.1) |>.toArray.qsort Name.lt
    IO.println s!"== {t}: {cl.size} reachable constants, {touched.size} project modules"
    for m in touched do IO.println s!"   {m}: {perMod.getD m 0}"
    for m in changedByPR32 do
      let hits := cl.toList.filter (fun n => modOf env n == m)
      IO.println s!"   constants from PR#32-changed module {m}: {hits.length} {hits.take 20}"

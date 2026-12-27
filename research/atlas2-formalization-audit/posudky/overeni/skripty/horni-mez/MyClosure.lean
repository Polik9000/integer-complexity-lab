import Lean
open Lean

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

def report (env : Environment) (root : Name) : IO Unit := do
  let s ← reach env root
  let ic := s.toList.filter (fun n => (`IntegerComplexity).isPrefixOf n)
  let mods := (ic.map (modOf env)).eraseDups
  let axs := s.toList.filter (fun n => match env.find? n with | some (.axiomInfo _) => true | _ => false)
  let bad := s.toList.filter (fun n => forbiddenMods.contains (modOf env n))
  let badMods := (bad.map (modOf env)).eraseDups
  IO.println s!"ROOT {root}: total {s.size}, IntegerComplexity.* {ic.length}, modules {mods.length}"
  IO.println s!"  modules: {mods.toArray.qsort (fun a b => a.toString < b.toString)}"
  IO.println s!"  axioms: {axs.toArray.qsort (fun a b => a.toString < b.toString)}"
  IO.println s!"  constants from forbidden modules: {bad.length} in {badMods}"
  IO.println s!"  watched names present: {watch.filter s.contains}"

def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `IntegerComplexity}, {module := `AtlasReal}] {} (trustLevel := 0)
  -- sanity: every forbidden module is actually loaded
  for m in forbiddenMods do
    unless env.header.moduleNames.contains m do IO.println s!"WARNING module not loaded: {m}"
  let E := `IntegerComplexity.Atlas.Exponential
  for r in [E ++ `upper_integer, E ++ `weight_and_valuation, E ++ `upper_ceil, E ++ `envelope_bound,
            E ++ `upper_real, E ++ `upper_pointwise,
            -- negative controls: must hit forbidden modules
            E ++ `R0399, `IntegerComplexity.Atlas.leader_no_three, `IntegerComplexity.Atlas.s_terms_bound, `IntegerComplexity.Atlas.s_two_terms] do
    if env.contains r then report env r else IO.println s!"(not found: {r})"

def main2 : IO Unit := pure ()

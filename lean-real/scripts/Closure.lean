import Lean

/-! Inspect the compiled modules without running their initializers. Following
the worklist in lean-cert/scripts/AxiomCheck.lean, visit the union of the
closures once. This includes private and generated theorem declarations. -/
open Lean

def selected (m : Name) : Bool :=
  (`IntegerComplexity.Atlas2.Exponential).isPrefixOf m || m.getRoot == `AtlasReal

def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `IntegerComplexity}, {module := `AtlasReal}] {}
    (trustLevel := 0)
  let mut todo : Array Name := #[]
  let mut modules := 0
  let mut thms := 0
  for m in env.header.moduleNames do
    unless selected m do continue
    let some idx := env.getModuleIdx? m | throw (IO.userError s!"missing module {m}")
    modules := modules + 1
    let mut count := 0
    for ci in env.header.moduleData[idx.toNat]!.constants do
      match ci with
      | .thmInfo _ => count := count + 1
      | .axiomInfo _ => throw (IO.userError s!"new axiom {ci.name}")
      | _ => pure ()
      unless ci.isUnsafe do todo := todo.push ci.name
    IO.println s!"{m}: {count} theorem declarations"
    thms := thms + count
  if modules < 15 || thms == 0 then throw (IO.userError "incomplete module set")
  let mut seen : NameSet := {}
  let mut axs : NameSet := {}
  while h : todo.size > 0 do
    let n := todo[todo.size - 1]
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := env.find? n | throw (IO.userError s!"unknown constant {n}")
    if ci.isUnsafe then throw (IO.userError s!"unsafe dependency {n}")
    todo := todo ++ ci.type.getUsedConstants
    match ci with
    | .axiomInfo _ => axs := axs.insert n
    | .defnInfo v => todo := todo ++ v.value.getUsedConstants
    | .thmInfo v => todo := todo ++ v.value.getUsedConstants
    | .opaqueInfo v => todo := todo ++ v.value.getUsedConstants
    | .inductInfo v => todo := todo ++ v.ctors.toArray ++ v.all.toArray
    | .ctorInfo v => todo := todo.push v.induct
    | .recInfo v => todo := todo ++ v.all.toArray
    | .quotInfo _ => pure ()
  IO.println s!"{modules} modules, {thms} theorem declarations, {seen.size} reachable constants"
  IO.println s!"reachable axioms {axs.toList}"
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  unless axs.size == allowed.length && allowed.all axs.contains do
    throw (IO.userError "unexpected axiom closure")

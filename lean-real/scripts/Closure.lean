import Lean
import Lean.Replay

/-! Inspect the compiled modules without running their initializers. Following
the worklist in lean-cert/scripts/AxiomCheck.lean, visit the union of the
closures once. This includes private and generated theorem declarations. -/
open Lean

def selected (m : Name) : Bool :=
  (`IntegerComplexity.Atlas2.Exponential).isPrefixOf m || m.getRoot == `AtlasReal

def closure (env : Environment) (roots : Array Name) (allowed : List Name) :
    IO (Std.HashMap Name ConstantInfo) := do
  let mut todo := roots
  let mut seen : NameSet := {}
  let mut axs : NameSet := {}
  let mut decls : Std.HashMap Name ConstantInfo := {}
  while h : todo.size > 0 do
    let n := todo[todo.size - 1]
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := env.find? n | throw (IO.userError s!"unknown constant {n}")
    if ci.isUnsafe then throw (IO.userError s!"unsafe dependency {n}")
    if ci.isPartial then throw (IO.userError s!"partial dependency {n}")
    decls := decls.insert n ci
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
  IO.println s!"reachable axioms {axs.toList}"
  unless axs.size == allowed.length && allowed.all axs.contains do
    throw (IO.userError s!"unexpected axiom closure, expected {allowed}")
  return decls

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
      unless ci.isUnsafe || ci.isPartial do todo := todo.push ci.name
    IO.println s!"{m}: {count} theorem declarations"
    thms := thms + count
  if modules < 16 || thms == 0 then throw (IO.userError "incomplete module set")
  -- This constructive regression uses a strict subset of the three
  -- axioms required by the repository's exact three-axiom checker.
  let regression := `IntegerComplexity.Atlas.Exponential.final_step_chain
  discard <| closure env #[regression] [``propext, ``Quot.sound]
  IO.println s!"OK   {regression}: exact two-axiom check"

  let decls ← closure env todo [``propext, ``Classical.choice, ``Quot.sound]
  IO.println s!"{modules} modules, {thms} theorem declarations, {decls.size} reachable constants"

  -- Like leanchecker --from-export, add the quotient package just once.
  -- Replay the *whole* reachable subgraph, including dependencies in Mathlib.
  let extra := [`Quot.mk, `Quot.lift, `Quot.ind]
  let input := extra.foldl (fun ds n => ds.erase n) decls
  let checked ← (← mkEmptyEnvironment).toKernelEnv.replay input
  for (n, ci) in decls do
    let some fresh := checked.find? n | throw (IO.userError s!"not replayed: {n}")
    if fresh != ci then throw (IO.userError s!"declaration mismatch: {n}")
  IO.println s!"empty kernel replay: {decls.size} declarations match"

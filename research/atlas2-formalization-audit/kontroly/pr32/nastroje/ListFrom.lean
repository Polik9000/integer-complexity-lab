import Lean
/-! List the constants of given modules reachable from a target (agent `compat`).
Usage: lake env lean --run ListFrom.lean <target> <module>... -/
open Lean

partial def closure (env : Environment) (roots : Array Name) : IO NameSet := do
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

def main (args : List String) : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `IntegerComplexity}, {module := `AtlasReal}] {} (trustLevel := 0)
  match args with
  | t :: ms =>
    let cl ← closure env #[t.toName]
    for m in ms do
      let hits := cl.toList.filter fun n =>
        match env.getModuleIdxFor? n with
        | some i => env.header.moduleNames[i.toNat]! == m.toName
        | none => false
      let names := hits.toArray.qsort Name.lt
      IO.println s!"{t} -> {m}: {names.size} {names.toList}"
  | _ => throw (IO.userError "usage")

import Lean
/-! verify2-dolni-jadro: closure of R0399 (lean-real) and probes. Own script. -/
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

def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `IntegerComplexity}, {module := `AtlasReal}] {} (trustLevel := 0)
  let E := `IntegerComplexity.Atlas.Exponential
  for root in [`R0399, `continuous_lower, `attained_max, `real_R, `integer_budget] do
    let S ← closure env #[E ++ root]
    IO.println s!"== root {root}: closure size {S.size}"
    let probes := [`DChain, `N_recurrence, `Z_recurrence, `Z_cut, `Windows, `unshift,
      `final_step_chain, `final_step_regression, `spacing_regression, `integer_budget,
      `exponential_family, `theorem_R, `R_at, `theorem_N, `theorem_N_at, `theorem_Z,
      `no_carry, `compare_windows, `addend, `Separated, `gamma, `paperPad, `starWidth,
      `paper_layout, `lemma_P, `lemma_F, `below_wrap, `Route, `Flow, `loss, `choose_levels]
    let mut line := ""
    for p in probes do
      line := line ++ s!"{p}={S.contains (E ++ p)} "
    IO.println line
    let mut ax := ""
    for q in [`sorryAx, `Classical.choice, `propext, `Quot.sound, `Lean.ofReduceBool, `Lean.trustCompiler] do
      ax := ax ++ s!"{q}={S.contains q} "
    IO.println ax
    -- which modules of the Exponential package contribute
    for m in env.header.moduleNames do
      unless (`IntegerComplexity.Atlas2.Exponential).isPrefixOf m || m.getRoot == `AtlasReal do continue
      let some idx := env.getModuleIdx? m | continue
      let cs := env.header.moduleData[idx.toNat]!.constants
      let inS := cs.filter (fun ci => S.contains ci.name)
      IO.println s!"  module {m}: {inS.size}/{cs.size} constants in closure"

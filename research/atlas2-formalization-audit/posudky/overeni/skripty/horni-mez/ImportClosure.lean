import Lean
open Lean
def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `IntegerComplexity.Atlas2.Exponential.Packing}] {} (trustLevel := 0)
  let ms := env.header.moduleNames.filter (fun m => (`IntegerComplexity).isPrefixOf m)
  IO.println s!"{ms.size} project modules: {ms}"

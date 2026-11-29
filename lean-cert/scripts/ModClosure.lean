import Lean

/-!
# EXP-0007: the project modules in the import closure, read from the `.olean` headers

    lake env lean --run scripts/ModClosure.lean MOD ...

Prints, one per line and sorted, every module in the import closure of `MOD ...` whose name starts with `ICLCert`,
`ICLCertCore` or `IntegerComplexity`, as recorded in the compiled `.olean` files (round-2 finding: a regex over the
sources missed `import X -- comment` and imports after block comments). Used for the `leanchecker` module list.
`scripts/closure.py` (source-based) is kept as a cross-check; the audit requires both lists to agree.
-/

open Lean

def project (n : Name) : Bool :=
  let r := n.getRoot
  r == `ICLCert || r == `ICLCertCore || r == `IntegerComplexity

def main (args : List String) : IO UInt32 := do
  initSearchPath (← findSysroot)
  let env ← importModules (args.toArray.map fun m => { module := m.toName }) {} (trustLevel := 0)
  let ms := env.header.moduleNames.filter project |>.map toString |>.qsort (· < ·)
  for m in ms do IO.println m
  return 0

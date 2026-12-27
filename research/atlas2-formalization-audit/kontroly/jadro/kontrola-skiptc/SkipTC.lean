import Lean
open Lean Elab Command

/-! Negative control for external kernel checkers (NOT part of any proof).
`SkipTC.bad : False` is added with the ill-typed proof `True.intro`
while `debug.skipKernelTC` is on, so Lean's kernel never sees it.
`SkipTC.uses_bad` is then checked normally and depends on it. -/

def badDecl : Declaration :=
  .thmDecl { name := `SkipTC.bad, levelParams := [], type := mkConst ``False,
             value := mkConst ``True.intro }

set_option debug.skipKernelTC true in
run_cmd liftCoreM (addDecl badDecl)

theorem SkipTC.uses_bad : 1 = 2 := SkipTC.bad.elim

#print axioms SkipTC.uses_bad

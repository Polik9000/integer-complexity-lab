import Lean

/-!
# EXP-0007: exact axiom whitelist check (fails the build on any deviation)

    lake env lean --run scripts/AxiomCheck.lean MOD1 MOD2 ... -- CONST1 CONST2 ... [CONST:=TYPECONST ...] [TARGET=N/B ...]

Imports the listed modules from their `.olean` files with `Lean.importModules`, then, for every listed constant,
walks the dependency closure itself (types and values of every reachable constant, constructors of inductives) and
requires the set of reachable axioms to be **exactly** `{propext, Classical.choice, Quot.sound}`. `C:=T` additionally
requires the type of `C` to be literally the constant `T` (used for the pinned audit theorems
`ICLCert.Audit.final… : ICLCert.Audit.Target…`). `T=N/B` checks a pinned target definition itself (EXP-0007, Lean
specialist F4): `T` is declared in module `ICLCert.Audit.Target`, that module imports exactly `Init` and
`IntegerComplexity.Basic`, `IntegerComplexity.LowerBound` is declared in `IntegerComplexity.Basic`, and the value of `T`
is literally `IntegerComplexity.LowerBound N B` with plain `instOfNatNat` numerals. `C#H` requires the structural
fingerprint (`Expr.hash` of type and value; for an inductive also of every constructor type) of `C` to equal `H`; `C#?`
prints it. Used to pin `IntegerComplexity.LowerBound`, `Expr`, `Expr.eval`, `Expr.ones` against a reviewed build
(round-2 R2-1: a shadowed `Basic.olean` could otherwise weaken them). Exit code 0 iff every check passes.

Why not `#print axioms`: it is a command elaborated inside the importing file, and an imported module can replace its
elaborator (EXP-0006 attack A6). `importModules` does not run imported `initialize` blocks or elaborators, and this file
uses no command from the imported environment. What this check does **not** cover: declarations that were added to an
`.olean` without kernel checking (EXP-0006 attacks A1/A2/A7) — that is the job of the kernel replay (`leanchecker`) and
of the external checkers (nanoda, con-leche) on an export. It also trusts the `.olean` reader.
-/

open Lean

def whitelist : List Name := [``propext, ``Classical.choice, ``Quot.sound]

/-- Reachable axioms (and unsafe constants) of `c`, by an explicit worklist over the environment. -/
partial def closure (env : Environment) (c : Name) : Except String (NameSet × NameSet) := do
  let mut seen : NameSet := {}
  let mut axs : NameSet := {}
  let mut unsafes : NameSet := {}
  let mut todo : Array Name := #[c]
  while h : todo.size > 0 do
    let n := todo[todo.size - 1]
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let some ci := env.find? n | throw s!"constant {n} (reachable from {c}) is not in the environment"
    if ci.isUnsafe then unsafes := unsafes.insert n
    let mut es : Array Expr := #[ci.type]
    match ci with
    | .axiomInfo _ => axs := axs.insert n
    | .defnInfo v => es := es.push v.value
    | .thmInfo v => es := es.push v.value
    | .opaqueInfo v => es := es.push v.value
    | .inductInfo v => todo := todo ++ v.ctors.toArray ++ v.all.toArray
    | .ctorInfo v => todo := todo.push v.induct
    | .recInfo v => todo := todo ++ v.all.toArray
    | .quotInfo _ => pure ()
    for e in es do
      todo := todo ++ e.getUsedConstants
  return (axs, unsafes)

/-- `@OfNat.ofNat Nat (lit n) (instOfNatNat (lit n))`, the elaborated form of a `Nat` numeral. -/
def natNumeral (n : Nat) : Expr :=
  mkApp3 (mkConst ``OfNat.ofNat [0]) (mkConst ``Nat) (mkRawNatLit n) (mkApp (mkConst ``instOfNatNat) (mkRawNatLit n))

def moduleOf (env : Environment) (n : Name) : Option Name :=
  (env.getModuleIdxFor? n).bind fun i => env.header.moduleNames[i.toNat]?

def checkTarget (env : Environment) (t : Name) (N B : Nat) : List String := Id.run do
  let mut errs : List String := []
  match env.find? t with
  | some (.defnInfo v) =>
    if v.type != mkSort 0 then errs := errs ++ [s!"{t} is not a Prop"]
    if v.value != mkApp2 (mkConst `IntegerComplexity.LowerBound) (natNumeral N) (natNumeral B) then
      errs := errs ++ [s!"{t} := {v.value}, expected IntegerComplexity.LowerBound {N} {B}"]
    if !v.levelParams.isEmpty then errs := errs ++ [s!"{t} has universe parameters"]
  | _ => errs := errs ++ [s!"{t} is not a definition"]
  if moduleOf env t != some `ICLCert.Audit.Target then errs := errs ++ [s!"{t} is not declared in ICLCert.Audit.Target"]
  if moduleOf env `IntegerComplexity.LowerBound != some `IntegerComplexity.Basic then
    errs := errs ++ ["IntegerComplexity.LowerBound is not declared in IntegerComplexity.Basic"]
  match env.getModuleIdx? `ICLCert.Audit.Target with
  | some i =>
    let imps := (env.header.moduleData[i.toNat]!.imports.map (·.module)).toList
    if (imps.mergeSort (·.toString < ·.toString)).eraseDups != [`Init, `IntegerComplexity.Basic] then
      errs := errs ++ [s!"ICLCert.Audit.Target imports {imps}, expected exactly [Init, IntegerComplexity.Basic]"]
  | none => errs := errs ++ ["module ICLCert.Audit.Target is not loaded"]
  return errs

/-- Structural fingerprint of a constant: type, value (definitions/theorems) and constructor types (inductives). -/
def fingerprint (env : Environment) (c : Name) : Option UInt64 := do
  let ci ← env.find? c
  let mut h := mixHash (hash ci.type) (hash ci.levelParams)
  match ci with
  | .defnInfo v => h := mixHash h (hash v.value)
  | .thmInfo v => h := mixHash h (hash v.value)
  | .inductInfo v =>
    for k in v.ctors do
      let some ki := env.find? k | none
      h := mixHash h (mixHash (hash k) (hash ki.type))
  | _ => pure ()
  return h

def main (args : List String) : IO UInt32 := do
  let (mods, rest) := args.span (· != "--")
  let consts := rest.drop 1
  if mods.isEmpty || consts.isEmpty then
    IO.eprintln "usage: lean --run scripts/AxiomCheck.lean MOD ... -- CONST[:=TYPECONST] ..."
    return 2
  initSearchPath (← findSysroot)
  let env ← importModules (mods.toArray.map fun m => { module := m.toName }) {} (trustLevel := 0)
  let wl := whitelist.foldl (·.insert ·) ({} : NameSet)
  let mut bad := 0
  for spec in consts do
    if let [c, hs] := spec.splitOn "#" then
      match fingerprint env c.toName with
      | none => IO.println s!"FAIL {c}: not found"; bad := bad + 1
      | some h =>
        if hs == "?" then IO.println s!"FP   {c}#{h}"
        else if toString h == hs then IO.println s!"OK   {c}: fingerprint {h}"
        else IO.println s!"FAIL {c}: fingerprint {h}, expected {hs}"; bad := bad + 1
      continue
    if let [t, nb] := spec.splitOn "=" then
      if let [n, b] := nb.splitOn "/" then
        if !spec.contains ':' then
          match n.toNat?, b.toNat? with
          | some n, some b =>
            let errs := checkTarget env t.toName n b
            if errs.isEmpty then IO.println s!"OK   {t} := LowerBound {n} {b} (pinned target definition)"
            else for e in errs do IO.println s!"FAIL {e}"
            if !errs.isEmpty then bad := bad + 1
          | _, _ => IO.println s!"FAIL bad target spec {spec}"; bad := bad + 1
          continue
    let (cs, ty?) := match spec.splitOn ":=" with
      | [a, b] => (a, some b.toName)
      | _ => (spec, none)
    let c := cs.toName
    match closure env c with
    | .error e => IO.println s!"FAIL {c}: {e}"; bad := bad + 1
    | .ok (axs, uns) =>
      let got := axs.toList.map toString |>.toArray.qsort (· < ·)
      let exact := axs.size == wl.size && wl.toList.all axs.contains
      if !exact then
        IO.println s!"FAIL {c}: axioms {got}, expected exactly {whitelist}"; bad := bad + 1
      else if !uns.isEmpty then
        IO.println s!"FAIL {c}: depends on unsafe constants {uns.toList}"; bad := bad + 1
      else
        IO.println s!"OK   {c}: axioms {got}"
      if let some t := ty? then
        match env.find? c with
        | some ci =>
          if ci.type == mkConst t then IO.println s!"OK   {c} : {t} (pinned type)"
          else IO.println s!"FAIL {c}: type is {ci.type}, expected the pinned constant {t}"; bad := bad + 1
        | none => pure ()
  IO.println s!"axiom check: {consts.length - bad}/{consts.length} OK"
  return if bad == 0 then 0 else 1

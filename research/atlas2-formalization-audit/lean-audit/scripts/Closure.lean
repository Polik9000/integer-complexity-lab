import Lean
import Lean.Replay

/-!
# Closure audit of the independent restatement (`AtlasAudit`)

Adapted from `lean-real/scripts/Closure.lean` of PR #34. Run with

    lake env lean --run scripts/Closure.lean

The compiled modules are imported with `importModules` (no initializers, no
elaborators of the imported environment are run). Then:

1. every module whose root is `AtlasAudit` is listed with its number of
   theorem declarations; a new `axiom` in these modules is an error;
2. starting from **all** constants declared in the `AtlasAudit` modules
   (all theorems, including private and generated ones, and all definitions),
   the dependency closure is walked (types, values, constructors, recursors);
   its set of axioms must be exactly `{propext, Classical.choice, Quot.sound}`;
3. independence checks (see `README.md`):
   * no pinned theorem except `kmax_eq` reaches (anywhere in its full closure)
     the supremum layer of PR #34 (`Kmax`, `indices`, `indices_bounded`,
     `R0399`, `attained_max`, `upper_ceil`, `upper_real`, ...), the coarse bound
     `uniform_star`/`pow_conv`, or our own `kmax_eq`;
   * except `seeds` (through `real_R`), no pinned theorem reaches PR #34's
     `defect_iff`;
   * the sup-free theorems do not use any constant whose name contains `sSup`
     or `iSup`, nor `kmax`/`adm`, in the part of their closure that lies inside
     `AtlasAudit` (the closure is not expanded past non-`AtlasAudit` constants,
     because Mathlib's construction of `Real.log` uses suprema internally);
   * positive checks: the closures contain the intended PR #34 inputs
     (`upper_integer`, `exponential_family`, `real_R`) and our own sup-free
     theorems (`upper_all`, `lower_witnesses`, `adm_bdd`, `adm_nonempty`);
   * for information, the `IntegerComplexity` modules reached by `upper_all`,
     `lower_witnesses` and `seeds` are printed;
4. the whole closure (including the Mathlib part) is replayed into an empty
   kernel environment and every replayed declaration is compared with the
   imported one.
-/
open Lean

def auditModule (env : Environment) (n : Name) : Option Name :=
  (env.getModuleIdxFor? n).bind fun i => env.header.moduleNames[i.toNat]?

def isAudit (env : Environment) (n : Name) : Bool :=
  match auditModule env n with
  | some m => m.getRoot == `AtlasAudit
  | none => false

/-- Direct dependencies of a constant, as in the PR #34 worklist. -/
def deps (ci : ConstantInfo) : Array Name :=
  let base := ci.type.getUsedConstants
  match ci with
  | .defnInfo v => base ++ v.value.getUsedConstants
  | .thmInfo v => base ++ v.value.getUsedConstants
  | .opaqueInfo v => base ++ v.value.getUsedConstants
  | .inductInfo v => base ++ v.ctors.toArray ++ v.all.toArray
  | .ctorInfo v => base.push v.induct
  | .recInfo v => base ++ v.all.toArray
  | .axiomInfo _ => base
  | .quotInfo _ => base

/-- Dependency closure of `roots`. Constants with `expand n = false` are
recorded but not expanded. -/
def walk (env : Environment) (roots : Array Name) (expand : Name → Bool := fun _ => true) :
    IO (Std.HashMap Name ConstantInfo) := do
  let mut todo := roots
  let mut decls : Std.HashMap Name ConstantInfo := {}
  while h : todo.size > 0 do
    let n := todo[todo.size - 1]
    todo := todo.pop
    if decls.contains n then continue
    let some ci := env.find? n | throw (IO.userError s!"unknown constant {n}")
    if ci.isUnsafe then throw (IO.userError s!"unsafe dependency {n}")
    if ci.isPartial then throw (IO.userError s!"partial dependency {n}")
    decls := decls.insert n ci
    if expand n then todo := todo ++ deps ci
  return decls

def axiomsOf (decls : Std.HashMap Name ConstantInfo) : List Name :=
  (decls.fold (fun acc n ci => match ci with | .axiomInfo _ => n :: acc | _ => acc) []).mergeSort
    (fun a b => a.toString ≤ b.toString)

def audit (s : String) : Name := .str `AtlasAudit s
def pr34 (s : String) : Name := .str `IntegerComplexity.Atlas.Exponential s

def pinned : List String :=
  ["cx_eq_C", "cstar_eq_star", "kst_eq_K", "dst_eq", "kmax_eq", "small_values", "dst_nonneg",
   "dst_le_iff", "kst_le_iff", "adm_neg", "adm_nonempty", "adm_bdd", "lower_witnesses",
   "main_lower", "main_lower_rpow", "upper_all", "upper_point", "main_upper", "kmax_attained",
   "kmax_attained_big", "seeds"]

/-- The supremum layer and the coarse boundedness proof of PR #34. -/
def forbidden : List Name :=
  ["Kmax", "indices", "indices_bounded", "R0399", "continuous_lower", "attained_max",
   "real_witnesses", "upper_ceil", "envelope_bound", "upper_real", "upper_pointwise",
   "stableDefect_nonneg"].map pr34 ++
  [`IntegerComplexity.Atlas.uniform_star, `IntegerComplexity.Atlas.pow_conv, audit "kmax_eq"]

/-- Theorems whose proof must not involve any supremum. -/
def supFree : List String :=
  ["cx_eq_C", "cstar_eq_star", "kst_eq_K", "dst_eq", "small_values", "dst_nonneg", "dst_le_iff",
   "kst_le_iff", "lower_witnesses", "upper_all", "upper_point", "seeds"]

/-- Required members of the (AtlasAudit-local) closure. -/
def required : List (String × List Name) :=
  [("upper_all", [pr34 "upper_integer", pr34 "envelope"]),
   ("upper_point", [audit "upper_all"]),
   ("adm_bdd", [audit "upper_all"]),
   ("main_upper", [audit "upper_all", audit "adm_nonempty"]),
   ("lower_witnesses", [pr34 "exponential_family"]),
   ("main_lower", [audit "lower_witnesses", audit "adm_bdd"]),
   ("main_lower_rpow", [audit "main_lower"]),
   ("kmax_attained", [audit "adm_bdd", audit "adm_nonempty"]),
   ("kmax_attained_big", [audit "kmax_attained", audit "lower_witnesses"]),
   ("seeds", [pr34 "real_R"])]

def badName (n : Name) : Bool :=
  let s := n.toString
  (s.splitOn "sSup").length > 1 || (s.splitOn "iSup").length > 1 ||
    n == audit "kmax" || n == audit "adm"

def main : IO Unit := do
  initSearchPath (← findSysroot)
  let env ← importModules #[{module := `AtlasAudit}] {} (trustLevel := 0)
  -- 1. modules and theorem declarations
  let mut todo : Array Name := #[]
  let mut modules := 0
  let mut thms := 0
  let mut names : List Name := []
  for m in env.header.moduleNames do
    unless m.getRoot == `AtlasAudit do continue
    let some idx := env.getModuleIdx? m | throw (IO.userError s!"missing module {m}")
    modules := modules + 1
    names := m :: names
    let mut count := 0
    for ci in env.header.moduleData[idx.toNat]!.constants do
      match ci with
      | .thmInfo _ => count := count + 1
      | .axiomInfo _ => throw (IO.userError s!"new axiom {ci.name}")
      | _ => pure ()
      unless ci.isUnsafe || ci.isPartial do todo := todo.push ci.name
    IO.println s!"{m}: {count} theorem declarations"
    thms := thms + count
  for m in [`AtlasAudit, `AtlasAudit.Imports, `AtlasAudit.Spec, `AtlasAudit.Bridge,
      `AtlasAudit.Main] do
    unless names.contains m do throw (IO.userError s!"module {m} not loaded")
  if modules != 5 then throw (IO.userError s!"expected 5 AtlasAudit modules, got {modules}")
  for s in pinned do
    match env.find? (audit s) with
    | some (.thmInfo _) => pure ()
    | _ => throw (IO.userError s!"pinned name {audit s} is not a theorem")

  -- 2. full closure and its axioms
  let decls ← walk env todo
  let axs := axiomsOf decls
  IO.println s!"reachable axioms {axs}"
  unless axs == [``Classical.choice, ``Quot.sound, ``propext] do
    throw (IO.userError "unexpected axiom closure, expected [propext, Classical.choice, Quot.sound]")
  IO.println s!"{modules} modules, {thms} theorem declarations, {todo.size} roots, {decls.size} reachable constants"

  -- 3. independence checks
  for s in pinned do
    let full ← walk env #[audit s]
    let local_ ← walk env #[audit s] (isAudit env)
    let mut hits : List Name := []
    for f in forbidden do
      if s != "kmax_eq" && full.contains f then hits := f :: hits
    if s != "seeds" && s != "kmax_eq" && full.contains (pr34 "defect_iff") then
      hits := pr34 "defect_iff" :: hits
    if supFree.contains s then
      for (n, _) in local_ do
        if badName n then hits := n :: hits
    unless hits.isEmpty do throw (IO.userError s!"independence check failed for {s}: {hits}")
    for (t, reqs) in required do
      if t == s then
        for r in reqs do
          unless local_.contains r do throw (IO.userError s!"{s} does not use {r}")
    IO.println s!"OK   {audit s}: {full.size} constants in closure, axioms {axiomsOf full}, independence checks passed"
  for s in ["upper_all", "lower_witnesses", "seeds"] do
    let full ← walk env #[audit s]
    let mods := (full.fold (fun acc n _ =>
      match auditModule env n with
      | some m => if m.getRoot == `IntegerComplexity && !acc.contains m then m :: acc else acc
      | none => acc) ([] : List Name)).mergeSort (fun a b => a.toString ≤ b.toString)
    IO.println s!"INFO {audit s} reaches {mods.length} IntegerComplexity modules: {mods}"
    -- constants taken from the pre-existing Atlas/Atlas2 modules (not the 13
    -- new `Exponential` modules and not `Basic`, `Atlas.Spec`, `Atlas.Stable`, `PoC`)
    let core := [`IntegerComplexity.Basic, `IntegerComplexity.Atlas.Spec,
      `IntegerComplexity.Atlas.Stable, `IntegerComplexity.PoC.Selfridge]
    let older := (full.fold (fun acc n _ =>
      match auditModule env n with
      | some m =>
        let last := match n with | .str _ l => l | _ => "_"
        let generated := last.startsWith "_" || last.startsWith "eq_" ||
          last.startsWith "match_" || last == "rec"
        if m.getRoot == `IntegerComplexity && !core.contains m && !generated &&
            !(`IntegerComplexity.Atlas2.Exponential).isPrefixOf m then
          s!"{n} [{m}]" :: acc
        else acc
      | none => acc) ([] : List String)).mergeSort (· ≤ ·)
    if s == "upper_all" then
      IO.println s!"INFO {audit s} uses {older.length} named constants of older Atlas/Atlas2 modules: {older}"
    else
      IO.println s!"INFO {audit s} uses {older.length} named constants of older Atlas/Atlas2 modules"

  -- 4. replay into an empty kernel (like leanchecker --from-export, the
  -- quotient package is added once by the kernel itself)
  let extra := [`Quot.mk, `Quot.lift, `Quot.ind]
  let input := extra.foldl (fun ds n => ds.erase n) decls
  let checked ← (← mkEmptyEnvironment).toKernelEnv.replay input
  for (n, ci) in decls do
    let some fresh := checked.find? n | throw (IO.userError s!"not replayed: {n}")
    if fresh != ci then throw (IO.userError s!"declaration mismatch: {n}")
  IO.println s!"empty kernel replay: {decls.size} declarations match"

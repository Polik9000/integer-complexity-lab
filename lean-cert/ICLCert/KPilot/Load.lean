import Lean
import ICLCert.KPilot.Core

/-!
# EXP-0006 pilot: data loader (untrusted)

`kdata_tree NAME "path"` reads a text file of lines `k a b` (decimal, sorted by `k`), builds a
balanced `KTree` whose numbers are raw kernel literals (`Expr.lit`; `kdata_tree (ofnat) …` uses
`OfNat` numerals as the elaborator makes them, measured ~1.5x slower in EXP-0006), and
adds `NAME : KTree` with `addDecl`, i.e. **through the kernel type checker**.

`kdata_tree NAME "path" BYTES FNV` additionally checks the file's byte count and its FNV-1a-64 digest
and fails on a mismatch. **Why:** Lake does not track files read at elaboration time (EXP-0006
reproducibility review, MEASURED), so without the guard a changed data file leaves a stale `.olean`.
With it, the generated `.lean` file pins its data, and any data change forces a source change and a
rebuild. FNV is not a cryptographic hash; identity is given by the SHA-256 manifest.

Paths are relative to the working directory (Lake runs `lean` in the package root).

Trust: the loader only decides *which* tree the constant denotes; the theorem statement does not mention
the tree, and soundness holds for every tree. But it is **meta code**: a malicious loader could bypass the
kernel (e.g. `addDecl` under `debug.skipKernelTC`, or `addDeclCore … doCheck := false`), and `#print
axioms` would not show it. A kernel replay (`leanchecker`) or an external checker on an export is therefore
part of the audit (EXP-0006 formal-proof-plan §6).
-/

namespace ICLCert.K.Load
open Lean Elab Command

partial def build (lit : Nat → Expr) (arr : Array (Nat × Nat × Nat)) (lo hi : Nat) : Expr :=
  if lo ≥ hi then mkConst ``ICLCert.K.KTree.leaf
  else
    let mid := (lo + hi) / 2
    let (k, a, b) := arr[mid]!
    mkAppN (mkConst ``ICLCert.K.KTree.node)
      #[lit k, lit a, lit b, build lit arr lo mid, build lit arr (mid + 1) hi]

def parseLine (s : String) : Option (Nat × Nat × Nat) :=
  match (s.splitOn " ").filter (· ≠ "") with
  | [k, a, b] => do pure (← k.toNat?, ← a.toNat?, ← b.toNat?)
  | _ => none

/-- FNV-1a, 64 bit (same as `fnv1a64` in `scripts/gen_kpilot.py`). -/
def fnv1a64 (b : ByteArray) : UInt64 :=
  b.foldl (fun h c => (h ^^^ c.toUInt64) * 1099511628211) 14695981039346656037

syntax (name := kdataTree) "kdata_tree " ("(ofnat) ")? ident str (num num)? : command

@[command_elab kdataTree] def elabKDataTree : CommandElab := fun stx => do
  let ofnat := !stx[1].isNone
  let name := stx[2].getId
  let some path := stx[3].isStrLit? | throwError "expected a string literal"
  let bytes ← IO.FS.readBinFile path
  if !stx[4].isNone then
    let some n := stx[4][0].isNatLit? | throwError "expected a byte count"
    let some h := stx[4][1].isNatLit? | throwError "expected an FNV-1a-64 digest"
    if bytes.size != n || (fnv1a64 bytes).toNat != h then
      throwError "stale or modified data file {path}: {bytes.size} bytes, fnv {(fnv1a64 bytes).toNat}; expected {n} bytes, fnv {h}"
  let some txt := String.fromUTF8? bytes | throwError "{path} is not UTF-8"
  let mut arr : Array (Nat × Nat × Nat) := #[]
  for ln in txt.splitOn "\n" do
    if ln.isEmpty then continue
    match parseLine ln with
    | some e => arr := arr.push e
    | none => throwError "bad line in {path}: {ln}"
  let val := build (if ofnat then mkNatLit else mkRawNatLit) arr 0 arr.size
  liftCoreM <| addDecl <| .defnDecl {
    name, levelParams := [], type := mkConst ``ICLCert.K.KTree, value := val,
    hints := .abbrev, safety := .safe }

/-- `kdata_list NAME "path"`: the same lines as a `List (Nat × Nat × Nat)` literal (raw literals). -/
def buildList (arr : Array (Nat × Nat × Nat)) : Expr := Id.run do
  let nat := mkConst ``Nat
  let pairT := mkApp2 (mkConst ``Prod [0, 0]) nat nat
  let tripT := mkApp2 (mkConst ``Prod [0, 0]) nat pairT
  let mut e := mkApp (mkConst ``List.nil [0]) tripT
  for (k, a, b) in arr.reverse do
    let t := mkApp4 (mkConst ``Prod.mk [0, 0]) nat pairT (mkRawNatLit k)
      (mkApp4 (mkConst ``Prod.mk [0, 0]) nat nat (mkRawNatLit a) (mkRawNatLit b))
    e := mkApp3 (mkConst ``List.cons [0]) tripT t e
  return e

syntax (name := kdataList) "kdata_list " ident str : command

@[command_elab kdataList] def elabKDataList : CommandElab := fun stx => do
  let name := stx[1].getId
  let some path := stx[2].isStrLit? | throwError "expected a string literal"
  let txt ← IO.FS.readFile path
  let mut arr : Array (Nat × Nat × Nat) := #[]
  for ln in txt.splitOn "\n" do
    if ln.isEmpty then continue
    match parseLine ln with
    | some e => arr := arr.push e
    | none => throwError "bad line in {path}: {ln}"
  let nat := mkConst ``Nat
  liftCoreM <| addDecl <| .defnDecl {
    name, levelParams := [],
    type := mkApp (mkConst ``List [0]) (mkApp2 (mkConst ``Prod [0, 0]) nat (mkApp2 (mkConst ``Prod [0, 0]) nat nat)),
    value := buildList arr, hints := .abbrev, safety := .safe }

end ICLCert.K.Load

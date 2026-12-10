import Lean
import ICLCert.KPilot.Core

/-!
# EXP-0006 pilot: data loader (untrusted)

`kdata_tree NAME "path"` reads a text file of lines `k a b` (decimal, sorted by `k`), builds a
balanced `KTree` whose numbers are raw kernel literals (`Expr.lit`; `kdata_tree (ofnat) …` uses
`OfNat` numerals as the elaborator makes them, measured ~1.5x slower in EXP-0006), and
adds `NAME : KTree` with `addDecl`, i.e. **through the kernel type checker**.

`kdata_tree NAME "path" BYTES FNV` checks the file's byte count and its FNV-1a-64 digest
and fails on a mismatch. **Why:** Lake does not track files read at elaboration time (EXP-0006
reproducibility review, MEASURED), so without the guard a changed data file leaves a stale `.olean`.
With it, the generated `.lean` file pins its data, and any data change forces a source change and a
rebuild. FNV is not a cryptographic hash; identity is given by the SHA-256 manifest.

Paths are relative to the working directory (Lake runs `lean` in the package root). **EXP-0007 hardening:** the
guard is mandatory, the path must be `data/kp/<NAME>/{G,P}_dddd.txt`, every line must be exactly `k a b` in canonical
decimal, and keys must strictly increase. `kdata_list` (an EXP-0006 benchmark helper) was removed. None of this is
needed for soundness; it narrows what a generated module can make the loader do.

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

/-- A canonical decimal: digits only, no leading zero (EXP-0007: `String.toNat?` also accepts `1_0`). -/
def canonNat? (s : String) : Option Nat :=
  if !s.isEmpty && s.all Char.isDigit && (s == "0" || s.front != '0') then s.toNat? else none

/-- Exactly `k a b` with single spaces (EXP-0007: no tabs, no repeated spaces, no CR). -/
def parseLine (s : String) : Option (Nat × Nat × Nat) :=
  match s.splitOn " " with
  | [k, a, b] => do pure (← canonNat? k, ← canonNat? a, ← canonNat? b)
  | _ => none

/-- EXP-0007: the only paths the loader reads, `data/kp/<NAME>/{G,P}_dddd.txt`. -/
def pathOK (p : String) : Bool :=
  match p.splitOn "/" with
  | ["data", "kp", name, file] =>
    !name.isEmpty && name.all Char.isAlphanum && file.length == 10 &&
      (file.startsWith "G_" || file.startsWith "P_") && file.endsWith ".txt" &&
      ((file.drop 2).take 4).all Char.isDigit
  | _ => false

/-- FNV-1a, 64 bit (same as `fnv1a64` in `scripts/gen_kpilot.py`). -/
def fnv1a64 (b : ByteArray) : UInt64 :=
  b.foldl (fun h c => (h ^^^ c.toUInt64) * 1099511628211) 14695981039346656037

syntax (name := kdataTree) "kdata_tree " ("(ofnat) ")? ident str (num num)? : command

/-- Keys strictly increasing (the generator writes sorted tables; EXP-0007 makes the loader insist). -/
def sortedKeys (arr : Array (Nat × Nat × Nat)) : Bool :=
  (List.range (arr.size - 1)).all fun i => arr[i]!.1 < arr[i + 1]!.1

@[command_elab kdataTree] def elabKDataTree : CommandElab := fun stx => do
  let ofnat := !stx[1].isNone
  let name := stx[2].getId
  let some path := stx[3].isStrLit? | throwError "expected a string literal"
  if !pathOK path then throwError "kdata_tree: path {path} is not of the form data/kp/<NAME>/[GP]_dddd.txt"
  -- EXP-0007: the stale-data guard is mandatory.
  if stx[4].isNone then throwError "kdata_tree: the byte count and FNV-1a-64 digest are required"
  let bytes ← IO.FS.readBinFile path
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
  if !sortedKeys arr then throwError "keys not strictly increasing in {path}"
  let val := build (if ofnat then mkNatLit else mkRawNatLit) arr 0 arr.size
  liftCoreM <| addDecl <| .defnDecl {
    name, levelParams := [], type := mkConst ``ICLCert.K.KTree, value := val,
    hints := .abbrev, safety := .safe }

end ICLCert.K.Load

#!/usr/bin/env bash
# F5 audit of the Lean formalization of Theorem E (PR #29, head 3d8bf16).
#
#   bash research/structure-atlas/F5-lean-audit/scripts/run-f5.sh [WORKDIR]
#
# Requirements: the official Lean 4.35.0 release (its bin/ on PATH: lean, lake,
# leanchecker, leanexport, nanoda_bin, con-leche, con-ron), git, Python 3 >= 3.10,
# and the commit 3d8bf16 in the local clone (git fetch origin pull/29/head).
# The audited code is extracted with `git archive` into WORKDIR (default: a fresh
# temporary directory); nothing in the repository is modified or built in place.
# Set F3PROTOCOL=1 to also run the authors' own scripts/check-atlas.sh on the copy.
# Exit code 0 iff every check gives the expected verdict.
set -euo pipefail
F3_SHA=3d8bf168b33fd57cdf6f79aa94b84076b9866d49
F3_TREE=e12120a409546b2a75ac19bb1dc109b144244c6f
LEAN_GITHASH=eb6cafb7290e8bd5f2937522d8d804f58f02bafc
TARGET_PIN=992599118424ec853707edb684f39230eae0956267899bee332d1b6b7da6c70a
AXIOMS=propext,Classical.choice,Quot.sound
THEOREMS=(F5Audit.audit_E F5Audit.tripling_saves_two F5Audit.no_constant_drop
          F5Audit.late_and_large F5Audit.shifted_value_false F5Audit.index_zero_artefact
          F5Audit.same_drops_two_exponents)

here=$(cd "$(dirname "$0")" && pwd)
f5=$(cd "$here/.." && pwd)
repo=$(git -C "$f5" rev-parse --show-toplevel)
work=${1:-$(mktemp -d)}
mkdir -p "$work"; work=$(cd "$work" && pwd)
step() { printf '\n=== %s\n' "$*"; }
fail() { echo "F5 FAIL: $*" >&2; exit 1; }
SECONDS=0

step "0. toolchain and inputs"
lean --version
lean --version | grep -q "$LEAN_GITHASH" || fail "Lean is not the pinned release ($LEAN_GITHASH)"
for t in lean lake leanchecker leanexport nanoda_bin con-leche con-ron; do
  printf '%-12s %s\n' "$t" "$(sha256sum "$(command -v "$t")" | cut -c1-64)"
done
python3 --version
git -C "$repo" cat-file -e "$F3_SHA^{commit}" 2>/dev/null \
  || fail "commit $F3_SHA missing: run  git fetch origin pull/29/head"
[[ $(git -C "$repo" rev-parse "$F3_SHA^{tree}") == "$F3_TREE" ]] || fail "tree of $F3_SHA differs"
echo "audit sources: $(git -C "$repo" rev-parse HEAD) (F5 directory clean: $(git -C "$repo" status --porcelain -- "$f5" | wc -l) changes)"
echo "workdir: $work"

step "1. extract the audited commit (read only) and the audit project"
rm -rf "$work/f3" "$work/audit" "$work/neg" "$work/mut"
mkdir -p "$work/f3"
git -C "$repo" archive "$F3_SHA" | tar -x -C "$work/f3"
cp -R "$f5/audit" "$work/audit"
rm -rf "$work/audit/.lake"
grep -q 'path = "../f3/lean"' "$work/audit/lakefile.toml" || fail "lakefile does not point at ../f3/lean"

step "2. source scan (comments stripped) of the audited module closure and of the audit"
# The closure of IntegerComplexity.Atlas.Results: the 15 Atlas modules, PoC/Selfridge, Basic.
f3src=("$work"/f3/lean/IntegerComplexity/Atlas/*.lean "$work/f3/lean/IntegerComplexity/PoC/Selfridge.lean"
       "$work/f3/lean/IntegerComplexity/Basic.lean")
[[ ${#f3src[@]} == 17 ]] || fail "expected 17 audited source files, found ${#f3src[@]}"
for f in "${f3src[@]}"; do [[ -f $f ]] || fail "missing $f"; done
set +e; python3 -I "$here/lean_tokens.py" "${f3src[@]}" > "$work/tokens.f3" 2>&1; set -e
cat "$work/tokens.f3"
# Reviewed and expected: `deriving Repr` on Expr (Basic.lean, unchanged since main): a printing
# instance only, never used in a statement or proof.
diff <(sed "s|$work/f3/lean/||" "$work/tokens.f3") - <<'EOF' || fail "audited sources: unexpected flagged construct"
IntegerComplexity/Basic.lean:22: deriving
lean_tokens: 17 files, 1 hits
EOF
python3 -I "$here/lean_tokens.py" "$work"/audit/F5Audit/*.lean "$work/audit/F5Audit.lean" \
  || fail "audit sources: flagged construct"
grep -n '^import' "$work/audit/F5Audit/Target.lean" && fail "Target.lean must import nothing (Init only)"
echo "Target.lean imports only Init"

step "3. clean build (F3 library and audit, warnings are errors)"
(cd "$work/audit" && lake build 2>&1 | tee "$work/build.log")
grep -qiE 'warning|error' "$work/build.log" && fail "build printed a warning or an error"
echo "build: no warnings"

step "4. #print axioms"
(cd "$work/audit" && lake env lean scripts/PrintAxioms.lean) | tee "$work/axioms.log"
[[ $(grep -c "depends on axioms: \[propext, Classical.choice, Quot.sound\]" "$work/axioms.log") == 11 ]] \
  || fail "unexpected axiom list"

step "5. kernel replay: leanchecker on the audit modules, then --fresh on the whole closure"
(cd "$work/audit" && lake env leanchecker -v F5Audit)
(cd "$work/audit" && time lake env leanchecker --fresh -v F5Audit)

step "6. export, independent scan, statement fingerprint"
(cd "$work/audit" && lake env leanexport F5Audit -- "${THEOREMS[@]}") > "$work/f5.ndjson"
wc -lc "$work/f5.ndjson"; sha256sum "$work/f5.ndjson"
scan_args=(--allow-axioms "$AXIOMS" --type-is F5Audit.audit_E=F5Audit.TargetE
           --only-init F5Audit.TargetE --pin "F5Audit.TargetE=$TARGET_PIN"
           --show F5Audit.Fm --show F5Audit.Fm.val --show F5Audit.Fm.size --show F5Audit.IsCx
           --show F5Audit.TargetCx --show F5Audit.TargetSuff --show F5Audit.TargetNec
           --show F5Audit.TargetInf --show F5Audit.TargetE)
roots=(); for t in "${THEOREMS[@]}"; do roots+=(--root "$t"); done
python3 -I "$here/f5_scan.py" "$work/f5.ndjson" "${roots[@]}" "${scan_args[@]}"

step "7. external checkers on the export"
python3 -I - "$work" <<'PY'
import json, sys
from pathlib import Path
w = Path(sys.argv[1])
base = dict(export_file_path=str(w / "f5.ndjson"), unpermitted_axiom_hard_error=True,
            nat_extension=True, string_extension=True, print_success_message=True)
for name, ax in [("allow", ["propext", "Classical.choice", "Quot.sound"]), ("deny", ["propext", "Quot.sound"])]:
    (w / (name + ".json")).write_text(json.dumps(dict(base, permitted_axioms=ax)))
pp = dict(base, permitted_axioms=["propext", "Classical.choice", "Quot.sound"], pp_to_stdout=True,
          pp_options=dict(explicit=False, proofs=False, indent=2, width=110),
          pp_declars=["F5Audit.audit_E", "F5Audit.TargetE", "F5Audit.TargetCx", "F5Audit.TargetSuff",
                      "F5Audit.TargetNec", "F5Audit.TargetInf", "F5Audit.IsCx"])
(w / "pp.json").write_text(json.dumps(pp))
PY
nanoda_bin "$work/allow.json"
if nanoda_bin "$work/deny.json" > "$work/deny.out" 2>&1; then fail "nanoda accepted without Classical.choice"; fi
grep -F 'unpermitted axiom "Classical.choice"' "$work/deny.out"
nanoda_bin "$work/pp.json"
con-leche --jobs=2 "$work/f5.ndjson"
con-ron --jobs=2 "$work/f5.ndjson"
leanchecker --from-export "$work/f5.ndjson"

step "8. tampered exports"
bash "$here/check_mutants.sh" "$work/f5.ndjson" "$work/mut" "$TARGET_PIN"

step "9. negative Lean sources and altered copies of the target"
mkdir -p "$work/neg/src/F5Neg" "$work/neg/lib/F5Neg"
cp "$f5"/audit/negative/*.lean "$work/neg/src/F5Neg/"
tgt="$work/audit/F5Audit/Target.lean"
variant() { sed "$2" "$tgt" > "$work/neg/src/F5Neg/$1.lean"; cmp -s "$tgt" "$work/neg/src/F5Neg/$1.lean" && fail "sed did not change $1"; true; }
cp "$tgt" "$work/neg/src/F5Neg/TargetCopy.lean"
variant TargetSizeMul 's/| .prod f g => f.size + g.size/| .prod f g => f.size * g.size/'
variant TargetNoMin 's/ ∧ ∀ f : Fm, f.val = n → c ≤ f.size//'
variant TargetOneK 's/∀ k : Nat, k₀ ≤ k → ∀ j/∃ k : Nat, k₀ ≤ k ∧ ∀ j/'
variant TargetMod3 's/0 < k₀ ∧ ¬ 3 ∣ b ∧/0 < k₀ ∧/'
compile_export() {  # module, theorem names...
  local m=$1; shift
  (cd "$work/audit" && lake env lean --root="$work/neg/src" -o "$work/neg/lib/F5Neg/$m.olean" \
      "$work/neg/src/F5Neg/$m.lean") > "$work/neg/$m.lean.out" 2>&1 || fail "$m does not compile"
  (cd "$work/audit" && lake env bash -c 'LEAN_PATH="$1:$LEAN_PATH"; m=$2; shift 2; leanexport "F5Neg.$m" -- "$@"' \
      _ "$work/neg/lib" "$m" "$@") > "$work/neg/$m.ndjson"
}
expect_scan() {  # module, expected exit (0 or 1), scan arguments...
  local m=$1 want=$2; shift 2
  set +e; python3 -I "$here/f5_scan.py" "$work/neg/$m.ndjson" "$@" > "$work/neg/$m.scan" 2>&1; local got=$?; set -e
  local msg; msg=$(grep -m1 -E 'FAIL|OK   fingerprint' "$work/neg/$m.scan" | cut -c1-110)
  printf '%-14s f5_scan exit %s (expected %s)  %s\n' "$m" "$got" "$want" "$msg"
  [[ $got == "$want" ]] || fail "unexpected verdict for $m"
}
for m in SorryProof AxiomCheat; do
  compile_export $m F5Neg.bad
  expect_scan $m 1 --root F5Neg.bad --allow-axioms "$AXIOMS" --type-is F5Neg.bad=F5Audit.TargetE --pin "F5Audit.TargetE=$TARGET_PIN"
done
grep -q "declaration uses \`sorry\`" "$work/neg/SorryProof.lean.out" || fail "no sorry warning"
compile_export NativeDecide F5Neg.bad
expect_scan NativeDecide 1 --root F5Neg.bad --allow-axioms "$AXIOMS"
compile_export Vacuous F5Audit.audit_E
expect_scan Vacuous 1 --root F5Audit.audit_E --allow-axioms "$AXIOMS" --type-is F5Audit.audit_E=F5Audit.TargetE --pin "F5Audit.TargetE=$TARGET_PIN"
for m in TargetCopy TargetSizeMul TargetNoMin TargetOneK TargetMod3; do
  compile_export $m F5Audit.TargetE
  want=1; [[ $m == TargetCopy ]] && want=0
  expect_scan $m $want --root F5Audit.TargetE --pin "F5Audit.TargetE=$TARGET_PIN"
done
# All checkers on the four negative exports. Expected: the kernel replay without an axiom
# policy accepts all four; nanoda, con-leche and con-ron reject the three axiom/sorry cases
# and accept Vacuous (a statement substitution is not their business: only the pin sees it).
printf '%-13s %-7s %-10s %-8s %s\n' source nanoda con-leche con-ron leanchecker
for m in SorryProof AxiomCheat NativeDecide Vacuous; do
  python3 -I - "$work/neg/$m.ndjson" "$work/neg/$m.json" <<'PY2'
import json, sys
json.dump(dict(export_file_path=sys.argv[1], permitted_axioms=["propext", "Classical.choice", "Quot.sound"],
               unpermitted_axiom_hard_error=True, nat_extension=True, string_extension=True,
               print_success_message=True), open(sys.argv[2], "w"))
PY2
  set +e
  nanoda_bin "$work/neg/$m.json" > "$work/neg/$m.nanoda" 2>&1; n=$?
  con-leche --jobs=2 "$work/neg/$m.ndjson" > "$work/neg/$m.con-leche" 2>&1; c=$?
  con-ron --jobs=2 "$work/neg/$m.ndjson" > "$work/neg/$m.con-ron" 2>&1; r=$?
  leanchecker --from-export "$work/neg/$m.ndjson" > "$work/neg/$m.leanchecker" 2>&1; l=$?
  set -e
  printf '%-13s %-7s %-10s %-8s %s\n' "$m" "$n" "$c" "$r" "$l"
  if [[ $m == Vacuous ]]; then
    [[ $n == 0 && $c == 0 && $r == 0 && $l == 0 ]] || fail "Vacuous: unexpected checker verdict"
  else
    [[ $n != 0 && $c != 0 && $r != 0 && $l == 0 ]] || fail "$m: unexpected checker verdict"
  fi
done
echo "negative sources: every verdict as expected (Vacuous is caught by the pin alone)"

if [[ "${F3PROTOCOL:-0}" == 1 ]]; then
  step "10. the authors' protocol on the extracted copy (FRESH=1)"
  (cd "$work/f3/lean" && FRESH=1 bash scripts/check-atlas.sh)
fi

step "done in ${SECONDS}s"
echo "F5 checks passed."

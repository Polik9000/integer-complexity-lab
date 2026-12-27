#!/usr/bin/env bash
# Full check of the independent Lean restatement of the PR #34 main theorems.
# Run with bash from any directory:
#   bash research/atlas2-formalization-audit/lean-audit/scripts/check.sh
# Requires: elan with leanprover/lean4:v4.35.0, the Mathlib packages in .lake/packages
# (lake exe cache get), PR #34's lean/ and lean-real/ at ../../../ (path dependency).
set -euo pipefail
cd "$(dirname "$0")/.."
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
out=.lake/check            # logs and mutated copies (inside the gitignored .lake/)
mkdir -p "$out"
step() { echo; echo "== $1 (t=${SECONDS}s)"; }
fail() { echo "FAIL: $1"; exit 1; }

step "1. frozen statement files (SHA-256)"
echo "628efd7f02788deaaa144ac49585e22abe45b0c2b177221d32ddbd3eda26934d  AtlasAudit/Spec.lean" | sha256sum -c -
echo "b76a0f7978d66f02e10fbddfa4bfc370372ef3be42a6fd57660aca97bdca2e2d  scripts/Pinned.lean" | sha256sum -c -
# Spec.lean must not import anything from PR #34 (only Mathlib through AtlasAudit.Imports).
test "$(grep -c '^import' AtlasAudit/Spec.lean)" -eq 1
grep -qx 'import AtlasAudit.Imports' AtlasAudit/Spec.lean
if grep -E '^public import|^import' AtlasAudit/Imports.lean | grep -v ' Mathlib\.'; then
  fail "AtlasAudit/Imports.lean imports a non-Mathlib module"
fi

step "2. forbidden constructs in the audit sources"
if grep -nE '\b(sorry|admit|native_decide|axiom|unsafe|implemented_by|extern|opaque|debug\.|skipKernelTC|decide[[:space:]]*:=[[:space:]]*true|set_option)\b' \
    AtlasAudit/*.lean AtlasAudit.lean; then
  fail "forbidden construct in AtlasAudit sources"
fi

step "3. toolchain and fresh build of the audit modules"
lean --version
lake --version
lake clean AtlasAudit      # only the audit's own build outputs, dependencies are kept
lake build 2>&1 | tee "$out/build.log"
if grep -nE 'warning|error|sorry' "$out/build.log"; then fail "build log contains warnings or errors"; fi

step "4. pinned statements (scripts/Pinned.lean)"
lake env lean scripts/Pinned.lean 2>&1 | tee "$out/pinned.log"
if grep -nE 'warning|error|sorry' "$out/pinned.log"; then fail "Pinned.lean produced warnings or errors"; fi
n=$(grep -c "depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$out/pinned.log" || true)
test "$n" -eq 21 || fail "expected 21 axiom lines with exactly [propext, Classical.choice, Quot.sound], got $n"

step "5. closure, independence checks and empty-kernel replay (scripts/Closure.lean)"
lake env lean --run scripts/Closure.lean 2>&1 | tee "$out/closure.log"

step "6. exact axiom whitelist with the repository checker (lean-cert/scripts/AxiomCheck.lean)"
mapfile -t targets < <(awk '$1 == "#print" && $2 == "axioms" {print "AtlasAudit." $3}' scripts/Pinned.lean)
test "${#targets[@]}" -eq 21 || fail "expected 21 pinned names"
lake env lean --run ../../../lean-cert/scripts/AxiomCheck.lean AtlasAudit -- "${targets[@]}" 2>&1 | tee "$out/axioms.log"
grep -qx 'axiom check: 21/21 OK' "$out/axioms.log" || fail "AxiomCheck did not report 21/21"

step "7. negative checks: mutated copies of Pinned.lean must be rejected"
mutate() {  # name, sed expression; the copy must differ and must fail with a type mismatch
  local name=$1 expr=$2 f="$out/Pinned_$1.lean"
  sed "$expr" scripts/Pinned.lean > "$f"
  if cmp -s scripts/Pinned.lean "$f"; then fail "mutation $name did not change the file"; fi
  if lake env lean "$f" > "$out/Pinned_$name.log" 2>&1; then fail "mutation $name was accepted"; fi
  grep -qi 'type mismatch' "$out/Pinned_$name.log" || fail "mutation $name failed for another reason"
  test "$(grep -c 'error:' "$out/Pinned_$name.log")" -eq 1 || fail "mutation $name: expected exactly one error"
  echo "OK   mutation $name rejected (exactly one error: type mismatch)"
}
mutate upper4095 's/kmax D ≤ 4096 \* (D + 2) ^ 2/kmax D ≤ 4095 * (D + 2) ^ 2/'
mutate lowerNoMinusOne 's/(3 : ℝ) ^ (⌊D \/ 3⌋ - 1) ≤ kmax D/(3 : ℝ) ^ ⌊D \/ 3⌋ ≤ kmax D/'
mutate kstPlusOne 's/kst m = IntegerComplexity.Atlas.K m := kst_eq_K/kst m = IntegerComplexity.Atlas.K m + 1 := kst_eq_K/'
mutate upperBase3 's/(kst m : ℝ) ≤ 4096 \* (D + 2) ^ 2 \* (2 : ℝ) ^ D := upper_all/(kst m : ℝ) ≤ 4096 * (D + 2) ^ 2 * (3 \/ 2 : ℝ) ^ D := upper_all/'

step "8. kernel replay of the audit modules (leanchecker)"
lake env leanchecker -v AtlasAudit

step "ALL CHECKS PASSED (total ${SECONDS}s)"

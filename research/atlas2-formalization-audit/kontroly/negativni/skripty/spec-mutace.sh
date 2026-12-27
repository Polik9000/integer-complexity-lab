#!/usr/bin/env bash
# Usage: spec-mutace.sh WORKDIR
# Negative check of the definition layer of lean-audit: four wrong definitions in a COPY of
# AtlasAudit/Spec.lean must break the build of AtlasAudit.Bridge (the proved equivalence with PR #34).
# Also checks that a `native_decide` proof brings in an extra axiom. Nothing in the repository is changed.
# Requires a built lean-audit (lake build) in the repository.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../../../../.." && pwd)
src=$repo/research/atlas2-formalization-audit/lean-audit
work=$(mkdir -p "$1" && cd "$1" && pwd)
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
# same relative layout as in the repository, so that ../../../lean-real resolves
rm -rf "$work/root"; mkdir -p "$work/root/research/atlas2-formalization-audit"
for d in lean lean-real lean-cert; do ln -s "$repo/$d" "$work/root/$d"; done
a=$work/root/research/atlas2-formalization-audit/lean-audit
mkdir -p "$a/.lake"
cp -a "$src"/{AtlasAudit,AtlasAudit.lean,lakefile.toml,lake-manifest.json,lean-toolchain,scripts} "$a/"
cp -al "$src/.lake/packages" "$a/.lake/packages"
cp -a "$src/.lake/build" "$a/.lake/build"
cd "$a"
orig=$src/AtlasAudit/Spec.lean
mut() { # name sed-expression
  cp "$orig" AtlasAudit/Spec.lean
  sed -i "$2" AtlasAudit/Spec.lean
  if cmp -s "$orig" AtlasAudit/Spec.lean; then echo "FAIL $1: mutation did not change Spec.lean"; exit 1; fi
  if lake build > "$work/$1.log" 2>&1; then echo "FAIL $1: build accepted a wrong definition"; exit 1; fi
  echo "OK   $1 rejected: $(grep -m1 'error:' "$work/$1.log")"
}
mut S1-times-cost-plus-1 's/| times a b => a.ones + b.ones$/| times a b => a.ones + b.ones + 1/'
mut S2-Lj-without-3j     's/(cx (3 ^ j \* m) : ℤ) - 3 \* (j : ℤ)/(cx (3 ^ j * m) : ℤ)/'
mut S3-adm-size-bound    's/0 < m ∧ dst m ≤ D ∧ kst m = k/0 < m ∧ (m : ℝ) ≤ D ∧ kst m = k/'
mut S4-dst-log2          's/3 \* Real.logb 3/3 * Real.logb 2/'
cp "$orig" AtlasAudit/Spec.lean
lake build > "$work/restore.log" 2>&1
lake env lean "$here/NativeDecide.lean" 2>&1 | tee "$work/native.log"
grep -q "native_decide" "$work/native.log" || { echo "FAIL native_decide: no extra axiom"; exit 1; }
echo "OK   native_decide brings in an extra axiom (caught by any exact axiom whitelist)"

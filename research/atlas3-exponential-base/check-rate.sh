#!/usr/bin/env bash
# Run with bash from anywhere inside this checkout. Only two pinned modules
# from #34 are needed. Do not copy their sources into the project's lean/.
set -euo pipefail
root=$(git rev-parse --show-toplevel)
rev=afaa260b3f3eb2186c1112396678a887c81560f2
dir="$root/research/atlas3-exponential-base"
cd "$root/lean"
git cat-file -e "$rev^{commit}" || {
  echo "Missing PR #34. Run: git fetch origin $rev" >&2
  exit 1
}
lake build
lake env lean scripts/CheckAxioms.lean | grep 'BaseTwo\.' | diff -u "$dir/axioms.txt" -
tmp=$(mktemp -d)
trap 'rm -rf -- "$tmp"' EXIT
cp -R .lake/build/lib/lean/IntegerComplexity "$tmp/"
mkdir -p "$tmp/IntegerComplexity/Atlas2/Exponential"
for name in Accounting Packing; do
  path="IntegerComplexity/Atlas2/Exponential/$name.lean"
  git show "$rev:lean/$path" > "$tmp/$path"
done
cp "$dir/Rate.lean" "$tmp/"
# Keep the toolchain selected by lean/lean-toolchain after changing cwd.
bin=$(lake env lean --print-prefix)/bin
cd "$tmp"
export LEAN_PATH="$tmp"
for name in IntegerComplexity/Atlas2/Exponential/{Accounting,Packing} Rate; do
  "$bin/lean" -o "$name.olean" "$name.lean" | tee "$name.log"
done
grep -Fx "'IntegerComplexity.Atlas.BaseTwo.rate' depends on axioms: [propext, Classical.choice, Quot.sound]" Rate.log
"$bin/leanchecker" -v --fresh Rate
echo 'Rate checked.'

# Optional cross-check of the exported terms. This needs the Linux binaries
# shipped with Lean 4.35.0. Empty exports must never pass the target check.
if [[ ${1:-} == --export ]]; then
  export LEAN_NUM_THREADS=2
  "$bin/leanexport" Rate -- IntegerComplexity.Atlas.BaseTwo.rate \
    IntegerComplexity.Atlas.BaseTwo.dyadic_lower > proof.ndjson
  test -s proof.ndjson
  wc -lc proof.ndjson
  sha256sum proof.ndjson
  python3 -I "$dir/check_export.py" proof.ndjson changed.ndjson
  "$bin/lean4lean" --import proof.ndjson
  verify_and_reject() {
    "$@" proof.ndjson
    if "$@" changed.ndjson >reject.log 2>&1; then
      echo 'Modified proof accepted' >&2
      exit 1
    fi
    grep -i 'type mismatch' reject.log | grep -F 'IntegerComplexity.Atlas.BaseTwo.rate'
  }
  verify_and_reject "$bin/leanchecker" --from-export
  verify_and_reject "$bin/con-ron" --jobs=2
  verify_and_reject "$bin/con-leche" --jobs=2
fi

#!/usr/bin/env bash
# Run from any directory. Requires the pinned Lean release, Bash and Python 3.
set -euo pipefail
cd "$(dirname "$0")/.."
module=IntegerComplexity.Atlas.Results
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

lean --version
lake build
lake env lean scripts/CheckAxioms.lean
lake env lean scripts/CheckAtlas.lean
if grep -nE '\b(sorry|admit|axiom|unsafe|native_decide|implemented_by|sorryAx)\b' IntegerComplexity/Atlas/*.lean; then
  echo 'Review flagged proof source before proceeding.' >&2
  exit 1
fi

# Check the compiled environment with the existing standalone checker.
# The list of checked theorems is shared with the printed report.
mapfile -t names < <(awk '$1 == "#print" && $2 == "axioms" {print $3}' scripts/CheckAtlas.lean)
test "${#names[@]}" -eq 32
lake env lean --run ../lean-cert/scripts/AxiomCheck.lean "$module" -- \
  "${names[@]}" IntegerComplexity.Atlas.theoremE:=IntegerComplexity.Atlas.TheoremE \
  'IntegerComplexity.Expr#17029762661230171497' \
  'IntegerComplexity.Expr.eval#939525526333062341' \
  'IntegerComplexity.Expr.ones#13450841400373440362' \
  'IntegerComplexity.Atlas.tree_family#5057802628806358990' \
  'IntegerComplexity.Atlas.fixed_family#3991387968853293698' \
  'IntegerComplexity.Atlas.TheoremE#3581295113202535189' \
  'IntegerComplexity.Atlas.C#15312382772432414634' \
  'IntegerComplexity.Atlas.K#17515856178556165200' \
  'IntegerComplexity.Atlas.Delta#14448001563592356476'

lake env lean --run ../lean-cert/scripts/ModClosure.lean "$module" > "$tmp/modules"
cat "$tmp/modules"
mapfile -t modules < "$tmp/modules"
lake env leanchecker -v "${modules[@]}"

lake env leanexport "$module" -- "${names[@]}" > "$tmp/export.ndjson"
wc -lc "$tmp/export.ndjson"
sha256sum "$tmp/export.ndjson"
python3 -I ../lean-cert/scripts/scan_export.py "$tmp/export.ndjson" \
  --expect-axioms propext,Classical.choice,Quot.sound

# Verify the exported proof terms independently. Never skip a failed checker.
python3 -I - "$tmp" <<'PY'
import json
from pathlib import Path
import sys
out = Path(sys.argv[1]).resolve()
for name, whitelist in [("allow", ["propext", "Classical.choice", "Quot.sound"]),
                        ("deny", ["propext", "Quot.sound"])]:
    config = dict(export_file_path=str(out / "export.ndjson"),
                  permitted_axioms=whitelist, unpermitted_axiom_hard_error=True,
                  nat_extension=True, string_extension=True, print_success_message=True)
    (out / (name + ".json")).write_text(json.dumps(config))
PY
lake env nanoda_bin "$tmp/allow.json"
if lake env nanoda_bin "$tmp/deny.json" > "$tmp/negative" 2>&1; then
  echo 'Nanoda unexpectedly accepted an incomplete whitelist.' >&2
  exit 1
fi
grep -F 'Classical.choice' "$tmp/negative"
echo 'Negative control passed.'
lake env con-leche --jobs=2 "$tmp/export.ndjson"
if [[ "${FRESH:-0}" == 1 ]]; then
  lake env leanchecker --fresh -v "$module"
fi
echo 'Atlas checks passed.'

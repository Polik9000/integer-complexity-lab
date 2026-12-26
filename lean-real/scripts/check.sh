#!/usr/bin/env bash
# Run with bash from any directory. External packages are pinned in lake-manifest.json.
set -euo pipefail
cd "$(dirname "$0")/.."
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
lean --version
(
  cd ../lean
  lake build
  lake env lean scripts/CheckAxioms.lean
  lake env leanchecker -v IntegerComplexity
)
lake build
lake env lean scripts/Targets.lean
lake env lean --run scripts/Closure.lean
mapfile -t targets < <(awk '$1 == "#print" && $2 == "axioms" {print $3}' scripts/Targets.lean)
test "${#targets[@]}" -eq 18
lake env lean --run ../lean-cert/scripts/AxiomCheck.lean AtlasReal -- "${targets[@]}"
lake env leanchecker -v AtlasReal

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
# Closure.lean checks final_step_chain separately with the smaller exact set.
pair=IntegerComplexity.Atlas.Exponential.final_step_chain
mapfile -t targets < <(awk -v pair="$pair" '$1 == "#print" && $2 == "axioms" && $3 != pair {print $3}' scripts/Targets.lean)
test "${#targets[@]}" -eq 20
lake env lean --run ../lean-cert/scripts/AxiomCheck.lean AtlasReal IntegerComplexity.Atlas2.Exponential.Regression -- "${targets[@]}"
lake env leanchecker -v AtlasReal

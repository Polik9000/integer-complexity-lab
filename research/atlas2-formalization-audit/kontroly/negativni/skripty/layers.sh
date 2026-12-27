#!/usr/bin/env bash
# Usage: layers.sh DIR LOGDIR [EXTRA_CONST ...]
# Runs every verification layer of PR #34 separately on a (tampered) copy DIR with
# lean/, lean-real/ and lean-cert/ (no early stop), then the full lean-real/scripts/check.sh.
# Writes one log per layer to LOGDIR and one summary line per layer to LOGDIR/souhrn.txt.
# EXTRA_CONST: further constants for a second AxiomCheck run (e.g. the inserted axiom).
set -u
dir=$(cd "$1" && pwd); logs=$2; shift 2
extra=("$@")
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
mkdir -p "$logs"; logs=$(cd "$logs" && pwd)
: > "$logs/souhrn.txt"
run() { # name, workdir, command...
  local name=$1 wd=$2; shift 2
  local s; s=$(date +%s)
  (cd "$wd" && "$@") > "$logs/$name.log" 2>&1
  local rc=$?
  printf '%-22s exit=%-3s %4ss\n' "$name" "$rc" "$(( $(date +%s)-s ))" | tee -a "$logs/souhrn.txt"
}
run L1-lean-build       "$dir/lean"      lake build
run L2-lean-CheckAxioms "$dir/lean"      lake env lean scripts/CheckAxioms.lean
run L3-leanchecker-IC   "$dir/lean"      lake env leanchecker -v IntegerComplexity
run L4-real-build       "$dir/lean-real" lake build
run L5-Targets          "$dir/lean-real" lake env lean scripts/Targets.lean
run L6-Closure          "$dir/lean-real" lake env lean --run scripts/Closure.lean
pair=IntegerComplexity.Atlas.Exponential.final_step_chain
mapfile -t targets < <(awk -v pair="$pair" '$1 == "#print" && $2 == "axioms" && $3 != pair {print $3}' "$dir/lean-real/scripts/Targets.lean")
run L7-AxiomCheck20     "$dir/lean-real" lake env lean --run ../lean-cert/scripts/AxiomCheck.lean AtlasReal IntegerComplexity.Atlas2.Exponential.Regression -- "${targets[@]}"
if [ ${#extra[@]} -gt 0 ]; then
run L7b-AxiomCheckExtra "$dir/lean-real" lake env lean --run ../lean-cert/scripts/AxiomCheck.lean AtlasReal IntegerComplexity.Atlas2.Exponential.Regression -- "${extra[@]}"
fi
run L8-leanchecker-AR   "$dir/lean-real" lake env leanchecker -v AtlasReal
run L9-check.sh         "$dir/lean-real" bash scripts/check.sh

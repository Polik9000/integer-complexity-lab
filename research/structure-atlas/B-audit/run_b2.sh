#!/usr/bin/env bash
# Run from a B checkout. All four inputs are read only. Use a fresh fifth path.
set -euo pipefail
if (( $# < 5 || $# > 6 )); then
    echo "usage: bash run_b2.sh A_ROOT PR13_ROOT PR15_ROOT B1_ROWS NEW_WORK [LEAN_BLOBS_TSV]" >&2
    exit 2
fi
B=$(cd "$(dirname "$0")" && pwd)
A=$(realpath "$1")/research/structure-atlas/A-data
P13=$(realpath "$2")
P15=$(realpath "$3")
ROWS=$(realpath "$4")
W=$(realpath -m "$5")
optional=()
if (( $# == 6 )); then optional+=("$(realpath "$6")"); fi
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LC_ALL=C.UTF-8
ulimit -v 1950000
# Inherit the caller's single allowed processor, or choose the first allowed one.
cpu=$(awk '/^Cpus_allowed_list:/{split($2,a,/[-,]/);print a[1]}' /proc/self/status)
taskset -pc "$cpu" "$$"
mkdir "$W"
cd "$B"
python3 -m unittest -q
python3 audit_common.py "$A" "$P13" "$P15"
python3 check_rows.py 20000 "$ROWS"
mkdir "$W/independent"
g++ -O3 -std=c++17 -Wall -Wextra wide_ref.cpp -o "$W/wide_ref"
"$W/wide_ref" 400000000 "$W/independent" | tee "$W/independent/stats"
python3 check_wide.py "$A" "$W/independent" | tee "$W/wide-check.log"
cd "$W"
for run in p1 p2 100k 1m combined; do
    extra=()
    case "$run" in
        p1|p2) n=10000 ;;
        100k) n=100000 ;;
        1m) n=1000000 ;;
        combined) n=10000; extra+=(--archive) ;;
    esac
    python3 "$A/atlas.py" build "$W/$run" --limit "$n" "${extra[@]}" >"$run.json"
    cmp -n $((n+1)) "$run/cost.bin" independent/cost.bin
    echo "built $run"
done
cmp p1/atlas.sqlite p2/atlas.sqlite
python3 "$A/atlas.py" csv p1 --size 100 >sample.csv
python3 "$B/check_database.py" "$A" "$W" "$ROWS" | tee db-integer.log
for run in checkcompact 10m 100m 400m; do
    case "$run" in
        checkcompact) n=10000 ;;
        10m) n=10000000 ;;
        100m) n=100000000 ;;
        400m) n=400000000 ;;
    esac
    python3 "$A/compact.py" "$W/$run" "$n" >"$run.json"
    for file in cost.bin flags.bin; do cmp -n $((n+1)) "$run/$file" "independent/$file"; done
    if [[ $run != checkcompact ]]; then
        python3 "$A/wide.py" "$W/$run" "$W/1m" >"$run-cross.json"
    fi
    echo "matched $run"
done
python3 "$A/release.py" p1 p2 100k 1m combined checkcompact 10m 100m 400m
for n in 193707721 353942782 353942783; do
    python3 "$A/wide.py" 400m "$n"
done >wide-sample.jsonl
python3 "$A/controls.py" 400m >prime-check.json
python3 "$A/sparse.py" 400m >sparse-cross.json
python3 "$A/sparse.py" >sparse.csv
python3 "$A/audit.py" "$P13" "$P15" "$W/catalog"
python3 "$B/check_history.py" "$A" "$W" "${optional[@]}" >history.log
python3 "$B/check_lower_b.py" "$A" "$P13" "$P15" "$W/panel" | tee lower.log
python3 "$B/cover_bounds.py" "$A" "$P13" "$P15" "$W"
python3 "$B/check_sparse.py" "$A" "$P13" "$P15" "$W" stage1.csv
python3 "$B/supplement.py" "$A" "$P13" "$P15" "$W" sparse-status.csv
python3 "$B/replay_cases.py" "$A"
python3 "$B/mutations.py" "$A" "$W" | tee mutations.log
python3 "$B/reconcile.py" "$A" "$W" | tee reconciled.json
cmp "$B/expected-b2.json" reconciled.json
echo "Atlas B2 reproduction passed"

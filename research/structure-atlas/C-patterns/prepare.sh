#!/bin/bash
# Run with absolute paths A, B and W, from this directory. New outputs only.
set -euo pipefail
export LC_ALL=C.UTF-8 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 1950000
ulimit -t 1500
check_pin() {
    test "$(git -C "$1" rev-parse HEAD)" = "$2"
    test -z "$(git -C "$1" status --porcelain --untracked-files=all)"
}
check_pin "$A" 70d0c6226ec4da40e581334ff473f6e300f90d73
check_pin "$B" c847aec7416d14e6d1ba49b5699003cedb3f62a4
python3 "$A/release.py" > "$W/release.log"
time python3 "$A/atlas.py" build "$W/1m" --limit 1000000 > "$W/dense.log"
python3 "$B/preflight.py" "$A" "$W/1m"
chmod -R a-w "$W/1m"
time python3 "$A/compact.py" "$W/400m" 400000000 > "$W/wide.log"
python3 "$B/preflight.py" "$A" "$W/400m"
chmod -R a-w "$W/400m"

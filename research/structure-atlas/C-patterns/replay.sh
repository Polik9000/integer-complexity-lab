#!/bin/bash
# Regenerate all analysis outputs in a fresh directory, retaining the pinned references.
set -euo pipefail
export LC_ALL=C.UTF-8 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 1950000
ulimit -t 600
ref="$(cd "$(dirname "$0")" && pwd)"
run=$(mktemp -d "$W/replay.XXXXXXXX")
echo "Replay in $run"
cp "$ref"/*.py "$ref"/*.cpp "$run/"
mkdir "$run/data"
cd "$run"
python3 dense.py train > data/dense-train.json
python3 calibration.py > data/calibration.json
python3 dense.py test > data/dense-test.json
python3 wide.py low
python3 wide.py high
python3 joint.py > data/joint.txt
python3 prefixes.py > data/prime-prefix.csv
for p in train test wide-low wide-high; do
    python3 compare.py "$p"
done > data/baselines.jsonl
for script in sparse stress bounds strata; do
    python3 "$script.py" > "data/$script.json"
done
diff -rq "$ref/data" data
echo 'All analysis files match.'

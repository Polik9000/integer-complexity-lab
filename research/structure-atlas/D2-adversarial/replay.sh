#!/usr/bin/env bash
# Usage: bash replay.sh PATH_TO_REPOSITORY NEW_OUTPUT_DIRECTORY
set -euo pipefail
test "$#" = 2
repo=$(realpath "$1")
here=$(cd "$(dirname "$0")" && pwd)
mkdir -- "$2"
work=$(realpath "$2")
export LC_ALL=C.UTF-8 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
a=70d0c6226ec4da40e581334ff473f6e300f90d73
b=c847aec7416d14e6d1ba49b5699003cedb3f62a4
c=48f5a47259b9461bbab543cc8df6df4474949af7
export GIT_NO_REPLACE_OBJECTS=1
for pin in "$a" "$b" "$c"; do
    git -C "$repo" cat-file -e "$pin^{commit}"
done
git -C "$repo" ls-tree -r "$c" -- research/structure-atlas/C-patterns/{RIGIDITY,PATTERNS,THEOREMS}.md
mkdir "$work/A" "$work/B"
git -C "$repo" archive "$a" algorithms tests/test_structure_atlas.py research/structure-atlas/A-data | tar -xf - -C "$work/A"
git -C "$repo" archive "$b" research/structure-atlas/B-audit | tar -xf - -C "$work/B"
A="$work/A/research/structure-atlas/A-data"
B="$work/B/research/structure-atlas/B-audit"
python3 "$A/release.py"
python3 "$A/atlas.py" build "$work/1m" --limit 1000000 > "$work/dense.log"
python3 "$A/compact.py" "$work/400m" 400000000 > "$work/wide.log"
chmod -R a-w "$work/1m" "$work/400m"
verify_snapshots() {
    python3 "$B/preflight.py" "$A" "$work/1m" "$work/400m"
}
verify_snapshots
g++ -std=c++17 -O3 -Wall -Wextra -Werror "$here/chains.cpp" -o "$work/chains"
"$work/chains" "$work/400m" > "$work/chains.txt"
g++ -std=c++17 -O3 -Wall -Wextra -Werror "$here/separation.cpp" -o "$work/separation"
"$work/separation" "$work/1m/cost.bin" > "$work/separation.txt"
python3 "$here/trees.py" "$A" "$B" "$work" > "$work/trees.txt"
python3 "$here/offsets.py" "$work" > "$work/offsets.txt"
python3 "$here/plans.py" > "$work/plans.txt"
verify_snapshots
for result in chains separation trees offsets plans; do
    cmp "$here/$result.txt" "$work/$result.txt"
    echo "matched $result.txt"
done

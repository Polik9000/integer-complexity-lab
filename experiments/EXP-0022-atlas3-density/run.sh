#!/usr/bin/env bash
# Run from any directory. The caller supplies the table and a scratch directory.
set -euo pipefail
table=$(realpath "${1:?cost.bin}")
mkdir -p "${2:?output directory}"
out=$(realpath "$2")
cd "$(dirname "$0")"
test "$(wc -c < "$table")" -eq 4000000001
echo "3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284  $table" | sha256sum -c -
g++ -std=c++17 -O3 -Wall -Wextra -Werror -o "$out/scan" scan.cpp
python3 edges.py 1333333333 | "$out/scan" "$table" > "$out/cells.csv"
python3 analyse.py "$out/cells.csv" "$out"
python3 family.py "$table" > "$out/family.csv"
for name in windows relative family; do cmp "$name.csv" "$out/$name.csv"; done
sha256sum "$out/cells.csv"
g++ -std=c++17 -O3 -Wall -Wextra -Werror -DRAW_COST -o "$out/raw" scan.cpp
"$out/raw" "$table" > "$out/raw.csv"
python3 histories.py "$out/raw.csv" "$out/cells.csv" "$out/histories.csv"
cmp histories.csv "$out/histories.csv"
sha256sum "$out/raw.csv"
python3 profiles.py "$table" > "$out/profiles.csv"
cmp profiles.csv "$out/profiles.csv"

#!/usr/bin/env bash
# EXP-0011: exact table C(1..4e9), independent recurrence check, censored density statistics.
# Usage: run.sh WORKDIR   (needs ~4.5 GB RAM, ~4 GB disk; nothing is written into the repo)
set -euo pipefail
W=${1:?WORKDIR}; R=$(cd "$(dirname "$0")/../.." && pwd); T=$R/research/atlas2/T0001-density-base
N=${N:-4000000000}
mkdir -p "$W"; cd "$W"
gcc -O3 -march=native -o ctab "$R/algorithms/c/complexity_table.c"
gcc -O3 -march=native -Wall -Wextra -Werror -o verify_table "$R/experiments/EXP-0011-unstable-density-4e9/verify_table.c"
for p in density inherit kdelta thm9check; do gcc -O3 -march=native -Wall -o $p "$T/$p.c"; done
/usr/bin/time -v ./ctab "$N" cost.bin > build.txt 2> build.time
sha256sum cost.bin > cost.sha256
/usr/bin/time -v ./verify_table cost.bin > verify.json 2> verify.time
/usr/bin/time -v ./density cost.bin > density.jsonl 2> density.time
/usr/bin/time -v ./inherit cost.bin > inherit.jsonl 2> inherit.time
./kdelta cost.bin 4 > kd4.jsonl
./thm9check cost.bin > thm9.json
echo done

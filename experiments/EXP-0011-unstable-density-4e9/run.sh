#!/usr/bin/env bash
# EXP-0011: exact table C(1..4e9), independent recurrence check, censored density statistics.
# Usage: run.sh WORKDIR   (needs ~4.5 GB RAM, ~4 GB disk; nothing is written into the repo)
set -euo pipefail
W=${1:?WORKDIR}; R=$(cd "$(dirname "$0")/../.." && pwd); T=$R/research/atlas2/T0001-density-base
N=${N:-4000000000}
mkdir -p "$W"; cd "$W"
# measure CMD... : run CMD, print CPU seconds, wall seconds and peak child RSS (KiB) to stderr
measure() { python3 -c '
import resource, subprocess, sys, time
t = time.time(); r = subprocess.call(sys.argv[1:])
u = resource.getrusage(resource.RUSAGE_CHILDREN)
print(f"cpu_s={u.ru_utime + u.ru_stime:.1f} wall_s={time.time() - t:.1f} maxrss_kib={u.ru_maxrss} exit={r}", file=sys.stderr)
sys.exit(r)' "$@"; }
gcc -O3 -march=native -o ctab "$R/algorithms/c/complexity_table.c"
gcc -O3 -march=native -Wall -Wextra -Werror -o verify_table "$R/experiments/EXP-0011-unstable-density-4e9/verify_table.c"
for p in density inherit kdelta thm9check; do gcc -O3 -march=native -Wall -o $p "$T/$p.c"; done
measure ./ctab "$N" cost.bin > build.txt 2> build.time
sha256sum cost.bin > cost.sha256
measure ./verify_table cost.bin > verify.json 2> verify.time
measure ./density cost.bin > density.jsonl 2> density.time
measure ./inherit cost.bin > inherit.jsonl 2> inherit.time
./kdelta cost.bin 4 > kd4.jsonl
./thm9check cost.bin > thm9.json
echo done

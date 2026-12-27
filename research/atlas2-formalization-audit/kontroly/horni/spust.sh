#!/usr/bin/env bash
# Reprodukce kontrol horní meze (agent review-upper).
# Použití: bash spust.sh <PRACOVNI_ADRESAR> <SESTAVENA_KOPIE_PR34>
#   PRACOVNI_ADRESAR       místo pro tabulku C(n) do 3^18 (387 MB) a binárky
#   SESTAVENA_KOPIE_PR34   adresář s lean/, lean-real/ (sestaveno včetně Mathlib) z git archive afaa260
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../../../.." && pwd)"
WORK="$1"; PR34="$2"
mkdir -p "$WORK"
export PATH="$HOME/.elan/bin:$PATH"
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"

# 1. Přesná tabulka C(n), n <= 3^18 (asi 1 min, 0,4 GB RAM)
gcc -O2 -o "$WORK/complexity_table" "$REPO/algorithms/c/complexity_table.c"
[ -f "$WORK/c3p18.bin" ] || "$WORK/complexity_table" 387420489 "$WORK/c3p18.bin"
sha256sum "$WORK/c3p18.bin"   # očekáváno 2d196bed70e8ef1edda1357f3be95097f91bf22bbb7dd55eca824991d4450e0c

# 2. Všechny optimální součty n = x + y <= 3^18 (asi 1 min)
gcc -O2 -Wall -o "$WORK/optsum" "$HERE/optsum.c" -lm
"$WORK/optsum" "$WORK/c3p18.bin" 387420489

# 3. Křížová kontrola tabulky, obálka, přehrání indukce `estimate`, pozorované K (asi 15 s)
python3 "$HERE/analyza.py" "$WORK/c3p18.bin" 387420489 200000 1594323

# 4. Uzávěr závislostí a negativní kontroly (asi 10 s, nic v kopii PR #34 nemění)
( cd "$PR34/lean-real" && lake env lean --run "$HERE/UpperClosure.lean" )
( cd "$PR34/lean-real" && lake env lean "$HERE/UpperPointwiseDirect.lean" )

#!/usr/bin/env bash
# build_measured.sh NAME P [WALL_S] [CAP_MB]
# Build the generated pilot NAME (Data, then the M_* chunk modules with at most P in parallel, then Assembly and
# the statement module), each `lake build` under runlimited.py (wall cap, summed-PSS memory cap). Prints one
# MEASURE line per step on stderr. Run from lean-cert/. Exit code != 0 if any step fails or is killed.
set -euo pipefail
export PATH=$HOME/.elan/bin:$PATH
N=$1; P=$2; WALL=${3:-1800}; CAP=${4:-9000}
RL="python3 $(dirname "$0")/runlimited.py"
$RL "$WALL" "$CAP" -- lake build ICLCert.KPilot.Gen.$N.Data
ls ICLCert/KPilot/Gen/$N/M_*.lean | sed 's#/#.#g; s#\.lean$##' | \
  xargs -P "$P" -I{} $RL "$WALL" "$CAP" -- lake build {}
$RL "$WALL" "$CAP" -- lake build ICLCert.KPilot.Gen.$N.Assembly
$RL "$WALL" "$CAP" -- lake build ICLCert.KPilot.$N

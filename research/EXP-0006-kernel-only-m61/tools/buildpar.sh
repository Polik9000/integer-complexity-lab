#!/usr/bin/env bash
# buildpar.sh NAME P : build the generated pilot NAME with at most P chunk modules in parallel
set -euo pipefail
export PATH=$HOME/.elan/bin:$PATH
N=$1; P=$2
lake build ICLCert.KPilot.Gen.$N.Data 2>&1 | grep -E "error|Built" || true
ls ICLCert/KPilot/Gen/$N/M_*.lean | sed 's#/#.#g; s#\.lean$##' | \
  xargs -P "$P" -I{} sh -c 'lake build {} 2>&1 | grep -E "error|Built {}" ' 
lake build ICLCert.KPilot.$N 2>&1 | grep -E "error|axioms|Built ICLCert.KPilot.$N"

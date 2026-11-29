#!/usr/bin/env bash
# EXP-0007: end-to-end audit of one Architecture D pilot (the procedure proposed for k = 61, rehearsed on K40).
#
#   scripts/audit_pilot.sh NAME AUDITMOD P LOGDIR      e.g.  scripts/audit_pilot.sh K40 ICLCert.Audit.Pilot 2 /tmp/audit
#
# Run from lean-cert/ in a checkout whose tracked files are clean. Steps (each logged under LOGDIR, measured by
# runlimited.py: wall, CPU, peak summed PSS, largest single-process RSS):
#   0  environment and toolchain identity          5  leanchecker replay of every project module in the closure
#   1  provenance: SHA256SUMS, TRUSTED.sha256,      6  leanexport of the pinned theorem and its target
#      Basic.lean copies, lint --regen               7  nanoda (axiom whitelist, hard error) and con-leche on the export
#   2  clean project build state, no -D options     8  negative controls: pinned-statement swap, raised claim,
#   3  measured build of NAME + AUDITMOD               stale-data byte flip, planted axiom/sorry; then restore + re-verify
#   4  exact axiom whitelist + pinned types/targets
# Exit 0 iff every required step passed and every negative control was rejected.
set -uo pipefail
NAME=$1; AUDIT=$2; P=$3; LOG=$4
export PATH=$HOME/.elan/bin:$PATH
mkdir -p "$LOG"
HERE=$(pwd); RL="python3 $HERE/../research/EXP-0007-kpilot-hardening/tools/runlimited.py"
K=${NAME#K}; LC=$(echo "$NAME" | tr 'A-Z' 'a-z')
N=$(python3 -c "import json;print(json.load(open('data/kp/$NAME/MANIFEST.json'))['statement']['N'])")
B=$(python3 -c "import json;print(json.load(open('data/kp/$NAME/MANIFEST.json'))['statement']['B'])")
FAILS=0
step() { echo "== $1" | tee -a "$LOG/summary.txt"; }
ok()   { echo "   PASS $1" | tee -a "$LOG/summary.txt"; }
bad()  { echo "   FAIL $1" | tee -a "$LOG/summary.txt"; FAILS=$((FAILS+1)); }
run()  { local tag=$1; shift; $RL "$@" > "$LOG/$tag.log" 2>&1; local rc=$?; grep MEASURE "$LOG/$tag.log" | sed "s/^/   [$tag] /; s/ cmd=.*//" | tee -a "$LOG/summary.txt"; return $rc; }

step "0 environment"
{ git rev-parse HEAD; git status --porcelain --untracked-files=no; lean --version; lake --version
  grep -m1 "model name" /proc/cpuinfo; nproc; grep MemTotal /proc/meminfo; uname -sr; python3 --version
  TC=$(dirname "$(readlink -f "$(which lean)")")
  sha256sum "$TC"/lean "$TC"/leanchecker "$TC"/leanexport "$TC"/nanoda_bin "$TC"/con-leche
  cat lean-toolchain; python3 -c "import json;print([p['rev'] for p in json.load(open('lake-manifest.json'))['packages'] if p['name']=='mathlib'])"
} > "$LOG/environment.txt" 2>&1
test -z "$(git status --porcelain --untracked-files=no)" && ok "tracked files clean" || bad "tracked files modified (see environment.txt)"

step "1 provenance"
sha256sum -c --quiet "data/kp/$NAME/SHA256SUMS" && ok "data/kp/$NAME/SHA256SUMS" || bad "SHA256SUMS"
sha256sum -c --quiet TRUSTED.sha256 && ok "TRUSTED.sha256 (hand-written trusted sources)" || bad "TRUSTED.sha256"
for f in Basic.lean PoC/Selfridge.lean PoC/Checker.lean Certificates/M61.lean; do
  cmp -s "../lean/IntegerComplexity/$f" "IntegerComplexity/$f" || bad "copy of $f differs from lean/"; done
python3 -I scripts/lint_kpilot.py "$NAME" --regen --statement "ICLCert/KPilot/$NAME.lean" > "$LOG/lint.log" 2>&1 \
  && ok "lint --regen --statement" || bad "lint (see lint.log)"
grep -nE "leanOptions|moreLeanArgs|moreServerArgs|weakLeanArgs|debug\." lakefile.toml && bad "lakefile sets Lean options" || ok "lakefile sets no Lean options"

step "2 clean project build state"
rm -rf .lake/build && ok "removed .lake/build (Mathlib binary cache in .lake/packages kept)"

step "3 build"
run build_core 3600 9000 -- lake build ICLCert.KPilot.Sound ICLCert.KPilot.FastSound ICLCert.Audit.Target || bad "core build"
../research/EXP-0007-kpilot-hardening/tools/build_measured.sh "$NAME" "$P" 3600 9500 > "$LOG/build_$NAME.log" 2>&1 \
  && ok "build $NAME" || bad "build $NAME"
grep MEASURE "$LOG/build_$NAME.log" | sed "s/^/   [build] /; s/ cmd='lake build / /; s/'$//" | tee -a "$LOG/summary.txt"
run build_audit 3600 9000 -- lake build "$AUDIT" && ok "build $AUDIT" || bad "build $AUDIT"

step "4 exact axiom whitelist, pinned types, pinned target definitions"
run axioms 900 9000 -- lake env lean --run scripts/AxiomCheck.lean "$AUDIT" -- ICLCert.K.kcert_sound ICLCert.K.kcertF_sound \
  "kp${K}_lb" "ICLCert.Audit.final$NAME:=ICLCert.Audit.Target$NAME" "ICLCert.Audit.Target$NAME=$N/$B" \
  && ok "AxiomCheck" || bad "AxiomCheck"
grep -E "^(OK|FAIL)" "$LOG/axioms.log" | sed 's/^/   /' | tee -a "$LOG/summary.txt"

step "5 leanchecker replay (project closure of $AUDIT)"
MODS=$(python3 -I scripts/closure.py "$AUDIT" | tr '\n' ' ')
echo "$MODS" > "$LOG/leanchecker_modules.txt"
run leanchecker 7200 9500 -- lake env leanchecker $MODS && ok "leanchecker ($(echo $MODS | wc -w) modules)" || bad "leanchecker"

step "6 export"
run export 3600 9000 -- sh -c "lake env leanexport $AUDIT -- ICLCert.Audit.final$NAME ICLCert.Audit.Target$NAME > $LOG/export.ndjson" \
  && ok "leanexport" || bad "leanexport"
echo "   export: $(wc -c < "$LOG/export.ndjson") bytes, $(wc -l < "$LOG/export.ndjson") lines, sha256 $(sha256sum "$LOG/export.ndjson" | cut -c1-64)" | tee -a "$LOG/summary.txt"

step "7 independent checkers on the export"
cat > "$LOG/nanoda.json" <<EOF
{"export_file_path":"$LOG/export.ndjson","permitted_axioms":["propext","Classical.choice","Quot.sound"],
 "unpermitted_axiom_hard_error":true,"nat_extension":true,"string_extension":true,"print_success_message":true}
EOF
run nanoda 7200 9000 -- lake env nanoda_bin "$LOG/nanoda.json" && ok "nanoda" || bad "nanoda"
tail -3 "$LOG/nanoda.log" | grep -v MEASURE | sed 's/^/   /' | tee -a "$LOG/summary.txt"
run conleche 7200 9000 -- lake env con-leche "$LOG/export.ndjson" && ok "con-leche" || bad "con-leche"
tail -3 "$LOG/conleche.log" | grep -v MEASURE | sed 's/^/   /' | tee -a "$LOG/summary.txt"

step "8 negative controls (each must be REJECTED)"
NEG=$LOG/neg; mkdir -p "$NEG"
cat > "$NEG/PinNeg.lean" <<EOF
import ICLCert.Audit.Target
open IntegerComplexity
instance (priority := high) evilOfNat : OfNat Nat $B := ⟨1⟩
theorem fake : LowerBound (2 ^ $K - 1) $B := lowerBound_one _
theorem pinned : ICLCert.Audit.Target$NAME := fake
EOF
run neg_pin 600 7000 -- lake env lean "$NEG/PinNeg.lean" && bad "statement swap was ACCEPTED" || ok "statement swap rejected: $(grep -m1 -o 'error[^:]*: [A-Za-z ]*' "$LOG/neg_pin.log")"
# raised claim and stale data use a disposable copy under data/kp/NEG$NAME (the loader only reads data/kp/<NAME>/...)
D=data/kp/NEG$NAME; rm -rf "$D"; mkdir -p "$D"
LAST=$(ls data/kp/$NAME/G_*.txt | tail -1); ROOT=$(tail -1 "$LAST")
echo "$ROOT" | awk '{print $1, $2 + 1, $3}' > "$D/G_0000.txt"; echo "$ROOT" > "$D/G_0001.txt"
echo "   root entry: $ROOT -> raised: $(cat "$D/G_0000.txt")" | tee -a "$LOG/summary.txt"
cp data/kp/$NAME/G_0000.txt "$D/G_0002.txt"
python3 - "$D" <<'EOF'
import sys
p = sys.argv[1] + "/G_0002.txt"; b = bytearray(open(p, "rb").read())
i = b.index(b" ") - 1; b[i] = ord("7") if b[i] != ord("7") else ord("3"); open(p, "wb").write(bytes(b))
EOF
guard() { python3 -c "
import sys; sys.path.insert(0,'scripts'); import gen_kpilot as g; b=open('$1','rb').read(); print(len(b), g.fnv1a64(b))"; }
ORIGG=$(grep -m1 "Gc0000 " "ICLCert/KPilot/Gen/$NAME/Data.lean" | awk '{print $4, $5}')
cat > "$NEG/Raised.lean" <<EOF
import ICLCert.KPilot.Gen.$NAME.Data
open ICLCert.K
kdata_tree NegRaised "$D/G_0000.txt" $(guard "$D/G_0000.txt")
theorem raised : NegRaised.allB (claimChk ICLCert.KPilot.$NAME.G ICLCert.KPilot.$NAME.P) = true := by decide +kernel
EOF
sed "s#G_0000.txt\" .*#G_0001.txt\" $(guard "$D/G_0001.txt")#; s/raised/genuine/g; s/NegRaised/NegGenuine/g" "$NEG/Raised.lean" > "$NEG/Genuine.lean"
cat > "$NEG/Stale.lean" <<EOF
import ICLCert.KPilot.Load
kdata_tree NegStale "$D/G_0002.txt" $ORIGG
EOF
run neg_genuine 900 7000 -- lake env lean "$NEG/Genuine.lean" && ok "positive control: genuine root entry accepted" || bad "genuine root entry rejected"
run neg_raised 900 7000 -- lake env lean "$NEG/Raised.lean" && bad "raised claim was ACCEPTED" || ok "raised root claim rejected: $(grep -m1 -o 'decide. [a-z ]*' "$LOG/neg_raised.log")"
run neg_stale 600 7000 -- lake env lean "$NEG/Stale.lean" && bad "modified data file was ACCEPTED" || ok "one-byte change refused: $(grep -m1 -o 'stale or modified data file' "$LOG/neg_stale.log")"
run neg_axbuild 900 7000 -- lake build ICLCert.Test.NegAxiom || bad "NegAxiom build"
for c in ICLCert.Test.NegAxiom.bad_lb ICLCert.Test.NegAxiom.sorry_lb ICLCert.Test.NegAxiom.too_few \
         ICLCert.Test.NegAxiom.pinned_wrong "ICLCert.Test.NegAxiom.too_few:=ICLCert.Audit.Target$NAME" \
         "kp${K}_lb:=ICLCert.Audit.Target$NAME" "ICLCert.Audit.Target$NAME=$N/$((B+1))"; do
  if lake env lean --run scripts/AxiomCheck.lean ICLCert.Test.NegAxiom "$AUDIT" -- "$c" >> "$LOG/neg_axioms.log" 2>&1; then
    bad "axiom/pin control $c was ACCEPTED"; else ok "axiom/pin control $c rejected"; fi
done
rm -rf "$D"
sha256sum -c --quiet "data/kp/$NAME/SHA256SUMS" && test ! -e "$D" && ok "disposable copies removed; SHA256SUMS re-verified" || bad "restore"

echo "== result: $FAILS failure(s)" | tee -a "$LOG/summary.txt"
exit $((FAILS > 0))

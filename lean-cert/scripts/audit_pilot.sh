#!/usr/bin/env bash
# EXP-0007: end-to-end audit of one Architecture D pilot (the procedure proposed for k = 61, rehearsed on K40).
#
#   scripts/audit_pilot.sh NAME AUDITMOD FINAL TARGET P LOGDIR
#   e.g. scripts/audit_pilot.sh K40 ICLCert.Audit.Pilot ICLCert.Audit.finalK40 ICLCert.Audit.TargetK40 2 /tmp/audit
#
# Run from lean-cert/ in a checkout whose tracked files are clean. N and B come from the PINNED target line in
# scripts/axioms-ci.txt (hashed in TRUSTED.sha256), never from the dataset's own manifest (round-2 R2-A1); the manifest
# must agree. Every step is logged under LOGDIR and measured by runlimited.py (wall, CPU, peak summed PSS, largest RSS).
#   0 environment + real toolchain hashes        5 leanchecker, one process per project module of the closure
#   1 provenance (SHA256SUMS, TRUSTED.sha256,      (closure read from the .olean headers, cross-checked with the
#     Basic copies, lint --regen --statement,      source parser); project .olean hashes before/after
#     lakefile options, shadow .olean scan)      6 leanexport of FINAL and TARGET; independent Python scan
#   2 clean project build state                  7 nanoda (whitelist, hard error) + its negative control; con-leche
#   3 measured build of NAME and AUDITMOD        8 negative controls: each must fail FOR THE EXPECTED REASON
#   4 exact axioms, pinned type, pinned target,
#     Basic fingerprints
# Exit 0 iff every required step passed and every negative control was rejected for the expected reason.
set -uo pipefail
NAME=$1; AUDIT=$2; FINAL=$3; TARGET=$4; P=$5; LOG=$6
export PATH=$HOME/.elan/bin:$PATH
mkdir -p "$LOG"; : > "$LOG/summary.txt"
HERE=$(pwd); RL="python3 $HERE/../research/EXP-0007-kpilot-hardening/tools/runlimited.py"
FAILS=0
step() { echo "== $1" | tee -a "$LOG/summary.txt"; }
ok()   { echo "   PASS $1" | tee -a "$LOG/summary.txt"; }
bad()  { echo "   FAIL $1" | tee -a "$LOG/summary.txt"; FAILS=$((FAILS+1)); }
run()  { local tag=$1; shift; $RL "$@" > "$LOG/$tag.log" 2>&1; local rc=$?; grep MEASURE "$LOG/$tag.log" | sed "s/^/   [$tag] /; s/ cmd=.*//" | tee -a "$LOG/summary.txt"; return $rc; }
# a negative control passes only if the command fails AND its log contains the expected message
expect_fail() { local tag=$1 pat=$2 what=$3; shift 3
  if run "$tag" 900 7000 "$@"; then bad "$what: ACCEPTED"
  elif grep -q -- "$pat" "$LOG/$tag.log"; then ok "$what: rejected ($pat)"
  else bad "$what: failed, but not with the expected message '$pat' (see $tag.log)"; fi; }

PIN=$(grep -E "^$TARGET=[0-9]+/[0-9]+$" scripts/axioms-ci.txt) || { echo "no pinned target $TARGET in scripts/axioms-ci.txt"; exit 2; }
N=${PIN#*=}; N=${N%/*}; B=${PIN#*/}
K=$(python3 -c "n=$N+1; k=n.bit_length()-1; print(k if n==1<<k else 'x')")
STMT=ICLCert/KPilot/$NAME.lean
THM=$(sed -nE 's/^theorem ([a-z0-9_]+) : .*/\1/p' "$STMT")
echo "target $TARGET = LowerBound $N $B (2^$K - 1); dataset $NAME; statement $STMT ($THM); final $FINAL" | tee -a "$LOG/summary.txt"

step "0 environment"
TC="$(lean --print-prefix)/bin"     # the real toolchain, not the elan proxy
{ git rev-parse HEAD; git status --porcelain --untracked-files=no; lean --version; lake --version
  grep -m1 "model name" /proc/cpuinfo; nproc; grep MemTotal /proc/meminfo; uname -sr; python3 --version
  sha256sum "$TC"/lean "$TC"/leanchecker "$TC"/leanexport "$TC"/nanoda_bin "$TC"/con-leche
  cat lean-toolchain; python3 -c "import json;print([p['rev'] for p in json.load(open('lake-manifest.json'))['packages'] if p['name']=='mathlib'])"
} > "$LOG/environment.txt" 2>&1
test -z "$(git status --porcelain --untracked-files=no)" && ok "tracked files clean" || bad "tracked files modified (see environment.txt)"

step "1 provenance"
sha256sum -c --quiet "data/kp/$NAME/SHA256SUMS" && ok "data/kp/$NAME/SHA256SUMS" || bad "SHA256SUMS"
sha256sum -c --quiet TRUSTED.sha256 && ok "TRUSTED.sha256 (hand-written trusted sources, audit tools)" || bad "TRUSTED.sha256"
for f in Basic.lean PoC/Selfridge.lean PoC/Checker.lean Certificates/M61.lean; do
  cmp -s "../lean/IntegerComplexity/$f" "IntegerComplexity/$f" || bad "copy of $f differs from lean/"; done
python3 -I scripts/lint_kpilot.py "$NAME" --regen --statement "$STMT" > "$LOG/lint.log" 2>&1 \
  && ok "lint --regen --statement" || bad "lint (see lint.log)"
python3 -c "import json,sys; s=json.load(open('data/kp/$NAME/MANIFEST.json'))['statement']; sys.exit(0 if (int(s['N']),s['B'])==($N,$B) else 1)" \
  && ok "manifest statement = pinned target ($N, $B)" || bad "manifest statement differs from the pinned target"
grep -nE "leanOptions|moreLeanArgs|moreServerArgs|weakLeanArgs|debug\." lakefile.toml && bad "lakefile sets Lean options" || ok "lakefile sets no Lean options"
# exact module roots only (a first version also matched the legitimate dependency LeanSearchClient)
SH=$(find .lake/packages -regextype posix-extended -regex '.*/lib/lean/(ICLCert|ICLCertCore|IntegerComplexity|Lean|Init|Std|Lake)(\..*|/.*)' 2>/dev/null | head -5)
test -z "$SH" && ok "no project/Lean/Init/Std/Lake .olean shadowed under .lake/packages" || bad "shadowing candidates: $SH"

step "2 clean project build state"
rm -rf .lake/build && ok "removed .lake/build (Mathlib binary cache in .lake/packages kept)"

step "3 build"
run build_core 3600 9000 -- lake build ICLCert.KPilot.Sound ICLCert.KPilot.FastSound ICLCert.Audit.Target || bad "core build"
../research/EXP-0007-kpilot-hardening/tools/build_measured.sh "$NAME" "$P" 3600 9500 > "$LOG/build_$NAME.log" 2>&1 \
  && ok "build $NAME" || bad "build $NAME"
grep MEASURE "$LOG/build_$NAME.log" | sed "s/^/   [build] /; s/ cmd='lake build / /; s/'$//" | tee -a "$LOG/summary.txt"
run build_audit 3600 9000 -- lake build "$AUDIT" ICLCert.KPilot.FastSound ICLCert.Test.NegAxiom && ok "build $AUDIT" || bad "build $AUDIT"
find .lake/build/lib/lean -name '*.olean' | sort | xargs sha256sum > "$LOG/oleans_before.sha256"

step "4 exact axiom whitelist, pinned type, pinned target, Basic fingerprints"
run axioms 900 9000 -- lake env lean --run scripts/AxiomCheck.lean "$AUDIT" ICLCert.KPilot.FastSound -- \
  ICLCert.K.kcert_sound ICLCert.K.kcertF_sound "$THM" "$FINAL:=$TARGET" "$PIN" $(grep '#' scripts/axioms-ci.txt) \
  && ok "AxiomCheck" || bad "AxiomCheck"
grep -E "^(OK|FAIL)" "$LOG/axioms.log" | sed 's/^/   /' | tee -a "$LOG/summary.txt"

step "5 leanchecker replay (project closure of $AUDIT, one process per module)"
run closure 900 6000 -- lake env lean --run scripts/ModClosure.lean "$AUDIT" || bad "ModClosure"
grep -v MEASURE "$LOG/closure.log" > "$LOG/leanchecker_modules.txt"
python3 -I scripts/closure.py "$AUDIT" | diff -q - "$LOG/leanchecker_modules.txt" > /dev/null \
  && ok "closure from .olean headers = closure from sources ($(wc -l < "$LOG/leanchecker_modules.txt") modules)" \
  || bad "closure lists differ (olean headers vs sources)"
LCF=0
for m in $(cat "$LOG/leanchecker_modules.txt"); do
  run "leanchecker_$m" 3600 9500 -- lake env leanchecker "$m" > /dev/null || { LCF=1; echo "   leanchecker FAILED on $m" | tee -a "$LOG/summary.txt"; }
done
test $LCF = 0 && ok "leanchecker: all modules replayed, rc 0" || bad "leanchecker"
grep -h MEASURE "$LOG"/leanchecker_*.log | python3 -c "
import sys,re; c=w=0; m=0
for l in sys.stdin:
  c+=float(re.search(r'cpu=([\d.]+)',l)[1]); w+=float(re.search(r'wall=([\d.]+)',l)[1]); m=max(m,int(re.search(r'max_single_proc_rss=(\d+)',l)[1]))
print('   leanchecker total: wall %.0f s, cpu %.0f s, max single-process RSS %d MB'%(w,c,m))" | tee -a "$LOG/summary.txt"

step "6 export"
run export 3600 9000 -- sh -c "lake env leanexport $AUDIT -- $FINAL $TARGET > $LOG/export.ndjson" && ok "leanexport" || bad "leanexport"
echo "   export: $(wc -c < "$LOG/export.ndjson") bytes, $(wc -l < "$LOG/export.ndjson") lines, sha256 $(sha256sum "$LOG/export.ndjson" | cut -c1-64)" | tee -a "$LOG/summary.txt"
python3 -I scripts/scan_export.py "$LOG/export.ndjson" --expect-axioms propext,Classical.choice,Quot.sound \
  --target-def "$TARGET" "$N" "$B" > "$LOG/scan_export.log" 2>&1 && ok "independent export scan (axioms, no unsafe, target value)" || bad "export scan (see scan_export.log)"

step "7 independent checkers on the export"
nanoda_cfg() { printf '{"export_file_path":"%s","permitted_axioms":["propext","Classical.choice","Quot.sound"],"unpermitted_axiom_hard_error":true,"nat_extension":true,"string_extension":true,"print_success_message":true}\n' "$1" > "$2"; }
nanoda_cfg "$LOG/export.ndjson" "$LOG/nanoda.json"
run nanoda 7200 9000 -- lake env nanoda_bin "$LOG/nanoda.json" && ok "nanoda" || bad "nanoda"
grep -v MEASURE "$LOG/nanoda.log" | head -3 | sed 's/^/   /' | tee -a "$LOG/summary.txt"
lake env leanexport ICLCert.Test.NegAxiom -- ICLCert.Test.NegAxiom.bad_lb > "$LOG/neg_export.ndjson" 2>/dev/null
nanoda_cfg "$LOG/neg_export.ndjson" "$LOG/nanoda_neg.json"
expect_fail nanoda_neg "planted" "nanoda negative control (export using a planted axiom)" -- lake env nanoda_bin "$LOG/nanoda_neg.json"
if [ "${CONLECHE:-1}" = 0 ]; then
  echo "   SKIP con-leche (CONLECHE=0: not run in this pass; see the audit report for why)" | tee -a "$LOG/summary.txt"
else
  run conleche 7200 9000 -- lake env con-leche --jobs=1 "$LOG/export.ndjson" && ok "con-leche" || bad "con-leche (not completed within the caps; see conleche.log)"
  grep -v MEASURE "$LOG/conleche.log" | tail -2 | sed 's/^/   /' | tee -a "$LOG/summary.txt"
fi

step "8 negative controls (each must be REJECTED for the expected reason)"
NEG=$LOG/neg; mkdir -p "$NEG"
cat > "$NEG/PinNeg.lean" <<EOF
import ICLCert.Audit.Target
open IntegerComplexity
instance (priority := high) evilOfNat : OfNat Nat $B := ⟨1⟩
theorem fake : LowerBound (2 ^ $K - 1) $B := lowerBound_one _
theorem pinned : $TARGET := fake
EOF
expect_fail neg_pin "Type mismatch" "statement swap via an OfNat instance" -- lake env lean "$NEG/PinNeg.lean"
D=data/kp/NEG$NAME; rm -rf "$D"; mkdir -p "$D"
CHK=$(grep -m1 -oE "\((claimChkF?) ICLCert" ICLCert/KPilot/Gen/$NAME/M_*.lean | head -1 | sed -E 's/.*\((claimChkF?) .*/\1/')
LAST=$(ls data/kp/$NAME/G_*.txt | tail -1); ROOT=$(tail -1 "$LAST")
echo "$ROOT" | awk '{print $1, $2 + 1, $3}' > "$D/G_0000.txt"; echo "$ROOT" > "$D/G_0001.txt"
echo "   root entry (m j): $(echo $ROOT | cut -d' ' -f1-2) -> raised: $(cut -d' ' -f1-2 "$D/G_0000.txt"); check function $CHK" | tee -a "$LOG/summary.txt"
cp data/kp/$NAME/G_0000.txt "$D/G_0002.txt"
python3 - "$D" <<'EOF'
import sys
p = sys.argv[1] + "/G_0002.txt"; b = bytearray(open(p, "rb").read())
i = b.index(b" ") - 1; b[i] = ord("7") if b[i] != ord("7") else ord("3"); open(p, "wb").write(bytes(b))
EOF
guard() { python3 -c "
import sys; sys.path.insert(0,'scripts'); import gen_kpilot as g; b=open('$1','rb').read(); print(len(b), g.fnv1a64(b))"; }
ORIGG=$(grep -m1 "Gc0000 " "ICLCert/KPilot/Gen/$NAME/Data.lean" | awk '{print $4, $5}')
for v in Raised:G_0000 Genuine:G_0001; do
  cat > "$NEG/${v%%:*}.lean" <<EOF
import ICLCert.KPilot.Gen.$NAME.Data
open ICLCert.K
kdata_tree Neg${v%%:*} "$D/${v#*:}.txt" $(guard "$D/${v#*:}.txt")
theorem neg_${v%%:*} : Neg${v%%:*}.allB ($CHK ICLCert.KPilot.$NAME.G ICLCert.KPilot.$NAME.P) = true := by decide +kernel
EOF
done
cat > "$NEG/Stale.lean" <<EOF
import ICLCert.KPilot.Load
kdata_tree NegStale "$D/G_0002.txt" $ORIGG
EOF
run neg_genuine 900 7000 -- lake env lean "$NEG/Genuine.lean" && ok "positive control: genuine root entry accepted" || bad "genuine root entry rejected"
expect_fail neg_raised "proved that the proposition" "root claim raised by one" -- lake env lean "$NEG/Raised.lean"
expect_fail neg_stale "stale or modified data file" "one-byte change in a disposable data copy" -- lake env lean "$NEG/Stale.lean"
for c in ICLCert.Test.NegAxiom.bad_lb ICLCert.Test.NegAxiom.sorry_lb ICLCert.Test.NegAxiom.too_few \
         ICLCert.Test.NegAxiom.pinned_wrong "ICLCert.Test.NegAxiom.too_few:=$TARGET" \
         "$THM:=$TARGET" "$TARGET=$N/$((B+1))" "IntegerComplexity.LowerBound#1"; do
  expect_fail "neg_ax_$(echo "$c" | tr -c 'A-Za-z0-9' '_')" "^FAIL" "AxiomCheck control $c" -- \
    lake env lean --run scripts/AxiomCheck.lean ICLCert.Test.NegAxiom "$AUDIT" -- "$c"
done
rm -rf "$D"
find .lake/build/lib/lean -name '*.olean' | sort | xargs sha256sum | diff -q - "$LOG/oleans_before.sha256" > /dev/null \
  && ok "project .olean files unchanged since the build" || bad "project .olean files changed during the audit"
sha256sum -c --quiet "data/kp/$NAME/SHA256SUMS" && test ! -e "$D" && ok "disposable copies removed; SHA256SUMS re-verified" || bad "restore"

echo "== result: $FAILS failure(s)" | tee -a "$LOG/summary.txt"
exit $((FAILS > 0))

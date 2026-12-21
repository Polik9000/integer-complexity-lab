#!/usr/bin/env bash
# F5 audit: run every checker on the clean export and on each tampered copy.
#   bash check_mutants.sh EXPORT.ndjson WORKDIR TARGET_PIN
# Needs leanchecker, nanoda_bin, con-leche and con-ron of the pinned Lean release on PATH.
# Prints one verdict line per file and exits 0 iff every verdict is the expected one.
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd)
export_file=$(realpath "$1"); work=$(realpath -m "$2"); pin=$3
mkdir -p "$work"
python3 -I "$here/mutate_export.py" "$export_file" "$work" > "$work/expected.txt" || exit 1
cmp -s "$export_file" "$work/identity.ndjson" || { echo 'FAIL identity mutation is not byte-identical'; exit 1; }

status=0
printf '%-12s %-8s %-10s %-8s %-12s %-8s %s\n' mutation nanoda con-leche con-ron leanchecker f5_scan verdict
for m in identity swap-proof retype drop-lemma size-two axiom-cheat sorry; do
  f="$work/$m.ndjson"
  python3 -I - "$f" "$work/$m.json" <<'PY'
import json, sys
json.dump(dict(export_file_path=sys.argv[1], permitted_axioms=["propext", "Classical.choice", "Quot.sound"],
               unpermitted_axiom_hard_error=True, nat_extension=True, string_extension=True,
               print_success_message=True), open(sys.argv[2], "w"))
PY
  nanoda_bin "$work/$m.json" > "$work/$m.nanoda" 2>&1; n=$?
  con-leche --jobs=2 "$f" > "$work/$m.con-leche" 2>&1; c=$?
  con-ron --jobs=2 "$f" > "$work/$m.con-ron" 2>&1; r=$?
  leanchecker --from-export "$f" > "$work/$m.leanchecker" 2>&1; l=$?
  python3 -I "$here/f5_scan.py" "$f" --root F5Audit.audit_E \
    --allow-axioms propext,Classical.choice,Quot.sound \
    --type-is F5Audit.audit_E=F5Audit.TargetE --pin "F5Audit.TargetE=$pin" > "$work/$m.f5_scan" 2>&1; s=$?
  # Expected: identity accepted by all; axiom-cheat and sorry accepted only by the
  # kernel replay (no axiom policy); everything else rejected by every checker.
  # swap-proof keeps the pinned statement and only breaks the proof, which f5_scan
  # does not check, so f5_scan accepts it.
  ok=1
  case $m in
    identity) [[ $n == 0 && $c == 0 && $r == 0 && $l == 0 && $s == 0 ]] || ok=0 ;;
    axiom-cheat|sorry) [[ $n != 0 && $c != 0 && $r != 0 && $l == 0 && $s != 0 ]] || ok=0 ;;
    swap-proof) [[ $n != 0 && $c != 0 && $r != 0 && $l != 0 && $s == 0 ]] || ok=0 ;;
    *) [[ $n != 0 && $c != 0 && $r != 0 && $l != 0 && $s != 0 ]] || ok=0 ;;
  esac
  verdict=expected; [[ $ok == 1 ]] || { verdict=UNEXPECTED; status=1; }
  printf '%-12s %-8s %-10s %-8s %-12s %-8s %s\n' "$m" "$n" "$c" "$r" "$l" "$s" "$verdict"
done
echo "--- first diagnostic line of each rejection"
for m in swap-proof retype drop-lemma size-two axiom-cheat sorry; do
  for t in nanoda con-leche con-ron leanchecker f5_scan; do
    msg=$(grep -m1 -E -i 'error|reject|declin|invalid|not implemented|fail|panicked|unpermitted|mismatch|unknown' "$work/$m.$t" | cut -c1-160)
    printf '%-12s %-12s %s\n' "$m" "$t" "${msg:-(accepted)}"
  done
done
exit $status

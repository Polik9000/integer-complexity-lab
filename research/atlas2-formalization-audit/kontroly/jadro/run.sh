#!/usr/bin/env bash
# Nezávislá kontrola Lean důkazů externími jádry (nanoda_lib, lean4lean).
#
#   run.sh setup
#       Naklonuje a sestaví připnuté verze nástrojů do $TOOLS.
#   run.sh check [--negative] [--no-nanoda] [--no-lean4lean] PROJEKT MODUL[,MODUL...] DEKLARACE...
#       V sestaveném lake projektu PROJEKT (toolchain v4.35.0) exportuje DEKLARACE
#       se všemi závislostmi (lean4export, formát NDJSON 3.1.0), ověří, že export
#       obsahuje všechny cíle a jen povolené axiomy, a nechá export zkontrolovat
#       jádry nanoda_lib a lean4lean. S --negative navíc vyrobí z první deklarace
#       pozměněné kopie exportu a vyžaduje, aby je obě jádra odmítla.
#   run.sh selftest
#       Negativní kontroly samotných nástrojů: teorém přidaný bez kontroly jádra
#       (debug.skipKernelTC) a nepovolené axiomy (vlastní axiom, sorryAx).
#
# Proměnné prostředí:
#   TOOLS   adresář s nástroji (výchozí: ${XDG_CACHE_HOME:-$HOME/.cache}/ic-ext-checkers)
#   OUT     výstupní adresář (výchozí: nový adresář z mktemp -d)
#   ALLOWED_AXIOMS  povolené axiomy (výchozí: "propext Classical.choice Quot.sound")
#   LEAN_NUM_THREADS (výchozí 2), NANODA_THREADS (výchozí 2)
#
# Návratový kód je 0 jen tehdy, když všechny požadované kontroly dopadly podle očekávání.
# Exportní soubory mohou mít desítky MB: necommitovat, zaznamenat jen velikost a SHA-256.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="$HERE/nastroje"
TOOLS="${TOOLS:-${XDG_CACHE_HOME:-$HOME/.cache}/ic-ext-checkers}"
ALLOWED_AXIOMS="${ALLOWED_AXIOMS:-propext Classical.choice Quot.sound}"
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
NANODA_THREADS="${NANODA_THREADS:-2}"
export PATH="$HOME/.elan/bin:$HOME/.cargo/bin:/root/.cargo/bin:$PATH"

# Připnuté verze (ověřeno 2026-12-26).
L4E_URL=https://github.com/leanprover/lean4export.git
L4E_REV=5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe   # tag v4.35.0, formát exportu 3.1.0
NANODA_URL=https://github.com/ammkrn/nanoda_lib.git
NANODA_REV=7aa17cf6d5aca6a298db935f5a317076db2d1e25 # master 2026-11-30, crate 0.4.33, formát 3.1.x
L4L_URL=https://github.com/digama0/lean4lean.git
L4L_REV=396a638ba1c05439045caaefbb57d329840835bc    # větev arena-v4.35.0 (režim --import)
TOOLCHAIN="leanprover/lean4:v4.35.0"

L4E_BIN="$TOOLS/lean4export/.lake/build/bin/lean4export"
NANODA_BIN="$TOOLS/nanoda_lib/target/release/nanoda_bin"
L4L_BIN="$TOOLS/lean4lean/.lake/build/bin/lean4lean"

die() { echo "CHYBA: $*" >&2; exit 2; }
log() { echo "== $*"; }

clone_pinned() { # url rev dir
  local url=$1 rev=$2 dir=$3
  if [ ! -d "$dir/.git" ]; then git clone -q "$url" "$dir"; fi
  git -C "$dir" fetch -q origin "$rev" 2>/dev/null || git -C "$dir" fetch -q origin
  git -C "$dir" -c advice.detachedHead=false checkout -q "$rev"
  [ "$(git -C "$dir" rev-parse HEAD)" = "$rev" ] || die "$dir není na $rev"
}

cmd_setup() {
  mkdir -p "$TOOLS"
  log "lean4export $L4E_REV"
  clone_pinned "$L4E_URL" "$L4E_REV" "$TOOLS/lean4export"
  [ "$(cat "$TOOLS/lean4export/lean-toolchain")" = "$TOOLCHAIN" ] || die "lean4export: jiný toolchain"
  (cd "$TOOLS/lean4export" && lake build lean4export)
  log "nanoda_lib $NANODA_REV"
  clone_pinned "$NANODA_URL" "$NANODA_REV" "$TOOLS/nanoda_lib"
  (cd "$TOOLS/nanoda_lib" && CARGO_BUILD_JOBS=2 cargo build --release --locked)
  log "lean4lean $L4L_REV"
  clone_pinned "$L4L_URL" "$L4L_REV" "$TOOLS/lean4lean"
  [ "$(cat "$TOOLS/lean4lean/lean-toolchain")" = "$TOOLCHAIN" ] || die "lean4lean: jiný toolchain"
  (cd "$TOOLS/lean4lean" && lake build lean4lean)
  # lean4lean si podle lake-manifest.json stáhne lean4export (týž commit) a batteries.
  [ "$(git -C "$TOOLS/lean4lean/.lake/packages/lean4export" rev-parse HEAD)" = "$L4E_REV" ] \
    || die "lean4lean používá jiný lean4export"
  log "nástroje připraveny v $TOOLS"
}

nanoda_cfg() { # export_file cfg_file
  local ax="" a
  for a in $ALLOWED_AXIOMS; do ax="$ax${ax:+, }\"$a\""; done
  cat > "$2" <<EOF
{
  "export_file_path": "$1",
  "use_stdin": false,
  "num_threads": $NANODA_THREADS,
  "permitted_axioms": [$ax],
  "unpermitted_axiom_hard_error": true,
  "nat_extension": true,
  "string_extension": true,
  "pp_to_stdout": true,
  "print_success_message": true
}
EOF
}

run_nanoda() { # export_file log -> exit code
  nanoda_cfg "$1" "${2%.log}.json"
  set +e
  python3 -I "$PY/measure.py" nanoda -- "$NANODA_BIN" "${2%.log}.json" > "$2" 2>&1
  local rc=$?
  set -e
  return $rc
}

run_lean4lean() { # export_file log -> exit code
  set +e
  python3 -I "$PY/measure.py" lean4lean -- "$L4L_BIN" --import "$1" > "$2" 2>&1
  local rc=$?
  set -e
  return $rc
}

do_export() { # project mods_csv out_file err_file decls...
  local proj=$1 mods=$2 out=$3 err=$4; shift 4
  local tc
  tc="$(cat "$proj/lean-toolchain")"
  [ "$tc" = "$TOOLCHAIN" ] || die "projekt $proj má toolchain $tc, lean4export je pro $TOOLCHAIN"
  # shellcheck disable=SC2086
  (cd "$proj" && python3 -I "$PY/measure.py" lean4export -- lake env "$L4E_BIN" ${mods//,/ } -- "$@") > "$out" 2> "$err" \
    || die "lean4export selhal (viz $err)"
  if grep -q PANIC "$err"; then die "lean4export hlásí PANIC (chybějící konstanta?), viz $err"; fi
}

check_axioms() { # summary_file
  local line ax a ok
  line="$(grep '^axioms:' "$1")"
  ax="$(echo "$line" | sed -e "s/^axioms: \[//" -e "s/\]$//" -e "s/'//g" -e 's/,/ /g')"
  for a in $ax; do
    ok=0
    for b in $ALLOWED_AXIOMS; do [ "$a" = "$b" ] && ok=1; done
    [ $ok = 1 ] || { echo "NEPOVOLENÝ AXIOM v exportu: $a"; return 1; }
  done
  echo "axiomy v exportu: ${ax:-žádné} (vše povoleno)"
}

describe() { # file
  printf '%s  %s bajtů  %s řádků  sha256 %s\n' "$(basename "$1")" "$(stat -c %s "$1")" \
    "$(wc -l < "$1")" "$(sha256sum "$1" | cut -d' ' -f1)"
}

cmd_check() {
  local negative=0 use_nanoda=1 use_l4l=1
  while [ $# -gt 0 ]; do
    case "$1" in
      --negative) negative=1; shift ;;
      --no-nanoda) use_nanoda=0; shift ;;
      --no-lean4lean) use_l4l=0; shift ;;
      *) break ;;
    esac
  done
  [ $# -ge 3 ] || die "použití: run.sh check [--negative] PROJEKT MODUL[,MODUL...] DEKLARACE..."
  local proj mods
  proj="$(cd "$1" && pwd)"; mods=$2; shift 2
  [ -x "$L4E_BIN" ] || die "chybí $L4E_BIN (spusť run.sh setup)"
  [ $use_nanoda = 0 ] || [ -x "$NANODA_BIN" ] || die "chybí $NANODA_BIN"
  [ $use_l4l = 0 ] || [ -x "$L4L_BIN" ] || die "chybí $L4L_BIN"
  OUT="${OUT:-$(mktemp -d)}"; mkdir -p "$OUT"
  local fail=0
  log "výstup: $OUT"
  log "export: $proj / $mods / $# deklarací"
  do_export "$proj" "$mods" "$OUT/export.ndjson" "$OUT/export.err" "$@"
  cat "$OUT/export.err"
  describe "$OUT/export.ndjson" | tee "$OUT/export.sha256"
  python3 -I "$PY/ndjson_summary.py" "$OUT/export.ndjson" "$@" | tee "$OUT/summary.txt" || { echo "CHYBÍ CÍL v exportu"; fail=1; }
  check_axioms "$OUT/summary.txt" | tee -a "$OUT/summary.txt" || fail=1
  if [ $use_nanoda = 1 ]; then
    log "nanoda_lib"
    if run_nanoda "$OUT/export.ndjson" "$OUT/nanoda.log"; then
      grep -E '^Checked|^\[measure\]|^axiom ' "$OUT/nanoda.log"
    else
      echo "nanoda ODMÍTLA export"; tail -5 "$OUT/nanoda.log"; fail=1
    fi
  fi
  if [ $use_l4l = 1 ]; then
    log "lean4lean"
    if run_lean4lean "$OUT/export.ndjson" "$OUT/lean4lean.log"; then
      grep -E '^checked|^\[measure\]' "$OUT/lean4lean.log"
    else
      echo "lean4lean ODMÍTL export"; grep -m3 'uncaught\|error' "$OUT/lean4lean.log" | cut -c1-300; fail=1
    fi
  fi
  if [ $negative = 1 ]; then
    local d=$1 neg="$OUT/negative"
    mkdir -p "$neg"
    log "negativní kontroly na $d (exportován samostatně, je poslední řádek souboru)"
    do_export "$proj" "$mods" "$neg/base.ndjson" "$neg/base.err" "$d"
    local variants=(base)
    python3 -I "$PY/tamper.py" "$neg/base.ndjson" "$neg/value.ndjson" "$d" value && variants+=(value)
    python3 -I "$PY/tamper.py" "$neg/base.ndjson" "$neg/lit.ndjson" "$d" nat 1 2>/dev/null && variants+=(lit) || true
    python3 -I "$PY/tamper.py" "$neg/base.ndjson" "$neg/swap.ndjson" "$d" swap LE.le 1 2>/dev/null && variants+=(swap) || true
    local v rc
    for v in "${variants[@]}"; do
      for chk in nanoda lean4lean; do
        [ $chk = nanoda ] && [ $use_nanoda = 0 ] && continue
        [ $chk = lean4lean ] && [ $use_l4l = 0 ] && continue
        if [ $chk = nanoda ]; then run_nanoda "$neg/$v.ndjson" "$neg/$v.$chk.log" && rc=0 || rc=$?
        else run_lean4lean "$neg/$v.ndjson" "$neg/$v.$chk.log" && rc=0 || rc=$?; fi
        if [ "$v" = base ]; then
          if [ $rc = 0 ]; then echo "  $v / $chk: přijato (očekáváno)"; else echo "  $v / $chk: ODMÍTNUTO (neočekávané!)"; fail=1; fi
        else
          if [ $rc != 0 ]; then echo "  $v / $chk: odmítnuto, exit $rc (očekáváno)"; else echo "  $v / $chk: PŘIJATO (chyba kontroly!)"; fail=1; fi
        fi
      done
    done
    for v in "${variants[@]}"; do describe "$neg/$v.ndjson"; done | tee "$neg/sha256.txt"
  fi
  if [ $fail = 0 ]; then log "VÝSLEDEK: vše v pořádku"; else log "VÝSLEDEK: SELHÁNÍ"; fi
  return $fail
}

cmd_selftest() {
  OUT="${OUT:-$(mktemp -d)}"; mkdir -p "$OUT"
  local proj="$OUT/kontrola-skiptc" fail=0 rc
  rm -rf "$proj"; mkdir -p "$proj"
  cp "$HERE/kontrola-skiptc/"{SkipTC.lean,AxiomCtl.lean,lakefile.toml,lean-toolchain} "$proj/"
  log "sestavení kontrolního projektu v $proj"
  (cd "$proj" && lake build SkipTC AxiomCtl) > "$OUT/selftest-build.log" 2>&1 || die "build selhal"
  grep "axioms" "$OUT/selftest-build.log" || true
  log "Lean leanchecker (vlastní replay jádra Lean) na SkipTC"
  (cd "$proj" && lake env leanchecker SkipTC) > "$OUT/skiptc.leanchecker.log" 2>&1 && rc=0 || rc=$?
  [ $rc != 0 ] && echo "  leanchecker: odmítnuto (očekáváno)" || { echo "  leanchecker: PŘIJATO"; fail=1; }
  do_export "$proj" SkipTC "$OUT/skiptc.ndjson" "$OUT/skiptc.err" SkipTC.uses_bad
  run_nanoda "$OUT/skiptc.ndjson" "$OUT/skiptc.nanoda.log" && rc=0 || rc=$?
  [ $rc != 0 ] && echo "  skipKernelTC / nanoda: odmítnuto, exit $rc (očekáváno)" || { echo "  skipKernelTC / nanoda: PŘIJATO"; fail=1; }
  run_lean4lean "$OUT/skiptc.ndjson" "$OUT/skiptc.lean4lean.log" && rc=0 || rc=$?
  [ $rc != 0 ] && echo "  skipKernelTC / lean4lean: odmítnuto, exit $rc (očekáváno)" || { echo "  skipKernelTC / lean4lean: PŘIJATO"; fail=1; }
  grep -m1 'uncaught' "$OUT/skiptc.lean4lean.log" | cut -c1-200 || true
  do_export "$proj" AxiomCtl "$OUT/axiomctl.ndjson" "$OUT/axiomctl.err" AxiomCtl.uses_ax AxiomCtl.uses_sorry
  python3 -I "$PY/ndjson_summary.py" "$OUT/axiomctl.ndjson" > "$OUT/axiomctl.summary.txt" || true
  grep '^axioms' "$OUT/axiomctl.summary.txt"
  if check_axioms "$OUT/axiomctl.summary.txt" > /dev/null; then echo "  axiomy / skript: PŘIJATO"; fail=1; else echo "  axiomy / skript: nepovolené axiomy zachyceny (očekáváno)"; fi
  run_nanoda "$OUT/axiomctl.ndjson" "$OUT/axiomctl.nanoda.log" && rc=0 || rc=$?
  [ $rc != 0 ] && echo "  axiomy / nanoda: odmítnuto, exit $rc (očekáváno): $(grep -m1 unpermitted "$OUT/axiomctl.nanoda.log")" \
    || { echo "  axiomy / nanoda: PŘIJATO"; fail=1; }
  echo "  (lean4lean --import axiomy nefiltruje; proto je kontrola axiomů vždy i ve skriptu a v nanodě)"
  if [ $fail = 0 ]; then log "SELFTEST: vše podle očekávání"; else log "SELFTEST: SELHÁNÍ"; fi
  return $fail
}

case "${1:-}" in
  setup) shift; cmd_setup "$@" ;;
  check) shift; cmd_check "$@" ;;
  selftest) shift; cmd_selftest "$@" ;;
  *) sed -n '2,22p' "$0"; exit 2 ;;
esac

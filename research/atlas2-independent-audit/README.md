# Atlas II · reprodukce nezávislé oponentury

Čtěte [REPORT](REPORT.md), [CLAIMS](CLAIMS.md), [PROOF-CHECK](PROOF-CHECK.md), [DEPENDENCIES](DEPENDENCIES.md), [COUNTEREXAMPLES](COUNTEREXAMPLES.md), [LEAN-AUDIT](LEAN-AUDIT.md), [COMPUTATION](COMPUTATION.md), [ORIGINALITY](ORIGINALITY.md), [CORRECTIONS](CORRECTIONS.md) a [PUBLICATION-ASSESSMENT](PUBLICATION-ASSESSMENT.md).

Základ je [PR 32 v revizi ec0eee3](https://github.com/Polik9000/integer-complexity-lab/tree/ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4). Spouštět na větvi auditu v čistém checkoutu obsahujícím i tyto soubory. V následujících blocích je počáteční adresář kořen projektu. Linux 64 bitů, Bash, GCC s GMP, Python 3 s NumPy bez volby `-O`, Lean podle `lean/lean-toolchain`. Kontroly používají assert, nepřidávat `-DNDEBUG`. Potřeba několika GB místa na tabulku a dočasná data, největší pokrytí v paměti vyžaduje několik GB navíc. Velké mezivýsledky jsou lokální. Při dalším pokusu použít nový adresář, generátor tabulky odmítá přepsat starý soubor.

## Nové kontroly

```bash
set -eu
R="$PWD"
A="$R/research/atlas2-independent-audit"
B=$(mktemp -d)
export ICL_COST_BIN="$B/c4.bin"
mkdir -p "$R/scratch-audit"
cd "$A"
g++ -O3 -march=native table.cpp -o "$B/table"
"$B/table" 4000000000 "$ICL_COST_BIN"
sha256sum "$ICL_COST_BIN"
head -c 400000001 "$ICL_COST_BIN" | sha256sum
g++ -O3 extend.cpp -o "$B/extend"
"$B/extend" "$ICL_COST_BIN" > "$B/extend.txt"
cmp "$B/extend.txt" extend.txt
for p in scan primes; do
  g++ -O3 -march=native "$p.cpp" -lgmpxx -lgmp -o "$B/$p"
done
"$B/scan" "$ICL_COST_BIN" > "$B/scan.txt"
cmp "$B/scan.txt" scan.txt
"$B/primes" > "$B/primes.txt"
cmp "$B/primes.txt" primes.txt
for p in examples horizon records sharing sharp; do
  python3 "$p.py" "$ICL_COST_BIN" > "$B/$p.txt"
  cmp "$B/$p.txt" "$p.txt"
done
python3 chains.py > "$B/chains.txt"
cmp "$B/chains.txt" chains.txt
python3 cover.py "$ICL_COST_BIN" "$R/scratch-audit"
python3 tails.py "$ICL_COST_BIN" alt5 > "$B/tails5.txt"
cmp "$B/tails5.txt" tails5.txt
for p in extra valuation; do
  python3 "$p.py" "$ICL_COST_BIN" > "$B/$p.txt"
  cmp "$B/$p.txt" "$p.txt"
done
python3 two.py > "$B/two.txt"
cmp "$B/two.txt" two.txt
cd "$R"
```

Vlastní programy importují pouze standardní knihovny a další soubory auditu s výjimkou `two.py` (řešič T0056), `longblocks.py` (T0050) a `levels.py` (T0015). `tails.py` čte právě ověřený `scan.txt`. V `extend.txt` značí nula nenalezený prefix, v `scan.txt` nenalezený pokles. Otisk `939a78d3…bc6f` v T0056 README 246 odpovídá jen 400 milionům, `3e0f0db5…7284` celým čtyřem miliardám, viz EXP-0011 README 35 a 76.

## Lean

```bash
A="$PWD/research/atlas2-independent-audit"
Blean=$(mktemp -d)
cd lean
lean --version
lake build
lake env leanchecker IntegerComplexity
python3 "$A/axioms.py"
lake env lean "$A/Audit.lean"
lake env lean "$A/AllHeads.lean"
python3 "$A/repair.py" > "$Blean/Fixed.lean"
lake env lean "$Blean/Fixed.lean"
cd ..
```

## Další běhy z původního projektu

Následující příkazy předpokládají stejné `R,A,B,ICL_COST_BIN` jako první blok. Příkaz s poškozenými certifikáty má skončit kódem 1. Pro testy závislé na velikosti souboru použít přesně čtyřmiliardový vstup.

```bash
cd "$A"
python3 levels.py 44 > "$B/levels.txt"
cmp "$B/levels.txt" levels.txt
for k in 40 42 43 44; do
  python3 tails.py "$ICL_COST_BIN" "$k" > "$B/tails$k.txt"
  cmp "$B/tails$k.txt" "tails$k.txt"
done
cd "$R/research/atlas2"
(cd T0015-* && python3 check_cert.py $(ls certs/* | grep -v 249779) tampered/*json) || test "$?" -eq 1
mkdir "$B/T2"
cp T0020-*/*.py "$B/T2/"
(cd "$B/T2" && python3 build.py 34 && python3 test_solver.py && python3 test_cert.py S_upto_34.pkl 300 20261226)
for mode in a lead; do
  (cd T0056-* && python3 stab_r2.py ../T0015-*/covering_S34.txt --mode "$mode" --brute 7)
done
gcc -O3 T0011-*/subtract.c -lm -o "$B/subtract"
"$B/subtract" "$ICL_COST_BIN" 0 0 1300 > "$B/Rstar"
cmp "$B/Rstar" T0014-*/Rstar-1300.txt
python3 -I T0014-*/azcheck.py "$ICL_COST_BIN" "$B/Rstar"
"$B/subtract" "$ICL_COST_BIN" 1001 100000 250 > "$B/subtract-a"
python3 - "$B/subtract-a" <<'PY'
import sys
total=pairs=bad=0
for line in open(sys.argv[1]):
    a,m,h,c,*_=map(int,line.split())
    t=next(i for i in range(2*c+1) if 3**(2*c-i)<=a**6)+4
    total+=t<=m
    pairs+=max(0,m+1-t)
    bad+=h>t
print(total,pairs,bad)
PY
gcc -O3 T0014-*/prodsep.c -o "$B/prodsep"
"$B/prodsep" "$ICL_COST_BIN" 1 120 1 120 | awk '$4>$3{a++}END{print NR,a}'
python3 -I T0017-*/h0010_test.py
(cd T0021-* && python3 hitmargin.py)
gcc -O3 T0033-*/runsq.c -o "$B/runsq"
"$B/runsq" > "$B/runsq.txt"
cmp "$B/runsq.txt" T0033-*/runsq.txt
for f in T0041-*/t41.py T0041-*/t41b.py T0047-*/t47.py; do python3 "$f" "$ICL_COST_BIN"; done
(cd T0050-* && python3 explore_small.py "$ICL_COST_BIN" 2 2187 > "$B/explore.txt" && cmp "$B/explore.txt" explore_small.txt)
(cd "$A" && python3 longblocks.py "$ICL_COST_BIN" > "$B/longblocks.txt" && cmp "$B/longblocks.txt" longblocks.txt)
python3 T0050-*/side.py "$ICL_COST_BIN" 2 2187
python3 T0050-*/side.py "$ICL_COST_BIN" 2187 6561
(cd T0050-* && head -78 test.py | python3 - "$ICL_COST_BIN")
(cd T0049-* && python3 red-team/p_counterexample.py)
python3 T0052-*/negshare.py "$ICL_COST_BIN" 2 729
python3 T0052-*/negshare.py "$ICL_COST_BIN" 729 6561
for l in 18 19; do python3 T0053-*/newmembers.py "$ICL_COST_BIN" fama "$l"; done
python3 T0053-*/newmembers.py "$ICL_COST_BIN" primes 387420489 20000000
python3 T0054-*/deltaprime.py "$ICL_COST_BIN"
(cd T0054-* && python3 revsearch.py "$ICL_COST_BIN" 8 15 36 20 6 "$B/viol.json" && python3 certify_sr.py "$ICL_COST_BIN" "$R" "$B/viol.json")
cd "$R"/experiments/EXP-0021-*
gcc -O3 stats.c -o "$B/stats" -lm
"$B/stats" "$ICL_COST_BIN" > "$B/stats.jsonl"
cmp "$B/stats.jsonl" stats.jsonl
cd "$R"
```

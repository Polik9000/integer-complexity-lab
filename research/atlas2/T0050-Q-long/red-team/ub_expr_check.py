"""T0050 red team: spot-check that ub.py's expressions are genuine certificates: for random n beyond the table (and for
structured n = a*3^K -/+ c), evaluate expr_ub(n) with the strict parser algorithms/expression.py (never eval) and compare
value == n and #ones == UB(n).  Node cap 200 000 per number (as in test.py); aborted numbers are reported.
Usage: python3 ub_expr_check.py <cost.bin>"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..')); sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '..'))
import qlib, ub
from algorithms.expression import evaluate
qlib.load(sys.argv[1])
rng = random.Random(2026)
nums = [rng.randrange(3 ** 21, 3 ** 30) for _ in range(12)]
nums += [a * 3 ** K + s * c for a, K, s, c in ((10859, 24, 1, 1), (10859, 19, -1, 1), (107, 18, -1, 1), (15287, 22, 1, 2))]
ok = bad = ab = 0
for n in nums:
    ub.NODES, ub.CAP = 0, 200000
    try:
        u = ub.UB(n)
    except ub.UBAbort:
        ab += 1; print(f"n={n} aborted"); continue
    finally:
        ub.CAP = None
    e = evaluate(ub.expr_ub(n))
    good = e.value == n and e.ones == u
    ok += good; bad += not good
    print(f"n={n} decimal_digits={len(str(n))} UB={u} ones={e.ones} value_ok={e.value == n} -> {'OK' if good else 'FAIL'}")
print(f"OK {ok}, FAIL {bad}, aborted {ab}")

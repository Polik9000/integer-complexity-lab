"""Certify every side-regime violation in viol.json with the strict parser (red team T0054, MINOR 7).

For each record with side_regime=True: Z = a*3^K - c (minus) or + c (plus) must equal M*r; the expression
(expr(M))*(expr(r)) is built from optimal table expressions (T0050 ub._table_expr; M and r are <= LIM here), parsed by
algorithms/expression.py (value and number of ones), and must have fewer ones than the (Q) bound 3K + C(a) + 2 (resp. +3);
the 3-free parts of M and r must not lie in {1, a}; a must be prime, a = 2 (mod 3). A tampered copy (one extra '+1')
must be rejected by the value check. Prints one summary line per level and a final count.
Usage: python3 certify_sr.py <cost.bin> <repo_root> <viol.json>
"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'T0050-Q-long'))
sys.path.insert(0, sys.argv[2])
import qlib, ub
from qlib import C, tf, is_prime
from algorithms.expression import evaluate

qlib.load(sys.argv[1])
V = [d for d in json.load(open(sys.argv[3])) if d['side_regime']]
t0 = time.time()
ok_all, per = 0, {}
for d in V:
    a, K, c, M, r = d['a'], d['K'], d['c'], d['M'], d['r']
    Z = a * 3 ** K - c if d['side'] == 'minus' else a * 3 ** K + c
    bound = 3 * K + C(a) + (2 if d['side'] == 'minus' else 3)
    assert M <= qlib.LIM and r <= qlib.LIM
    full = f"({ub._table_expr(M)})*({ub._table_expr(r)})"
    ev = evaluate(full)
    tam = evaluate(full[:-1] + "+1)")
    okf = tf(M) not in (1, a) and tf(r) not in (1, a) if d['side'] == 'minus' else tf(min(M, r)) not in (1, a)
    ok = (M * r == Z and ev.value == Z and ev.ones < bound and okf and is_prime(a) and a % 3 == 2
          and tam.value != Z and ev.ones <= d['cost'])
    ok_all += ok
    p = per.setdefault(d['ell'], [0, 0])
    p[0] += 1
    p[1] += ok
    if not ok:
        print("FAIL", d, ev.value == Z, ev.ones, bound, okf)
for l in sorted(per):
    print(f"ell={l}: side-regime violations {per[l][0]}, parser-certified {per[l][1]}")
print(f"total {len(V)}, certified {ok_all}, {time.time() - t0:.1f}s")

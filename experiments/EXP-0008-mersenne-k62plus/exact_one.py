#!/usr/bin/env python3
"""EXP-0008: exact ||2^k-1|| with algorithms/exact_single.py, plus an upper-bound expression with v ones.
Usage: python3 exact_one.py TABLE4e8.bin K OUT_EXPR.json
Prints one JSON line. The expression is rebuilt from the exact search's split decisions and
re-checked here with algorithms/expression.py (no eval); certificates/verify.py is run on OUT_EXPR.json by the driver."""
import json, resource, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from algorithms.exact_table import ByteTable, optimal_expression
from algorithms.exact_single import ExactSearch, divisors
from algorithms.upper_bound_search import PeelSearch
from algorithms.expression import evaluate

sys.setrecursionlimit(100000)
tab = ByteTable(sys.argv[1]); k = int(sys.argv[2]); out = sys.argv[3]
n = 2 ** k - 1
t0 = time.time()
ub = PeelSearch(tab, tab.N, 1, 100).ub(n)
s = ExactSearch(tab)
v = s.complexity(n, ub)
t_exact = time.time() - t0
T = s.T

def build(m, t):
    """Expression for m with exactly t ones (t = ||m||)."""
    if m <= T:
        assert tab[m] == t
        return optimal_expression(m, tab)
    for d in divisors(m):
        if d < 2: continue
        e = m // d
        if d > e: break
        cd = s.at_most(d, t)
        if cd >= t: continue
        ce = s.at_most(e, t - cd)
        if cd + ce == t:
            return f"({build(d, cd)})*({build(e, ce)})"
    x = 1
    while 2 * x <= m and ((x * (m - x)) ** 3 <= 3 ** t):
        cx = tab[x]
        if cx < t:
            y = m - x
            cy = s.at_most(y, t - cx)
            if cx + cy == t:
                return f"{optimal_expression(x, tab)}+{build(y, cy)}"
        x += 1
    raise RuntimeError(f"no split of {m} with {t} ones found")

t1 = time.time()
expr = build(n, v)
ev = evaluate(expr)
assert ev.value == n and ev.ones == v, (ev.value == n, ev.ones, v)
t_expr = time.time() - t1
Path(out).write_text(json.dumps({"id": f"EXP0008-M{k}-UB{v}", "n": str(n), "n_form": f"2^{k}-1", "claim": f"||2^{k}-1|| <= {v}",
    "ones": v, "evidence_status": "COMPUTATIONALLY VERIFIED (upper bound only)", "expression": expr}, indent=1))
print(json.dumps({"k": k, "exact": v, "ub_peel": ub, "peel_tight": ub == v, "calls": s.calls, "sec_exact": round(t_exact, 2),
                  "sec_expr": round(t_expr, 2), "expr_len": len(expr), "maxrss_MB": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024}))

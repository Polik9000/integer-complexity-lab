"""T0050 red team: re-run single heads of T2 (same points, per-head CPU share 25 min / 24, same node cap and memo guard as
test.py) and log the status of EVERY point: evaluated / violation / aborted (node cap) / skipped (time).  Every
certified violation is re-checked independently: Z = x*y, 3-free parts, bound from the exact C(a), expressions
evaluated with the strict parser algorithms/expression.py (value and number of ones).
Usage: python3 t2_probe.py <cost.bin> <head> [<head> ...]
"""
import sys
import os
import math
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '..'))
import qlib
import ub
from algorithms.expression import evaluate

qlib.load(sys.argv[1])
LIM = qlib.LIM
BUDGET = 25 * 60.0


def tf(n):
    while n % 3 == 0:
        n //= 3
    return n


def L3(n):
    t = 0
    while n:
        n //= 3
        t += 1
    return t


for a in map(int, sys.argv[2:]):
    ub._memo.clear()
    t0 = time.process_time()
    Ca = qlib.C(a)
    d = Ca - 3 * math.log(a, 3)
    khi = min(34, math.ceil(4 * d) + 12)
    pts = []
    K = 1
    while a * 3 ** K - 2 <= LIM:
        K += 1
    pts += [('minus', K2, c) for K2 in range(K, khi + 1) for c in (1, 2)]
    b = 1
    while a * 3 ** b + 2 <= LIM:
        b += 1
    pts += [('plus', b2, L) for b2 in range(b, khi + 1) for L in (1, 2)]
    pts.sort(key=lambda p: p[1])
    status = {}
    found = []
    for side, e, v in pts:
        if time.process_time() - t0 > BUDGET / 24:
            status[(side, e, v)] = 'skip'
            continue
        if len(ub._memo) > 300000:
            ub._memo.clear()
        ub.NODES, ub.CAP = 0, 200000
        try:
            if side == 'minus':
                st, w = qlib.minus_violation(a, Ca, e, v, ub=ub.UB)
            else:
                st, w = qlib.plus_violation(a, Ca, e, v, ub=ub.UB)
        except ub.UBAbort:
            status[(side, e, v)] = 'abort'
            continue
        finally:
            ub.CAP = None
        status[(side, e, v)] = st
        if st == 'viol':
            found.append((side, e, v, w))
    cpu = time.process_time() - t0
    print(f"head a={a} delta={d:.3f} len3={L3(a)} K_hi={khi} points={len(pts)} cpu={cpu:.0f}s")
    print(f"  P1 window: minus W_c > {4*d+2:.2f};  P2 window: plus W > {4*d+8:.2f};  "
          f"P3 window: plus W >= {2*(1+L3(a)+2)}")
    for side in ('minus', 'plus'):
        line = []
        for (s, e, v), st in sorted(status.items(), key=lambda kv: (kv[0][1], kv[0][2])):
            if s == side:
                line.append(f"{e - L3(v)}/{v}:{st}")
        print(f"  {side} (W/c_or_L:status): " + " ".join(line))
    ev = {k for k, st in status.items() if st in ('viol', 'ok', 'unk')}
    p1 = [k for k in ev if k[0] == 'minus' and k[1] - 1 > 4 * d + 2]
    p2 = [k for k in ev if k[0] == 'plus' and k[1] - 1 > 4 * d + 8]
    p3 = [k for k in ev if k[0] == 'plus' and k[1] - 1 >= 2 * (1 + L3(a) + 2)]
    print(f"  evaluated points in window P1: {len(p1)}, P2: {len(p2)}, P3: {len(p3)};"
          f" max evaluated W: minus {max([k[1]-1 for k in ev if k[0]=='minus'], default=-1)},"
          f" plus {max([k[1]-1 for k in ev if k[0]=='plus'], default=-1)}")
    print(f"  status counts: " + str({s: sum(1 for x in status.values() if x == s)
                                      for s in ('viol', 'ok', 'unk', 'abort', 'skip')}))
    # independent re-check of each certified violation
    for side, e, v, (x, y, cst, bnd) in found:
        Z = a * 3 ** e - v if side == 'minus' else a * 3 ** e + v
        bound = 3 * e + Ca + (2 if side == 'minus' else 3)
        ex = ub.expr_ub(x) if x > LIM else ub._table_expr(x)
        ey = ub.expr_ub(y) if y > LIM else ub._table_expr(y)
        vx, vy = evaluate(ex), evaluate(ey)
        cond = tf(x) not in (1, a) and (side == 'plus' or tf(y) not in (1, a))
        ok = (x * y == Z and 2 <= x <= y and cond and bound == bnd and vx.value == x and vy.value == y
              and vx.ones + vy.ones == cst and cst < bound)
        print(f"  VIOL {side} W={e - L3(v)} {'c' if side == 'minus' else 'L'}={v} K/beta={e} x={x} "
              f"y_len3={L3(y)} cost={cst} bound={bound} exprlen={len(ex)+len(ey)} recheck={'OK' if ok else 'FAIL'}")
    sys.stdout.flush()

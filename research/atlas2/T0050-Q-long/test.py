"""T0050 pre-registered test (PREREG.md, commit 5425aea).  Do not change the parameters below without a new PREREG.
T1 (exact): all primes 2187 <= a < 6561, minus side 1 <= c <= 26, plus side 1 <= L <= 26 (3 ∤ L), Z <= LIM.
T2 (beyond the table): the 24 primes of [2187, 19683) with the largest delta(a) (ties: smaller a); for K (beta) from the
table edge to min(34, ceil(4 delta(a)) + 12) and c, L in {1, 2}: certified violations via ub.py (explicit expressions,
re-checked with the strict parser).  CPU budget 25 min in total (per-head share); unevaluated points are reported.
Implementation fix after the first run (killed: the UB memo grew to ~13 GB): the memo is cleared above 300 000 entries
and one point is abandoned (counted as skipped) after 200 000 new UB nodes.  Test parameters unchanged.
Predictions: P1 no certified (Q-) violation with W_c > 4 delta + 2; P2 no certified (Q+) violation with W > 4 delta + 8;
P3 no certified (Q+) violation with W >= 2(len3 L + len3 a + 2).
Usage: python3 test.py <cost.bin>
"""
import sys
import os
import math
import time
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
import qlib
from qlib import C, len3, is_prime, divisors, tf
import ub
from algorithms.expression import evaluate

PATH = sys.argv[1]
qlib.load(PATH)
LIM = qlib.LIM
BUDGET = 25 * 60.0


def delta(a):
    return C(a) - 3 * math.log(a, 3)


def check(rec):
    """report flags for one certified violation record"""
    side, a, d, W, extra = rec
    p1 = side == 'minus' and W > 4 * d + 2
    p2 = side == 'plus' and W > 4 * d + 8
    p3 = side == 'plus' and W >= 2 * (len3(extra) + len3(a) + 2)
    return p1, p2, p3


# ---------------- T1 ----------------
t1 = []
for a in range(2187, 6561):
    if a % 3 == 0 or not is_prime(a):
        continue
    Ca, d = C(a), delta(a)
    K = 1
    while a * 3 ** K - 1 <= LIM:
        for c in range(1, 27):
            if c >= 3 ** K:
                break
            Wc = K - len3(c)
            if Wc >= 1 and qlib.minus_violation(a, Ca, K, c)[0] == 'viol':
                t1.append(('minus', a, d, Wc, c))
        K += 1
    b = 1
    while a * 3 ** b + 26 <= LIM:
        for L in range(1, 27):
            if L % 3 == 0:
                continue
            W = b - len3(L)
            if W >= 1 and qlib.plus_violation(a, Ca, b, L)[0] == 'viol':
                t1.append(('plus', a, d, W, L))
        b += 1
n1 = sum(1 for a in range(2187, 6561) if a % 3 and is_prime(a))
print(f"T1: {n1} prime heads in [2187, 6561), {len(t1)} certified violations (exact)")
bad1 = [r for r in t1 if any(check(r))]
print("T1 violations of P1/P2/P3:", len(bad1))
for r in bad1[:20]:
    print("  ", r, check(r))
for side in ('minus', 'plus'):
    m = [r[3] - 4 * r[2] for r in t1 if r[0] == side]
    print(f"T1 {side}: max(W - 4 delta) = {max(m):.2f}" if m else f"T1 {side}: none")


# ---------------- T2 ----------------
def head_t2(a):
    qlib.load(PATH)
    t0 = time.process_time()
    Ca, d = C(a), delta(a)
    khi = min(34, math.ceil(4 * d) + 12)
    found, done, skipped = [], 0, 0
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
    aborted = 0
    for side, e, v in pts:
        if time.process_time() - t0 > BUDGET / 24:
            skipped += 1
            continue
        if len(ub._memo) > 300000:      # memory guard (added after the first run ran out of memory)
            ub._memo.clear()
        ub.NODES, ub.CAP = 0, 200000
        try:
            if side == 'minus':
                st, w = qlib.minus_violation(a, Ca, e, v, ub=ub.UB)
            else:
                st, w = qlib.plus_violation(a, Ca, e, v, ub=ub.UB)
        except ub.UBAbort:
            aborted += 1
            continue
        finally:
            ub.CAP = None
        done += 1
        W = e - len3(v)
        if st == 'viol':
            x, y, cost, bound = w
            # re-check the certificate with the strict parser
            ex = ub.expr_ub(x) if x > LIM else ub._table_expr(x)
            ey = ub.expr_ub(y) if y > LIM else ub._table_expr(y)
            vx, vy = evaluate(ex), evaluate(ey)
            ok = vx.value == x and vy.value == y and vx.ones + vy.ones == cost
            found.append((side, a, d, W, v, e, x, cost, bound, ok))
    return a, d, khi, done, skipped + aborted, found, time.process_time() - t0


cands = sorted((-delta(a), a) for a in range(2187, 19683) if a % 3 and is_prime(a))[:24]
heads = [a for _, a in cands]
with Pool(4) as pool:
    res = pool.map(head_t2, heads)
print(f"\nT2: {len(heads)} heads (largest delta in [2187, 19683)): {heads}")
tot_cpu = sum(r[6] for r in res)
print(f"T2 CPU total {tot_cpu:.0f} s")
bad2 = []
for a, d, khi, done, skipped, found, cpu in res:
    wmax_m = max([f[3] for f in found if f[0] == 'minus'], default=-1)
    wmax_p = max([f[3] for f in found if f[0] == 'plus'], default=-1)
    print(f"a={a} delta={d:.2f} K_hi={khi} evaluated={done} skipped={skipped} cert.viol={len(found)} "
          f"W*_minus>={wmax_m} W*_plus>={wmax_p} cpu={cpu:.0f}s")
    for f in found:
        flags = check(f[:4] + (f[4],))
        if not f[9]:
            print("   CERTIFICATE CHECK FAILED", f)
        if any(flags):
            bad2.append((f, flags))
print("T2 violations of P1/P2/P3:", len(bad2))
for f, flags in bad2[:20]:
    print("  ", f, flags)

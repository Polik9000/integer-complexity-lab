"""T0050 step 1 (exploration on the T0047 red-team data, NOT the pre-registered test).
For the 224 prime block-family heads of T47 / prime_scan.py (same generator), find on each side the longest block on
which (Q) fails, using only exact table values (Z <= LIM, so every factorization is evaluated exactly), with
1 <= c <= 26 (minus side) and 1 <= L <= 26, 3 ∤ L (plus side), as in prime_scan.py.
Per head: delta(a) = C(a) - 3 log3 a, observed delta_st and Delta (upper / lower estimates), W*_minus, W*_plus
(longest violating block; -1 if none), W_edge (longest block tested), and whether the side regime was ever violated.
Usage: python3 train.py <cost.bin>
"""
import sys
import math
from qlib import load, C, len3, is_prime, plus_violation, minus_violation, cstar_obs

LIM = load(sys.argv[1])
heads = set()


def gen(es):
    last = es[-1] if es else None
    l = 4 if last is None else last + 2
    while True:
        h = 3 ** l + 11 + sum(3 ** e for e in es)
        if 9 * h > LIM:
            break
        heads.add(h)
        l += 1
    f = 3 if last is None else last + 2
    while 9 * (3 ** (f + 2) + 11 + sum(3 ** e for e in es) + 3 ** f) <= LIM:
        gen(es + [f])
        f += 1


gen([])
primes = sorted(a for a in heads if is_prime(a))
rows = []
for a in primes:
    Ca = C(a)
    d = Ca - 3 * math.log(a, 3)
    cs, nsh = cstar_obs(a)
    dst = cs - 3 * math.log(a, 3)
    wm, wp, edge_m, edge_p, side = -1, -1, -1, -1, 0
    K = 1
    while a * 3 ** K - 1 <= LIM:
        for c in range(1, 27):
            if c >= 3 ** K:
                break
            Wc = K - len3(c)
            if Wc < 1:
                continue
            edge_m = max(edge_m, Wc)
            st, _ = minus_violation(a, Ca, K, c)
            if st == 'viol':
                wm = max(wm, Wc)
                side += (Wc >= len3(a) + len3(c) + 2)
        K += 1
    beta = 1
    while a * 3 ** beta + 26 <= LIM:
        for L in range(1, 27):
            if L % 3 == 0:
                continue
            W = beta - len3(L)
            if W < 1:
                continue
            edge_p = max(edge_p, W)
            st, _ = plus_violation(a, Ca, beta, L)
            if st == 'viol':
                wp = max(wp, W)
                side += (W >= 2 * (len3(L) + len3(a) + 2))
        beta += 1
    rows.append((a, len3(a), d, dst, Ca - cs, nsh, wm, edge_m, wp, edge_p, side))
print("a len3 delta delta_st_obs Delta_obs shifts Wmax_minus Wedge_minus Wmax_plus Wedge_plus side_regime_viol")
for r in rows:
    print(f"{r[0]} {r[1]} {r[2]:.3f} {r[3]:.3f} {r[4]} {r[5]} {r[6]} {r[7]} {r[8]} {r[9]} {r[10]}")
# summary by delta band: max violating W and how often the violation reaches the table edge (censoring)
print("\nband(delta) heads max_Wmax_minus censored_minus max_Wmax_plus censored_plus")
for lo in range(0, 10):
    sel = [r for r in rows if lo <= r[2] < lo + 1]
    if not sel:
        continue
    mm = max(r[6] for r in sel)
    mp = max(r[8] for r in sel)
    cm = sum(1 for r in sel if r[6] >= 0 and r[6] >= r[7] - 1)
    cp = sum(1 for r in sel if r[8] >= 0 and r[8] >= r[9] - 1)
    print(f"[{lo},{lo+1}) {len(sel)} {mm} {cm} {mp} {cp}")
print("side-regime violations:", sum(r[10] for r in rows))

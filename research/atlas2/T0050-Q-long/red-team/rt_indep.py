"""T0050 red team: independent re-implementation of the (Q) violation test for prime heads (no import of qlib/ub).

Own primality, own factorisation (numpy trial division by all primes <= 63246, enough for n <= 4e9), own 3-free part.
For every point it computes the minimum of C(x)+C(y) over ALL eligible factorisations (exact table values), so it can
report margins, not just violated / not violated.

Parts:
  A  side regime, prime heads 2 <= a < 2187, minus side c <= 26 (and plus side L <= 26): compare with side.txt
  B  plus side regime, prime heads a < 6561: scope of the "0 violations" claim (how many points exist at all)
  C  T1 of test.py re-done independently (2187 <= a < 6561), plus a power analysis of P1/P2/P3 inside T1
  D  numbers quoted from explore_small.txt (bands, uncensored fits) recomputed with exact delta
Usage: python3 rt_indep.py <cost.bin> <dir of T0050 outputs>
"""
import sys
import math
import os
import numpy as np

cost = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
LIM = len(cost) - 1
OUT = sys.argv[2]

# primes up to 63246 (63246^2 > 4e9)
N0 = 63300
sv = np.ones(N0 + 1, dtype=bool)
sv[:2] = False
for i in range(2, int(N0 ** 0.5) + 1):
    if sv[i]:
        sv[i * i::i] = False
P = np.flatnonzero(sv).astype(np.int64)


def isprime(n):
    if n < 2:
        return False
    r = math.isqrt(n)
    k = np.searchsorted(P, r, 'right')
    return not np.any(n % P[:k] == 0) or n in (2, 3)


def factorize(n):
    k = np.searchsorted(P, math.isqrt(n), 'right')
    ps = P[:k][n % P[:k] == 0]
    f = {}
    m = n
    for p in ps.tolist():
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        f[p] = e
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for p, e in factorize(n).items():
        ds = [d * p ** j for d in ds for j in range(e + 1)]
    return ds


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


def Cx(n):
    return int(cost[n])


def min_cost(Z, a, minus):
    """min C(x)+C(y) over eligible factorisations Z = x*y, 2 <= x <= y (exact; Z <= LIM); None if none eligible.
    minus: both 3-free parts not in {1, a};  plus: 3-free part of x not in {1, a}."""
    best, wit = None, None
    for x in divisors(Z):
        if x < 2 or x * x > Z:
            continue
        y = Z // x
        if tf(x) in (1, a):
            continue
        if minus and tf(y) in (1, a):
            continue
        v = Cx(x) + Cx(y)
        if best is None or v < best:
            best, wit = v, (x, y)
    return best, wit


def delta(a):
    return Cx(a) - 3 * math.log(a, 3)


def scan_head(a, plus_all_L=False):
    """all points of explore_small/test.py T1 for head a; returns lists of (W, c, K, mincost, bound, wit)"""
    Ca = Cx(a)
    mi, pl = [], []
    K = 1
    while a * 3 ** K - 1 <= LIM:
        for c in range(1, 27):
            if c >= 3 ** K:
                break
            Wc = K - L3(c)
            if Wc < 1:
                continue
            m, w = min_cost(a * 3 ** K - c, a, True)
            mi.append((Wc, c, K, m, 3 * K + Ca + 2, w))
        K += 1
    b = 1
    while a * 3 ** b + 26 <= LIM:
        for L in range(1, 27):
            if L % 3 == 0 and not plus_all_L:
                continue
            W = b - L3(L)
            if W < 1:
                continue
            m, w = min_cost(a * 3 ** b + L, a, False)
            pl.append((W, L, b, m, 3 * b + Ca + 3, w))
        b += 1
    return mi, pl


def viol(r):
    return r[3] is not None and r[3] < r[4]


# ---------------- A: side regime, a < 2187 ----------------
print("== A: side regime, prime heads 2 <= a < 2187 (minus c <= 26; plus L <= 26) ==")
side_rows = []
heads_A = [a for a in range(2, 2187) if a % 3 and isprime(a)]
plus_side_pts_A = 0
plus_side_pts_A_allL = 0
plus_side_viol_allL = []
for a in heads_A:
    la = L3(a)
    mi, pl = scan_head(a, plus_all_L=True)
    for r in mi:
        if r[0] >= la + L3(r[1]) + 2 and viol(r):
            side_rows.append(('minus', a, r[2], r[1], r[0], r[5], r[3], r[4]))
    for r in pl:
        if r[0] >= 2 * (L3(r[1]) + la + 2):
            plus_side_pts_A_allL += 1
            if r[1] % 3:
                plus_side_pts_A += 1
            if viol(r):
                plus_side_viol_allL.append((a, r))
print("prime heads (a != 3):", len(heads_A))
print("minus side-regime violations:", len(side_rows))
print("  heads:", len({r[1] for r in side_rows}), " smallest:", sorted({r[1] for r in side_rows})[:3])
print("  violations with a = 2 mod 3:", sum(1 for r in side_rows if r[1] % 3 == 2),
      " heads with a = 2 mod 3:", len({r[1] for r in side_rows if r[1] % 3 == 2}))
print("  violations with c divisible by 3:", sum(1 for r in side_rows if r[3] % 3 == 0))
print("  max W_c:", max(r[4] for r in side_rows), " witnesses with x = 2:", sum(1 for r in side_rows if r[5][0] == 2))
# compare point set with side.txt
pts_author = set()
wit_author = {}
for line in open(os.path.join(OUT, 'side.txt')):
    t = line.split()
    if t[0] == 'minus':
        key = (int(t[1]), int(t[4]), int(t[6]))
        pts_author.add(key)
        wit_author[key] = (int(t[10]), int(t[11]), int(t[13]), int(t[15]))
    else:
        print("  author plus line:", line.strip())
pts_mine = {(r[1], r[2], r[3]) for r in side_rows}
print("  point sets identical with side.txt:", pts_mine == pts_author, len(pts_mine), len(pts_author))
# independent check of each author witness: x*y = Z, 3-free parts, exact cost, bound
bad = 0
for (a, K, c), (x, y, cst, bnd) in wit_author.items():
    Z = a * 3 ** K - c
    ok = (x * y == Z and 2 <= x <= y and tf(x) not in (1, a) and tf(y) not in (1, a)
          and Cx(x) + Cx(y) == cst and 3 * K + Cx(a) + 2 == bnd and cst < bnd
          and K - L3(c) >= L3(a) + L3(c) + 2)
    bad += not ok
print("  author witnesses failing my independent check:", bad)
print("plus side regime points (3 ∤ L):", plus_side_pts_A, " (all L):", plus_side_pts_A_allL,
      " violations (all L):", len(plus_side_viol_allL))

# ---------------- B: scope of the plus side regime in the table ----------------
print("\n== B: plus side regime W >= 2(len3 L + len3 a + 2) inside the table, prime heads a < 6561 ==")
by_len = {}
cnt_pts = 0
cnt_v = 0
for a in [a for a in range(2, 6561) if a % 3 and isprime(a)]:
    la = L3(a)
    Ca = Cx(a)
    b = 1
    while a * 3 ** b + 1 <= LIM:
        for L in range(1, 27):
            if a * 3 ** b + L > LIM:
                break
            W = b - L3(L)
            if W >= 2 * (L3(L) + la + 2):
                cnt_pts += 1
                by_len.setdefault(la, set()).add(a)
                m, w = min_cost(a * 3 ** b + L, a, False)
                if m is not None and m < 3 * b + Ca + 3:
                    cnt_v += 1
        b += 1
print("points in plus side regime:", cnt_pts, " violations:", cnt_v)
print("heads having at least one such point, by len3 a:", {k: len(v) for k, v in sorted(by_len.items())},
      " largest such head:", max(max(v) for v in by_len.values()))

# ---------------- C: T1 independently + power analysis ----------------
print("\n== C: T1 (2187 <= a < 6561), independent implementation ==")
heads_T1 = [a for a in range(2187, 6561) if a % 3 and isprime(a)]
nv = 0
mx = {'minus': -99, 'plus': -99}
win = {'P1': [0, 0, set()], 'P2': [0, 0, set()], 'P3': [0, 0, set()]}   # points tested, violations, heads
side_minus_T1 = 0
edge_minus, edge_plus = {}, {}
for a in heads_T1:
    d = delta(a)
    la = L3(a)
    mi, pl = scan_head(a)
    edge_minus[a] = max(r[0] for r in mi)
    edge_plus[a] = max(r[0] for r in pl)
    for r in mi:
        v = viol(r)
        nv += v
        if v:
            mx['minus'] = max(mx['minus'], r[0] - 4 * d)
            side_minus_T1 += r[0] >= la + L3(r[1]) + 2
        if r[0] > 4 * d + 2:
            win['P1'][0] += 1
            win['P1'][1] += v
            win['P1'][2].add(a)
    for r in pl:
        v = viol(r)
        nv += v
        if v:
            mx['plus'] = max(mx['plus'], r[0] - 4 * d)
        if r[0] > 4 * d + 8:
            win['P2'][0] += 1
            win['P2'][1] += v
            win['P2'][2].add(a)
        if r[0] >= 2 * (L3(r[1]) + la + 2):
            win['P3'][0] += 1
            win['P3'][1] += v
            win['P3'][2].add(a)
print(f"T1 heads: {len(heads_T1)}, certified (exact) violations: {nv}")
print(f"max(W - 4 delta): minus {mx['minus']:.2f}, plus {mx['plus']:.2f}")
for k, (npts, nvv, hs) in win.items():
    print(f"window {k}: tested points {npts}, violations {nvv}, heads with non-empty window {len(hs)}")
print("minus side-regime violations inside T1 (not reported in README):", side_minus_T1)
print("T1 delta range: %.2f .. %.2f" % (min(delta(a) for a in heads_T1), max(delta(a) for a in heads_T1)))
print("T1 edges: minus W_c <= %d, plus W <= %d" % (max(edge_minus.values()), max(edge_plus.values())))

# ---------------- D: numbers quoted from explore_small.txt ----------------
print("\n== D: explore_small.txt (a, d, Delta_obs, W*-, edge-, W*+, edge+, side) with exact delta ==")
rows = []
for line in open(os.path.join(OUT, 'explore_small.txt')):
    t = line.split()
    a = int(t[0])
    rows.append((a, delta(a), int(t[2]), int(t[3]), int(t[4]), int(t[5]), int(t[6]), int(t[7])))
print("rows:", len(rows), " includes a = 2:", any(r[0] == 2 for r in rows))
for excl2 in (False, True):
    R = [r for r in rows if not (excl2 and r[0] == 2)]
    print(f"-- {'5 <= a < 2187' if excl2 else '2 <= a < 2187'}: {len(R)} heads")
    for lo in range(0, 8):
        sel = [r for r in R if lo <= r[1] < lo + 1]
        if sel:
            print(f"  delta [{lo},{lo+1}): heads {len(sel)}, max W*- {max(r[3] for r in sel)}, "
                  f"max W*+ {max(r[5] for r in sel)}")
    unc_m = [r for r in R if r[3] <= r[4] - 2]
    unc_p = [r for r in R if r[5] <= r[6] - 2]
    unc_m_v = [r for r in unc_m if r[3] >= 0]
    unc_p_v = [r for r in unc_p if r[5] >= 0]
    print(f"  uncensored minus: {len(unc_m)} (with a violation {len(unc_m_v)}), "
          f"max(W*- - 4 delta) = {max(r[3] - 4 * r[1] for r in unc_m_v):.3f}")
    print(f"  uncensored plus: {len(unc_p)} (with a violation {len(unc_p_v)}), "
          f"max(W*+ - 4 delta) = {max(r[5] - 4 * r[1] for r in unc_p_v):.3f}")
    print(f"  ALL heads (incl. censored): max(W*- - 4 delta) = {max(r[3] - 4 * r[1] for r in R if r[3] >= 0):.3f}, "
          f"max(W*+ - 4 delta) = {max(r[5] - 4 * r[1] for r in R if r[5] >= 0):.3f}")
# train.txt censoring claim (220 of 224)
tr = []
for line in open(os.path.join(OUT, 'train.txt')):
    t = line.split()
    if len(t) == 11 and t[0].isdigit():
        tr.append(tuple(int(x) if i not in (2, 3) else float(x) for i, x in enumerate(t)))
cm = sum(1 for r in tr if r[6] >= 0 and r[6] >= r[7] - 1)
cp = sum(1 for r in tr if r[8] >= 0 and r[8] >= r[9] - 1)
either = sum(1 for r in tr if (r[6] >= 0 and r[6] >= r[7] - 1) or (r[8] >= 0 and r[8] >= r[9] - 1))
print(f"\ntrain.txt: {len(tr)} heads; censored (W* >= edge-1): minus {cm}, plus {cp}, either side {either}")

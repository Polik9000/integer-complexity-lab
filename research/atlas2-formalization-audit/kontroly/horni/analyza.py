#!/usr/bin/env python3
"""Numerical sanity checks for the PR #34 upper bound (audit, agent review-upper).

Usage:
    python3 analyza.py TABLE N [N2] [M]

TABLE  binary exact complexity table (byte n = ||n||) for 0..N, produced by
       algorithms/c/complexity_table.c (see README in this directory).
N2     bound for the replay of the Lean induction `estimate` (default 200000).
M      bound for the 3-free seeds m in the K analysis (default 3^13).

Sections
  A  cross-check of the table against the independent pure-Python
     implementation algorithms.exact_table.complexity_table (n <= 10^5);
  B  exact check that envelope(ceil(D)) <= 4096 (D+2)^2 2^D for real D >= 0
     (reduced to finitely many integer inequalities, see below) and the
     loss factors of the constant;
  C  replay of the Lean induction `estimate` (Packing.lean) for every n <= N2
     with D = Dmin(n), for two choices of the optimal decomposition, checking
     all four fields of `Estimate` exactly and the bounds j <= D+1, t <= 12 D,
     s(n) <= envelope(D), v3(n) <= cap(j, w t) for reduced n != 3;
  D  observed stabilisation data K_obs(m), C*_obs(m) for 3-free m <= M:
     K(m) >= K_obs(m) and delta_st(m) <= delta_obs(m) are rigorous; the
     maximum of K_obs over {delta_obs <= D} is therefore a rigorous lower
     bound for K_max(D) (given the table is exact).  Compared with
     3^(floor(D/3)-1) and 4096 (D+2)^2 2^D.
"""
from __future__ import annotations

import math
import os
import sys
import time
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, REPO)
from algorithms.exact_table import complexity_table  # noqa: E402


def out(*a):
    print(*a, flush=True)


TABLE = sys.argv[1]
N = int(sys.argv[2])
N2 = int(sys.argv[3]) if len(sys.argv) > 3 else 200000
M = int(sys.argv[4]) if len(sys.argv) > 4 else 3**13
c = np.memmap(TABLE, dtype=np.uint8, mode="r")
assert len(c) == N + 1, (len(c), N)
T0 = time.time()

# ---------------------------------------------------------------- helpers
def e3(n: int) -> int:
    """max e with 3^e <= n^3 (exact)."""
    n3 = n**3
    e = max(0, int(3 * math.log(n, 3)) - 2)
    while 3 ** (e + 1) <= n3:
        e += 1
    while 3**e > n3:
        e -= 1
    return e


def ceil_e3(m: int) -> int:
    """least s with 3^s >= m^3 (exact) = ceil(3 log3 m)."""
    m3 = m**3
    s = max(0, int(3 * math.log(m, 3)) - 2)
    while 3**s < m3:
        s += 1
    while s > 0 and 3 ** (s - 1) >= m3:
        s -= 1
    return s


def Dmin(n: int) -> int:
    return max(0, int(c[n]) - e3(n))


def s3(n: int) -> int:
    s = 0
    while n:
        s += n % 3
        n //= 3
    return s


def v3(n: int) -> int:
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def unitWidth(D: int) -> int:
    return 24 * (D + 2)


def cap(j: int, L: int) -> int:
    return 2**j * (2 * L)


def envelope(D: int) -> int:
    return 2 ** (D + 1) * (2 * (unitWidth(D) * (12 * D) + 1))


# ---------------------------------------------------------------- A
out("== A. cross-check of the C table with algorithms.exact_table (n <= 100000)")
t = time.time()
py = complexity_table(100000)
mism = sum(1 for n in range(1, 100001) if py[n] != c[n])
out(f"mismatches: {mism}   (C(1)={c[1]}, C(2)={c[2]}, C(3)={c[3]}, C(4)={c[4]}, C(6)={c[6]})  {time.time()-t:.1f}s")
assert mism == 0

# ---------------------------------------------------------------- B
out("== B. envelope(ceil D) <= 4096 (D+2)^2 2^D for real D >= 0")
# For D in (k-1, k] (k >= 1) the left side is envelope(k) and the right side
# increases with D, so the inequality on (k-1, k] is equivalent to
#   envelope(k) <= 4096 (k+1)^2 2^(k-1)   (the limit D -> (k-1)+),
# and at D = 0 to envelope(0) <= 4096*4.  Checked exactly for k <= 2000.
ok = envelope(0) <= 4096 * 4
worst = Fraction(0)
for k in range(1, 2001):
    lhs = envelope(k)
    rhs = 4096 * (k + 1) ** 2 * 2 ** (k - 1)
    ok = ok and lhs <= rhs
    worst = max(worst, Fraction(lhs, rhs))
out(f"all k <= 2000 ok: {ok};  sup ratio envelope(ceil D)/(4096(D+2)^2 2^D) over D in (0,2000]: {float(worst):.6f}"
    f"  (limit 2304/4096 = {2304/4096:.6f})")
ints = [float(Fraction(envelope(k), 4096 * (k + 2) ** 2 * 2**k)) for k in (0, 1, 2, 5, 10, 20, 100)]
out(f"ratio at integer D = 0,1,2,5,10,20,100: {[round(x, 4) for x in ints]}")
for D in (0, 1, 2, 3, 5, 10, 20):
    out(f"  D={D:3d}: envelope(D)={envelope(D):>16d}  4096(D+2)^2 2^D={4096*(D+2)**2*2**D:>18d}"
        f"  envelope with j<=D: {envelope(D)//2:>16d}")
# T0048 Věta 1 (R-0381), PROVEN relative to LITERATURE, for comparison:
def t0048(D: float) -> float:
    P = (D + 2) ** 2 * (14.5 + 2.53 * math.log2(D + 2))
    return P * (2**D + 10.1 * D) + 15.7 * D
for D in (1, 5, 10, 20, 50):
    out(f"  D={D:3d}: 4096(D+2)^2 2^D / T0048 bound = {4096*(D+2)**2*2**D / t0048(D):.1f}")
out("  4096 <= 14.5 + 2.53 log2(D+2)  <=>  log2(D+2) >= " + f"{(4096-14.5)/2.53:.1f}")

# ---------------------------------------------------------------- C
out(f"== C. replay of `estimate` for n <= {N2} (D = Dmin(n))")
t = time.time()
cc = np.asarray(c[: N2 + 1], dtype=np.int64)
# lim[k] = largest P with P^3 <= 3^k
LIM = []
for k in range(121):
    P = int(round(3 ** (k / 3)))
    while P**3 > 3**k:
        P -= 1
    while (P + 1) ** 3 <= 3**k:
        P += 1
    LIM.append(P)
# completeness of the sum search: an optimal sum needs x (n - x) <= lim[C(n)]
XMAX = 0
for n in range(4, N2 + 1):
    L = LIM[cc[n]]
    # largest x <= n/2 with x (n-x) <= L
    lo, hi = 0, n // 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * (n - mid) <= L:
            lo = mid
        else:
            hi = mid - 1
    XMAX = max(XMAX, lo)
out(f"largest x that can occur in an optimal sum n=x+y<= {N2}: {XMAX}")
sum_small = np.zeros(N2 + 1, dtype=np.int64)  # smallest x of an optimal sum
for x in range(1, XMAX + 1):
    ys = np.arange(x, N2 - x + 1, dtype=np.int64)
    ns = x + ys
    mask = (cc[x] + cc[ys] == cc[ns]) & (sum_small[ns] == 0)
    sum_small[ns[mask]] = x
prod_small = np.zeros(N2 + 1, dtype=np.int64)  # smallest x>1 of an optimal product
for x in range(2, math.isqrt(N2) + 1):
    ys = np.arange(x, N2 // x + 1, dtype=np.int64)
    ns = x * ys
    mask = (cc[x] + cc[ys] == cc[ns]) & (prod_small[ns] == 0)
    prod_small[ns[mask]] = x
noroot = [n for n in range(4, N2 + 1) if sum_small[n] == 0 and prod_small[n] == 0]
out(f"n in [4,{N2}] without an optimal decomposition found: {len(noroot)}   ({time.time()-t:.1f}s)")
assert not noroot


def decomp(n: int, policy: str):
    xs, xp = int(sum_small[n]), int(prod_small[n])
    if policy == "sum-first":
        return ("sum", xs, n - xs) if xs else ("prod", xp, n // xp)
    return ("prod", xp, n // xp) if xp else ("sum", xs, n - xs)


def replay(policy: str):
    memo: dict[tuple[int, int], tuple[int, int, list]] = {}

    def est(n: int, D: int):
        key = (n, D)
        if key in memo:
            return memo[key]
        if n in (1, 2):
            r = (0, 1, [(0, n)])  # Estimate.small
        elif n == 3:
            r = (0, 0, [(1, 1)])  # Estimate.three
        else:
            kind, x, y = decomp(n, policy)
            if kind == "sum":
                if 12 * (D + 2) <= y:
                    j, tt, ly = est(y, D)
                    r = (j + 1, tt + 1, [(0, x)] + ly)  # Estimate.add
                else:
                    r = (0, 1, [(0, n)])  # small sum
            else:
                i, tt, lx = est(x, D)
                j, u, ly = est(y, D)
                r = (i + j, tt + u, [(k1 + k2, a1 * a2) for k1, a1 in lx for k2, a2 in ly])
        memo[key] = r
        return r

    stats: dict[int, dict] = {}
    bad = 0
    for n in range(1, N2 + 1):
        D = Dmin(n)
        est(n, D)
    # check every memo entry (n, D): these are exactly the (n, D) visited, all with DefectLe n D
    for (n, D), (j, tt, leaves) in memo.items():
        Cn = int(c[n])
        d = D + 2
        w = unitWidth(D)
        okDL = 3**Cn <= 3**D * n**3
        ok_depth = 3 ** ((D + 1) * j) * n ** (3 * d) <= 3 ** (Cn * d)
        ok_size = 2**tt * n**18 <= 3 ** (6 * Cn)
        ok_pack = (sum(3**k * a for k, a in leaves) == n and len(leaves) <= 2**j
                   and all(a <= 3 ** (w * tt) for _, a in leaves))
        ok_weight = s3(n) <= 2**j * 2 * (w * tt + 1) and s3(n) <= envelope(D)
        red = (n % 3 != 0) or (int(c[n]) < int(c[n // 3]) + 3)
        ok_val = True
        if n != 3 and red:
            ok_val = v3(n) <= cap(j, w * tt) and v3(n) <= envelope(D)
        ok_jt = j <= D + 1 and tt <= 12 * D
        if not (okDL and ok_depth and ok_size and ok_pack and ok_weight and ok_val and ok_jt):
            bad += 1
            if bad <= 5:
                out("  FAIL", n, D, j, tt, okDL, ok_depth, ok_size, ok_pack, ok_weight, ok_val, ok_jt)
        st = stats.setdefault(D, dict(cnt=0, maxj=0, maxt=0, maxs=0, maxv=0, jgtD=0, maxratio=0.0))
        st["cnt"] += 1
        st["maxj"] = max(st["maxj"], j)
        st["maxt"] = max(st["maxt"], tt)
        st["maxs"] = max(st["maxs"], s3(n))
        if n != 3 and red:
            st["maxv"] = max(st["maxv"], v3(n))
        if j > D:
            st["jgtD"] += 1
        st["maxratio"] = max(st["maxratio"], s3(n) / envelope(D))
    out(f"-- policy {policy}: {len(memo)} pairs (n, D) checked, failures: {bad}")
    out("   D   pairs   max j  max t  12D   max s(n)  max v3(red)  envelope(D)   #(j>D)  max s/envelope")
    for D in sorted(stats):
        st = stats[D]
        out(f"  {D:2d} {st['cnt']:7d}  {st['maxj']:5d} {st['maxt']:6d} {12*D:4d}  {st['maxs']:8d}  {st['maxv']:10d}"
            f"  {envelope(D):12d}  {st['jgtD']:6d}   {st['maxratio']:.2e}")
    return bad


bad1 = replay("sum-first")
bad2 = replay("product-first")
out(f"replay time {time.time()-t:.1f}s")
assert bad1 == 0 and bad2 == 0

# ---------------------------------------------------------------- D
out(f"== D. observed stabilisation for 3-free m <= {M} (table up to N = {N})")
t = time.time()
ms = np.arange(1, M + 1, dtype=np.int64)
ms = ms[ms % 3 != 0]
J = np.floor(np.log(N / ms) / np.log(3)).astype(np.int64)
# make J exact: J(m) = max j with 3^j m <= N (int64 is enough: 3^20 * 2*10^6 < 2^63)
for _ in range(3):
    up = (3 ** (J + 1)) * ms <= N
    J[up] += 1
    down = (3**J) * ms > N
    J[down] -= 1
assert np.all((3**J) * ms <= N) and np.all((3 ** (J + 1)) * ms > N)
best = np.full(len(ms), 10**6, dtype=np.int64)
arg = np.zeros(len(ms), dtype=np.int64)
for j in range(int(J.max()) + 1):
    sel = J >= j
    vals = np.full(len(ms), 10**6, dtype=np.int64)
    vals[sel] = np.asarray(c[(3**j) * ms[sel]], dtype=np.int64) - 3 * j
    better = vals < best
    best[better] = vals[better]
    arg[better] = j
Kobs = arg
star_obs = best
log3m = np.log(ms.astype(np.float64)) / np.log(3.0)
dobs = star_obs - 3 * log3m
plateau = J - Kobs  # number of observed indices after the first minimum
cert = np.array([int(s) == ceil_e3(int(m)) for s, m in zip(star_obs, ms)])
out(f"{len(ms)} seeds, J(m) >= {int(J.min())}, time {time.time()-t:.1f}s")
out(f"K_obs distribution: {dict(zip(*np.unique(Kobs, return_counts=True)))}")
out(f"star certified by the Selfridge floor ceil(3 log3 m): {int(cert.sum())} seeds"
    f" (max K_obs among them: {int(Kobs[cert].max()) if cert.any() else None})")
top = np.argsort(-Kobs, kind="stable")[:12]
out("largest K_obs:   m   K_obs  J(m)  plateau  C*_obs  delta_obs")
for i in top:
    out(f"  {int(ms[i]):9d} {int(Kobs[i]):4d} {int(J[i]):5d} {int(plateau[i]):6d} {int(star_obs[i]):6d}  {dobs[i]:.4f}")
out("D     max K_obs (rigorous lower bound for K_max(D))   witness m  plateau   3^(floor(D/3)-1)   4096(D+2)^2 2^D")
for D in [0, 0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]:
    sel = dobs <= D + 1e-12
    # exact re-check of delta_obs <= D for the selected witness below
    if sel.any():
        i = int(np.argmax(np.where(sel, Kobs, -1)))
        mm, kk = int(ms[i]), int(Kobs[i])
        # exact: delta_obs(m) <= D  <=>  3^(star_obs) <= 3^D m^3 ; check with Fractions for D = p/2
        Dq = Fraction(D).limit_denominator(2)
        lhs = Fraction(3) ** int(star_obs[i])
        # 3^D with D = a/2: compare squares
        okexact = (lhs**Dq.denominator) <= (3**Dq.numerator) * Fraction(mm) ** (3 * Dq.denominator)
        low = 3 ** (math.floor(D / 3) - 1) if D >= 9 else None
        out(f"{D:5.1f}  {kk:5d}  {mm:12d}  {int(plateau[i]):4d}   exact={okexact}   {str(low):>8}  {4096*(D+2)**2*2**D:16.0f}")
out(f"total time {time.time()-T0:.1f}s")

# ---------------------------------------------------------------- E
out("== E. cross-check with Altman, Integers 18 (2018) A45, Thm 9 (as recorded in BIBLIOGRAPHY.md, LITERATURE)")
def obs(m: int):
    j = 0
    while 3 ** (j + 1) * m <= N:
        j += 1
    L = [int(c[3**i * m]) - 3 * i for i in range(j + 1)]
    s = min(L)
    return L.index(s), s, s - 3 * math.log(m, 3), j
first = next(m for m in range(2, 10**5) if obs(m)[0] >= 1)
out(f"smallest m > 1 with K_obs(m) >= 1: {first}  (Thm 9(1): 107)")
out(f"delta(107) = {int(c[107]) - 3*math.log(107, 3):.4f}  (Thm 9(2): 3.2398...)")
for m in (683, 2049):
    k, s, d, j = obs(m)
    out(f"m={m}: K_obs={k}, C*_obs={s}, delta_obs={d:.5f}, J={j}  (Thm 9(3): delta_st(683)=delta(2049)=2.17798...)")
out(f"total time {time.time()-T0:.1f}s")

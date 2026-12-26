"""T0014: finite part of the proof that H-0009 holds for delta_st(a) < 1 + 12 delta(2) - eps_k.

A violation sigma(a,c,k) <= R*(c) forces delta(y) < 12 delta(2) for y = a 3^k - c (see README), hence y is in the
list of Altman-Zelinsky 2012, Theorem 5.1.  Family (7) and a = 1 are excluded by hand (README).  The remaining families
are y = m 3^j with m in the finite set M below.  For a >= 2, 4 <= k, 1 <= c <= 3^{k/2} this forces j <= k/2, k <= 13 and
a <= 2049 (README).  This script lists every such candidate (m, j, k, a, c) and evaluates sigma with the exact table.
Usage: python3 -I azcheck.py cost.bin Rstar.txt
"""
import math, mmap, sys
f = open(sys.argv[1], 'rb'); C = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); N = len(C) - 1
R = {int(a): int(b) for a, b in (l.split() for l in open(sys.argv[2]))}
M = sorted({2**a for a in range(12)} | {5 * 2**a for a in range(7)} | {7 * 2**a for a in range(6)} |
           {19 * 2**a for a in range(4)} | {13 * 2**a for a in range(3)} | {55 * 2**a for a in range(3)} |
           {37 * 2**a for a in range(2)} | {25, 17, 73})
def cstar_upper(x):
    best, p, j = 10**9, 1, 0
    while x * p <= N:
        best = min(best, C[x * p] - 3 * j); p *= 3; j += 1
    return best
cands = []
for m in M:
    for k in range(4, 14):
        for j in range(0, k // 2 + 1):
            y = m * 3**j
            q = math.isqrt(3**k)            # c <= 3^{k/2}  <=>  c^2 <= 3^k
            lo = (y + 1 + 3**k - 1) // 3**k; hi = (y + q) // 3**k
            for a in range(max(lo, 2), hi + 1):
                c = a * 3**k - y
                if 1 <= c and c * c <= 3**k:
                    cs = cstar_upper(a)
                    sigma = C[y] - 3 * k - cs           # lower bound for the true sigma
                    dst = cs - 3 * math.log(a, 3)       # upper bound for the true delta_st(a)
                    cands.append((m, j, k, a, c, sigma, R[c], dst, sigma > R[c]))
print('candidates', len(cands))
for t in cands:
    print('m=%d j=%d k=%d a=%d c=%d sigma>=%d R*=%d dst<=%.3f ok=%s' % t)
print('all satisfy sigma > R*(c):', all(t[-1] for t in cands))

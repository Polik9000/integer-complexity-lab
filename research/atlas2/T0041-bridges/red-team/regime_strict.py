"""Red team V: (RA)/(RP) slacks WITHOUT theta (kappa = 0), in the regime the conditional theorem needs
(RA: W_c = K - len3(c) >= len3(H) + len3(c) + 2;  RP: W = beta - alpha >= alpha + len3(H) + 2, alpha >= 1, 1 <= L < 3^alpha),
for ALL heads H < 3^HL with 3 !| H (dense included), versus sparse heads (digits 1, gaps >= 2) as in t41c.
delta_st replaced by the table upper estimate dst_obs (min over 3^j H <= 4e9), as in T41b/t41c.
Usage: python3 regime.py <cost.bin> HL
"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
HL = int(sys.argv[2]); L3 = math.log(3)
def c(n): return int(C[n])
def dl(n): return c(n) - 3 * math.log(n) / L3
def s3(n):
    t = 0
    while n: t += n % 3; n //= 3
    return t
def len3(n):
    t = 0
    while n: t += 1; n //= 3
    return t
def dst(A):
    best = 99; j = 0
    while 3**j * A <= LIM:
        best = min(best, c(3**j * A) - 3 * j); j += 1
    return best - 3 * math.log(A) / L3, j - 1
P = []; sv = bytearray([1]) * 63300
for i in range(2, 63300):
    if sv[i]:
        P.append(i)
        for j in range(i * i, 63300, i): sv[j] = 0
def divisors(Z):
    fac = {}; m = Z
    for p in P:
        if p * p > m: break
        while m % p == 0: fac[p] = fac.get(p, 0) + 1; m //= p
    if m > 1: fac[m] = fac.get(m, 0) + 1
    ds = [1]
    for p, e in fac.items(): ds = [d * p**k for d in ds for k in range(e + 1)]
    return ds
def sparse(H):
    d = []; m = H
    while m: d.append(m % 3); m //= 3
    if any(x == 2 for x in d) or d[0] != 1: return False
    pos = [i for i, x in enumerate(d) if x]
    return all(b - a >= 2 for a, b in zip(pos, pos[1:]))
BANDS = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 99)]
def band(v): return next(i for i, (lo, hi) in enumerate(BANDS) if lo <= v < hi)
res = {}
for H in range(1, 3**HL):
    if H % 3 == 0: continue
    lh = len3(H); dH, jm = dst(H); b = band(dH); sp = sparse(H)
    # RA
    K = 2
    while H * 3**K - 1 <= LIM:
        for cc in range(1, 31):
            if cc >= 3**K: break
            Wc = K - len3(cc)
            if Wc < 2*(lh + len3(cc) + 2): continue
            v = dl(H * 3**K - cc) - dH - math.log2(Wc)
            key = ('RA', sp, b)
            if key not in res or v < res[key][0]: res[key] = (v, H, K, cc, Wc, round(dH, 3), jm)
            res[('RAn', sp, b)] = res.get(('RAn', sp, b), 0) + 1
        K += 1
    # RP
    for al in (1, 2, 3):
        beta = al + 2*(al + lh + 2)
        while H * 3**beta + 3**al <= LIM:
            W = beta - al
            for L in range(1, 3**al):
                Z = H * 3**beta + L
                for x in divisors(Z):
                    if x < 2 or x * x > Z: continue
                    u = x
                    while u % 3 == 0: u //= 3
                    if H % u == 0: continue
                    v = dl(x) + dl(Z // x) - dH - math.log2(W)
                    key = ('RP', sp, b)
                    if key not in res or v < res[key][0]: res[key] = (v, H, beta, L, al, x, W, round(dH, 3), jm)
                    res[('RPn', sp, b)] = res.get(('RPn', sp, b), 0) + 1
            beta += 1
for kind in ('RA', 'RP'):
    for sp in (True, False):
        for b in range(len(BANDS)):
            if (kind, sp, b) in res:
                print(f"{kind} {'sparse' if sp else 'other '} dst_obs in {BANDS[b]}: n={res[(kind+'n', sp, b)]:6d} min slack = {res[(kind, sp, b)][0]:.4f} at {res[(kind, sp, b)][1:]}")

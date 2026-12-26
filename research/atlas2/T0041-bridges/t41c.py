"""T0041, EXPLORATORY (not pre-registered; written after T41/T41b were run): the T41b statistics restricted to the regime
that the conditional theorem of the README actually needs, W >= len3(H) + alpha + 2 (block longer than head plus tail),
where alpha = ceil(log3(c+1)) for RA and alpha = digits of L for RP. Same heads and estimates as t41b.py.
Usage: python3 t41c.py <cost.bin>
"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
L3 = math.log(3)
def dl(n): return int(C[n]) - 3*math.log(n)/L3
def nd3(n):
    t = 0
    while n: t += 1; n //= 3
    return t
def dst(A):
    best = 99; j = 0
    while 3**j * A <= LIM:
        best = min(best, int(C[3**j * A]) - 3*j); j += 1
    return best - 3*math.log(A)/L3, j - 1
def clog3(x):
    t, p = 0, 1
    while p < x: p *= 3; t += 1
    return t
heads = []
def gen(H, e):
    heads.append(H); f = e + 2
    while H + 3**f <= LIM // 9:
        gen(H + 3**f, f); f += 1
gen(1, 0)
P = []; sv = bytearray([1])*70000
for i in range(2, 70000):
    if sv[i]:
        P.append(i)
        for j in range(i*i, 70000, i): sv[j] = 0
def divisors(Z):
    fac = {}; m = Z
    for p in P:
        if p*p > m: break
        while m % p == 0: fac[p] = fac.get(p, 0) + 1; m //= p
    if m > 1: fac[m] = fac.get(m, 0) + 1
    ds = [1]
    for p, e in fac.items(): ds = [d * p**k for d in ds for k in range(e + 1)]
    return ds
BANDS = [(0, 1), (1, 2), (2, 3), (3, 99)]
def band(d): return next(i for i, (lo, hi) in enumerate(BANDS) if lo <= d < hi)
ra = [None]*4; rac = [0]*4; rp = [None]*4; rpc = [0]*4; jmin = 99
for H in heads:
    lh = nd3(H); dH, jm = dst(H); b = band(dH); K = 2
    while H * 3**K - 1 <= LIM:
        for c in range(1, 31):
            if c >= 3**(K - 1): break
            al = clog3(c + 1); W = K - al
            if W < lh + al + 2: continue
            jmin = min(jmin, jm)
            D = dl(H * 3**K - c) - dH - math.log2(W); rac[b] += 1
            if ra[b] is None or D < ra[b][0]: ra[b] = (D, H, K, c, W)
        K += 1
    for al in (1, 2, 3):
        beta = al + lh + 2 + al
        while H * 3**beta + 3**al <= LIM:
            W = beta - al
            for L in range(1, 3**al):
                if L % 3 == 0: continue
                Z = H * 3**beta + L
                for u in divisors(Z):
                    if u < 2 or u*u > Z or u > 3**W or H % u == 0: continue
                    E = dl(u) + dl(Z // u) - dH - math.log2(W); rpc[b] += 1
                    if rp[b] is None or E < rp[b][0]: rp[b] = (E, H, beta, L, u, W)
            beta += 1
print(f"(dst_obs uses j up to >= {jmin} in the RA set)")
for i, bd in enumerate(BANDS):
    print(f"dst in {bd}: RA n={rac[i]:6d} min D = " + (f"{ra[i][0]:.4f} (H={ra[i][1]},K={ra[i][2]},c={ra[i][3]},W={ra[i][4]})" if ra[i] else "-")
          + f" | RP n={rpc[i]:6d} min E = " + (f"{rp[i][0]:.4f} (H={rp[i][1]},beta={rp[i][2]},L={rp[i][3]},u={rp[i][4]},W={rp[i][5]})" if rp[i] else "-"))

"""T0041, EXPLORATORY (not pre-registered): walk the main path of an optimal expression for N = H*3^beta + L.
At each node Z = H*3^beta + L (L < 3^alpha, block length W = beta_N - alpha_N kept fixed) prefer a tight decomposition that
inherits the zero block (sum with x <= L, or product with x = 3^r*u, u | H, 3^r*u | L), as in the path theorem of README.
Stops at L = 0 (full inheritance; then C(N) >= 3*beta + F(H,L) by the path theorem) or at a node with no inheriting tight
decomposition (conversion): there the slacks of the hypotheses (RA)/(RP) are measured over all tight decompositions.
Heads: digits 1, gaps >= 2, len3(H) <= HMAX (argument, default 8); alpha in {1,2,3,4}; beta >= alpha + len3(H) + 3; N <= 4e9.
Usage: python3 paths.py <cost.bin> [HMAX]
"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
L3 = math.log(3)
HMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
convlist = []
def c(n): return int(C[n])
def dl(n): return c(n) - 3*math.log(n)/L3
def nd3(n):
    t = 0
    while n: t += 1; n //= 3
    return t
_dst = {}
def dst(A):
    if A not in _dst:
        best = 99; j = 0
        while 3**j * A <= LIM:
            best = min(best, c(3**j * A) - 3*j); j += 1
        _dst[A] = best - 3*math.log(A)/L3
    return _dst[A]
def clog3(x):
    t, p = 0, 1
    while p < x: p *= 3; t += 1
    return t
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
    return sorted(ds)
heads = []
def gen(H, e):
    heads.append(H); f = e + 2
    while H + 3**f < 3**HMAX:
        gen(H + 3**f, f); f += 1
gen(1, 0)
full = conv = 0; convS = convP = 0; worstS = worstP = None; steps_hist = {}
for H0 in heads:
    lam = nd3(H0)
    for al in (1, 2, 3, 4):
        beta0 = 2*al + lam + 3
        while H0 * 3**beta0 + 3**al <= LIM:
            W = beta0 - al
            for L0 in range(1, 3**al):
                if L0 % 3 == 0: continue
                H, beta, L = H0, beta0, L0; side = 0.0; nsteps = 0
                while True:
                    Z = H * 3**beta + L; cz = c(Z)
                    if L == 0: full += 1; break
                    moved = False
                    for x in range(1, L + 1):            # inheriting sums
                        if c(x) + c(Z - x) == cz:
                            side += dl(Z) - dl(Z - x); L -= x; moved = True; break
                    if not moved:                        # inheriting products
                        for u in divisors(H):
                            r = 0
                            while (3**r * u) <= L and L % (3**r * u) == 0:
                                x = 3**r * u
                                if x >= 2 and c(x) + c(Z // x) == cz:
                                    side += dl(x); H //= u; beta -= r; L //= x; moved = True; break
                                r += 1
                            if moved: break
                    if moved: nsteps += 1; continue
                    conv += 1
                    dH = dst(H); mS = mP = None
                    for x in range(L + 1, int(2 * 3**(dl(Z) / 3)) + 2):
                        if x < Z and c(x) + c(Z - x) == cz:
                            sS = dl(Z - x) - dH - math.log2(beta - clog3(x - L + 1)); convS += 1
                            if worstS is None or sS < worstS[0]: worstS = (sS, H0, beta0, L0, H, beta, L, x, side)
                            if mS is None or sS < mS[0]: mS = (sS, x)
                    for x in divisors(Z):
                        if 2 <= x and x * x <= Z and c(x) + c(Z // x) == cz:
                            sP = dl(x) + dl(Z // x) - dH - math.log2(W); convP += 1
                            if worstP is None or sP < worstP[0]: worstP = (sP, H0, beta0, L0, H, beta, L, x, side)
                            if mP is None or sP < mP[0]: mP = (sP, x)
                    convlist.append((H0, beta0, L0, nsteps, H, beta, L, mS, mP))
                    break
                steps_hist[nsteps] = steps_hist.get(nsteps, 0) + 1
            beta0 += 1
print(f"N tested: {full + conv}; full inheritance (C(N) >= 3beta + F(H,L) certified by the path): {full}; conversion: {conv}")
for t in convlist: print("  conversion: N = %d*3^%d + %d, after %d steps node H=%d beta=%d L=%d; best sum (slack,x)=%s, best product (slack,x)=%s" % (t[0], t[1], t[2], t[3], t[4], t[5], t[6], ("%.3f,%d" % t[7]) if t[7] else "-", ("%.3f,%d" % t[8]) if t[8] else "-"))
print(f"tight decompositions at conversion nodes: sums {convS}, products {convP}")
if worstS: print("min RA slack (sum conversion) = %.4f at H0=%d beta0=%d L0=%d node (H=%d beta=%d L=%d) x=%d side=%.3f" % worstS)
if worstP: print("min RP slack (product conversion) = %.4f at H0=%d beta0=%d L0=%d node (H=%d beta=%d L=%d) x=%d side=%.3f" % worstP)

"""T0041 test T41b (pre-registered in PREREG.md, section T41b, before this script was run).
Heads H = sum of 3^e_i with digits 1, e_1 = 0, gaps >= 2. dst_obs(H) = min_j C(3^j H) - 3j - 3 log3 H over 3^j H <= limit.
RA: D = delta(H 3^K - c) - dst_obs(H) - log2(W), W = K - ceil(log3(c+1)), 1 <= c <= 30, c < 3^(K-1), K >= 2.
RP: E = delta(u) + delta(Z/u) - dst_obs(H) - log2(W) for Z = H 3^beta + L, u | Z, 2 <= u <= min(sqrt Z, 3^W), H mod u != 0.
Usage: python3 t41b.py <cost.bin>
"""
import sys, math, random
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
L3 = math.log(3)
def dl(n): return int(C[n]) - 3*math.log(n)/L3
def dst(A):
    best = 99; j = 0
    while 3**j * A <= LIM:
        best = min(best, int(C[3**j * A]) - 3*j); j += 1
    return best - 3*math.log(A)/L3
def clog3(x):
    t, p = 0, 1
    while p < x: p *= 3; t += 1
    return t
heads = []
def gen(H, e):          # last exponent e; next exponent >= e + 2
    heads.append(H)
    f = e + 2
    while H + 3**f <= LIM // 9:
        gen(H + 3**f, f); f += 1
gen(1, 0)
heads.sort()
dsth = {H: dst(H) for H in heads}
print(f"heads: {len(heads)}, max dst_obs = {max(dsth.values()):.3f}")
BANDS = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 99)]
def band(d): return next(i for i, (lo, hi) in enumerate(BANDS) if lo <= d < hi)
# ---- RA
mins = [None]*5; mins2 = [None]*5; cnt = [0]*5; cnt2 = [0]*5; worst = None; n = 0
for H in heads:
    dH = dsth[H]; b = band(dH); K = 2
    while H * 3**K - 1 <= LIM:
        for c in range(1, 31):
            if c >= 3**(K - 1): break
            Y = H * 3**K - c; W = K - clog3(c + 1)
            D = dl(Y) - dH - math.log2(W); n += 1; cnt[b] += 1
            if mins[b] is None or D < mins[b][0]: mins[b] = (D, H, K, c, W)
            if 3 <= W <= 8:
                cnt2[b] += 1
                if mins2[b] is None or D < mins2[b][0]: mins2[b] = (D, H, K, c, W)
            if worst is None or D < worst[0]: worst = (D, H, K, c, W, int(C[Y]), dH)
        K += 1
print(f"== RA: {n} triples; min D = {worst[0]:.4f} at H={worst[1]} K={worst[2]} c={worst[3]} W={worst[4]} C(Y)={worst[5]} dst_obs(H)={worst[6]:.4f}")
for i, bd in enumerate(BANDS):
    m = mins[i]; m2 = mins2[i]
    print(f"  dst in {bd}: n={cnt[i]:6d} min D = " + (f"{m[0]:.4f} (H={m[1]},K={m[2]},c={m[3]},W={m[4]})" if m else "-")
          + f" | 3<=W<=8: n={cnt2[i]:6d} min D = " + (f"{m2[0]:.4f} (H={m2[1]},K={m2[2]},c={m2[3]},W={m2[4]})" if m2 else "-"))
# ---- RP
random.seed(4141)
P = []; sieve = bytearray([1])*70000; sieve[0] = sieve[1] = 0
for i in range(2, 70000):
    if sieve[i]:
        P.append(i)
        for j in range(i*i, 70000, i): sieve[j] = 0
def divisors(Z):
    fac = {}; m = Z
    for p in P:
        if p*p > m: break
        while m % p == 0: fac[p] = fac.get(p, 0) + 1; m //= p
    if m > 1: fac[m] = fac.get(m, 0) + 1
    ds = [1]
    for p, e in fac.items(): ds = [d * p**k for d in ds for k in range(e + 1)]
    return ds
samples = 0; worstE = None; nE = 0; bandE = [None]*5; cntE = [0]*5
while samples < 20000:
    H = random.choice(heads); alpha = random.randint(1, 3)
    bmax = int(math.log(LIM / H) / L3)
    if bmax < alpha + 3: continue
    beta = random.randint(alpha + 3, bmax); L = random.randint(1, 3**alpha - 1)
    if L % 3 == 0: continue
    Z = H * 3**beta + L
    if Z > LIM: continue
    samples += 1; W = beta - alpha; dH = dsth[H]; b = band(dH)
    for u in divisors(Z):
        if u < 2 or u * u > Z or u > 3**W or H % u == 0: continue
        E = dl(u) + dl(Z // u) - dH - math.log2(W); nE += 1; cntE[b] += 1
        if worstE is None or E < worstE[0]: worstE = (E, H, beta, L, alpha, u, W, dH)
        if bandE[b] is None or E < bandE[b][0]: bandE[b] = (E, H, beta, L, u)
print(f"== RP: {samples} samples, {nE} non-inheriting factorizations; min E = {worstE[0]:.4f} at H={worstE[1]} beta={worstE[2]} L={worstE[3]} alpha={worstE[4]} u={worstE[5]} W={worstE[6]} dst_obs(H)={worstE[7]:.4f}")
for i, bd in enumerate(BANDS):
    m = bandE[i]
    print(f"  dst in {bd}: n={cntE[i]:6d} min E = " + (f"{m[0]:.4f} (H={m[1]},beta={m[2]},L={m[3]},u={m[4]})" if m else "-"))

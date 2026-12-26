"""T0047 test T47 (pre-registered in PREREG.md, commit 0375fc8, before this script was written).
Heads H = 3^l + 11 + sum_{e in es} 3^e (block family fama es l): es ascending, e >= 3, gaps >= 2 in es ++ [l], l >= 4,
9H <= limit. dst_obs(H) = min_j C(3^j H) - 3j - 3 log3 H over 3^j H <= limit.
RA: D = delta(H 3^K - c) - dst_obs(H) - log2(W), W = K - ceil(log3(c+1)), 1 <= c <= 30, c < 3^(K-1), K >= 2.
RP: E = delta(u) + delta(Z/u) - dst_obs(H) - log2(W), Z = H 3^beta + L, u | Z, 2 <= u <= min(sqrt Z, 3^W), H mod u != 0.
Usage: python3 t47.py <cost.bin>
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
def len3(n):
    t = 0
    while n: n //= 3; t += 1
    return t
heads = set()
def gen(es):                      # es ascending; extend, and close with every admissible l
    last = es[-1] if es else None
    lo = 4 if last is None else last + 2
    l = lo
    while True:
        H = 3**l + 11 + sum(3**e for e in es)
        if 9 * H > LIM: break
        heads.add(H); l += 1
    f = 3 if last is None else last + 2
    while 9 * (3**(f + 2) + 11 + sum(3**e for e in es) + 3**f) <= LIM:
        gen(es + [f]); f += 1
gen([])
heads = sorted(heads)
dsth = {H: dst(H) for H in heads}
print(f"heads: {len(heads)}, max dst_obs = {max(dsth.values()):.3f}, primes: "
      f"{sum(1 for H in heads if all(H % p for p in range(2, int(H**0.5) + 1)))}")
BANDS = [(-99, 1), (1, 2), (2, 3), (3, 4), (4, 99)]
def band(d): return next(i for i, (lo, hi) in enumerate(BANDS) if lo <= d < hi)
mins = [None]*5; minsR = [None]*5; cnt = [0]*5; cntR = [0]*5; worst = None; n = 0
for H in heads:
    dH = dsth[H]; b = band(dH); K = 2; lH = len3(H)
    while H * 3**K - 1 <= LIM:
        for c in range(1, 31):
            if c >= 3**(K - 1): break
            Y = H * 3**K - c; W = K - clog3(c + 1)
            D = dl(Y) - dH - math.log2(W); n += 1; cnt[b] += 1
            if mins[b] is None or D < mins[b][0]: mins[b] = (D, H, K, c, W)
            if W >= lH + len3(c) + 2:
                cntR[b] += 1
                if minsR[b] is None or D < minsR[b][0]: minsR[b] = (D, H, K, c, W)
            if worst is None or D < worst[0]: worst = (D, H, K, c, W, int(C[Y]), dH)
        K += 1
print(f"== RA: {n} triples; min D = {worst[0]:.4f} at H={worst[1]} K={worst[2]} c={worst[3]} W={worst[4]} "
      f"C(Y)={worst[5]} dst_obs(H)={worst[6]:.4f}")
for i, bd in enumerate(BANDS):
    m = mins[i]; m2 = minsR[i]
    print(f"  dst in {bd}: n={cnt[i]:6d} min D = " + (f"{m[0]:.4f} (H={m[1]},K={m[2]},c={m[3]},W={m[4]})" if m else "-")
          + f" | regime W>=len3H+len3c+2: n={cntR[i]:6d} min D = "
          + (f"{m2[0]:.4f} (H={m2[1]},K={m2[2]},c={m2[3]},W={m2[4]})" if m2 else "-"))
def verdict_band(ms, cs):
    occ = [(i, ms[i][0]) for i in range(5) if ms[i] is not None and cs[i] >= 50]
    if not occ: return "not evaluated (no band with >= 50 triples)"
    m0 = occ[0][1]
    bad = [(BANDS[i], round(m, 4)) for i, m in occ if m < m0 - 1]
    return ("holds" if not bad else f"fails: {bad}") + f" (m0 = {m0:.4f}, bands {[BANDS[i] for i, _ in occ]})"
print(f"(F1) min D >= -3: {'holds' if worst[0] >= -3 else 'fails'}")
print(f"(F2) {verdict_band(mins, cnt)}")
print(f"(F2') {verdict_band(minsR, cntR)}")
# ---- RP
random.seed(4747)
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
samples = 0; worstE = None; nE = 0; bandE = [None]*5; cntE = [0]*5; tries = 0
while samples < 20000 and tries < 10**6:
    tries += 1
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
        if bandE[b] is None or E < bandE[b][0]: bandE[b] = (E, H, beta, L, u, W)
        if worstE is None or E < worstE[0]: worstE = (E, H, beta, L, u, W)
print(f"== RP: {samples} samples, {nE} non-inheriting factorizations; min E = "
      + (f"{worstE[0]:.4f} at H={worstE[1]} beta={worstE[2]} L={worstE[3]} u={worstE[4]} W={worstE[5]}" if worstE else "-"))
for i, bd in enumerate(BANDS):
    m = bandE[i]
    print(f"  dst in {bd}: n={cntE[i]:6d} min E = " + (f"{m[0]:.4f} (H={m[1]},beta={m[2]},L={m[3]},u={m[4]},W={m[5]})" if m else "-"))
print(f"(F3) min E >= -3: {'holds' if worstE is None or worstE[0] >= -3 else 'fails'}")

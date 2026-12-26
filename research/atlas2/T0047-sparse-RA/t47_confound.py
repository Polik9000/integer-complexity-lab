"""T0047 exploratory follow-up to T47 (NOT pre-registered; written after t47.txt was seen).
Question: is the (F2) drop of band minima explained by dst_obs being a crude upper estimate for large heads
(few admissible shifts j with 3^j H <= limit)? Recompute the RA band minima for heads with at least J admissible shifts.
Usage: python3 t47_confound.py <cost.bin>
"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
L3 = math.log(3)
def dl(n): return int(C[n]) - 3*math.log(n)/L3
def nshift(A):
    j = 0
    while 3**j * A <= LIM: j += 1
    return j
def dst(A, jmax=99):
    best = 99; j = 0
    while 3**j * A <= LIM and j <= jmax:
        best = min(best, int(C[3**j * A]) - 3*j); j += 1
    return best - 3*math.log(A)/L3
def clog3(x):
    t, p = 0, 1
    while p < x: p *= 3; t += 1
    return t
heads = set()
def gen(es):
    last = es[-1] if es else None
    l = 4 if last is None else last + 2
    while True:
        H = 3**l + 11 + sum(3**e for e in es)
        if 9 * H > LIM: break
        heads.add(H); l += 1
    f = 3 if last is None else last + 2
    while 9 * (3**(f + 2) + 11 + sum(3**e for e in es) + 3**f) <= LIM:
        gen(es + [f]); f += 1
gen([])
heads = sorted(heads)
BANDS = [(-99, 1), (1, 2), (2, 3), (3, 4), (4, 99)]
def band(d): return next(i for i, (lo, hi) in enumerate(BANDS) if lo <= d < hi)
# stability of dst_obs: how much does it move between using shifts j<=J-3 and all shifts?
for J in (3, 6, 9, 12):
    sel = [H for H in heads if nshift(H) >= J]
    mins = [None]*5; cnt = [0]*5; drift = 0.0
    for H in sel:
        dH = dst(H); drift = max(drift, dst(H, nshift(H) - 4) - dH) if nshift(H) >= 5 else drift
        b = band(dH); K = 2
        while H * 3**K - 1 <= LIM:
            for c in range(1, 31):
                if c >= 3**(K - 1): break
                Y = H * 3**K - c; W = K - clog3(c + 1)
                D = dl(Y) - dH - math.log2(W); cnt[b] += 1
                if mins[b] is None or D < mins[b]: mins[b] = D
            K += 1
    print(f"heads with >= {J} shifts: {len(sel):5d}; max drop of dst_obs over the last 3 shifts = {drift:.3f}")
    print("   band minima of D: " + ", ".join(f"{BANDS[i]}: " + (f"{mins[i]:.3f} (n={cnt[i]})" if mins[i] is not None else "-")
                                       for i in range(5)))

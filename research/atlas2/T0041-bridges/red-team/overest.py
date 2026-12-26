"""Red team V: how much does dst_obs (min over 3^j H <= 4e9) overestimate when only j <= J is available?
For sparse T41b-type heads with a long j-range, compare min_{j<=J} L_j(H) with min over the full range."""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
def c(n): return int(C[n])
heads = []
def gen(H, e):
    heads.append(H); f = e + 2
    while H + 3**f <= LIM // 9:
        gen(H + 3**f, f); f += 1
gen(1, 0)
def Ls(H):
    out = []; j = 0
    while 3**j * H <= LIM: out.append(c(3**j * H) - 3*j); j += 1
    return out
for H in (16122655, 145142713, 4981996):
    l = Ls(H); print("violator H", H, "j-range 0..", len(l)-1, "L_j:", l)
MINR = int(sys.argv[2]) if len(sys.argv) > 2 else 12
for J in (1, 2, 3, 5):
    tot = over = 0; diffs = {}
    for H in heads:
        l = Ls(H)
        if len(l) - 1 < MINR: continue
        tot += 1; d = min(l[:J+1]) - min(l)
        diffs[d] = diffs.get(d, 0) + 1
    print(f"J={J}: heads with j-range >= MINR: {tot}; distribution of min_(j<=J) L_j - min_all L_j: {sorted(diffs.items())}")

"""T0039 data: all members a = 3^l + sum_{i<r} 3^{l_i} + 11 (3 <= l_1 < ... < l) with given l, from the exact table (R-0303):
certified unstable (min_j L_j(a) < C(a) over 3^j a <= table end), split by mu(a) >= 2 (gcd with prod_{m<=l}(3^m-1) == 1).
Only a lower bound for the unstable share: stability is not certified by the table.
Usage: python3 stab_data.py <cost.bin> l"""
import sys, math, itertools, numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); NT = len(C)-1; l = int(sys.argv[2])
PI = 1
for m in range(1, l+1): PI *= 3**m - 1
tot = [0, 0]; uns = [0, 0]; drop = {}
for k in range(0, l-2):
    for low in itertools.combinations(range(3, l), k):
        a = 3**l + sum(3**e for e in low) + 11
        cop = int(math.gcd(a, PI) == 1)
        best = int(C[a]); m = a; j = 0
        while 3*m <= NT:
            m *= 3; j += 1; best = min(best, int(C[m]) - 3*j)
        tot[cop] += 1; u = best < int(C[a]); uns[cop] += u
        if u: drop[int(C[a]) - best] = drop.get(int(C[a]) - best, 0) + 1
print(f"l={l}: mu<2: {uns[0]}/{tot[0]} certified unstable; mu>=2: {uns[1]}/{tot[1]} certified unstable; drops {sorted(drop.items())}")

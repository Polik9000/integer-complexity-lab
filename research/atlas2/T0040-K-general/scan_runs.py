"""T0040 scan. For a = 3^h*A - 1 <= 4e9 (a = -1 mod 3^h, A = (a+1)/3^h, 3 not | A) report delta(a) from the exact table and
whether h >= 2*delta(a) + 2 (the H-0008 prediction for the shifted family N = a*3^k + A would then fail, if the side
conditions of Lemma 2 hold: Delta(a) + 2 < min(s(A), gamma(a))). Side conditions are only probed with the table:
observed stability up to 3^j a <= 4e9 and gammaC(a) = min_d C(d) + C(a/d) - C(a) (an upper bound for gamma when a is stable).
Usage: python3 scan_runs.py <cost.bin> [hmin=8]
"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
def s3(n):
    t = 0
    while n: t += n % 3; n //= 3
    return t
def gammaC(a):
    g = 10**9; ca = int(C[a])
    for d in range(2, math.isqrt(a) + 1):
        if a % d == 0: g = min(g, int(C[d]) + int(C[a // d]) - ca)
    return g
def drop(a):
    best = int(C[a]); j = 1
    while 3**j * a <= LIM:
        best = min(best, int(C[3**j * a]) - 3*j); j += 1
    return int(C[a]) - best, j - 1
best = {}
for h in range(int(sys.argv[2]) if len(sys.argv) > 2 else 8, 21):
    A = 1
    while 3**h * A - 1 <= LIM:
        if A % 3:
            a = 3**h * A - 1; d = int(C[a]) - 3*math.log(a, 3)
            if s3(A) >= 3 and (h not in best or d < best[h][0]): best[h] = (d, A, a)
        A += 1
for h in sorted(best):
    d, A, a = best[h]; D, J = drop(a)
    print(f"h={h:2d} min delta(a)={d:.3f} at A={A} (s(A)={s3(A)}), a={a}; 2*delta+2={2*d+2:.2f}; observed drop {D} (j<={J}); gammaC={gammaC(a) if a < 2*10**8 else 'skip'}")

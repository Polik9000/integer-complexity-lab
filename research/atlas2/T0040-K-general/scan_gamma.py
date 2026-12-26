"""T0040 scan 2. For a = 3^h*A - 1 <= 4e9 with 3 not | A, s(A) >= 3 and h >= 2*delta(a) + 2 - slack (potential violators of
H-0008 through Lemma 2), print delta(a), s(A), the table proxy gammaC(a) = min_d C(d)+C(a/d)-C(a) (upper bound for gamma(a)
when a is stable, since C_* <= C) and the observed drop of a (lower bound for Delta(a)).
Usage: python3 scan_gamma.py <cost.bin> hmin slack
"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
hmin, slack = int(sys.argv[2]), float(sys.argv[3])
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
for h in range(hmin, 21):
    A = 1; rows = []
    while 3**h * A - 1 <= LIM:
        if A % 3 and s3(A) >= 3:
            a = 3**h * A - 1; d = int(C[a]) - 3*math.log(a, 3)
            if h >= 2*d + 2 - slack: rows.append((d, A, a))
        A += 1
    rows.sort()
    for d, A, a in rows[:400]:
        g = gammaC(a); D, J = drop(a)
        if g >= 3 or g >= 2 + D + 1:
            print(f"h={h} a={a} A={A} s(A)={s3(A)} delta={d:.3f} 2delta+2={2*d+2:.2f} gammaC={g} drop>={D} (j<={J})")
    print(f"h={h}: {len(rows)} potential rows (slack {slack})", flush=True)

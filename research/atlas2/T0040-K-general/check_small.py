"""T0040 sanity check of Věta 1 at small sizes (k below the proven threshold, so failures are possible and informative).
For h = 2..5 and prime a < 1e7, = 3^h*A - 1 with 3 not | A and s(A) >= floor(delta(a)) + 3, and every k >= 1 with 3^h*N <= 4e9,
N = a*3^k + A: compare L_j(N) = C(3^j N) - 3j (exact table) for j <= h.
Reports how often (i) L_h(N) <= C(a) + 3k + 2 and (ii) min_{j<h} L_j(N) > L_h(N) (so K(N) >= h), and the first failures.
Usage: python3 check_small.py <cost.bin>
"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
def s3(n):
    t = 0
    while n: t += n % 3; n //= 3
    return t
def is_prime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13): 
        if n % p == 0: return n == p
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for b in (2, 3, 5, 7, 11, 13):          # deterministic below 3.4e12 (here a < 1e7)
        x = pow(b, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
AMAX = 10**7
for h in range(2, 6):
    tot = ok_i = ok_ii = 0; fails = []
    A = 1
    while 3**h * (3**h * A - 1) * 3 <= LIM and 3**h * A - 1 <= AMAX:
        if A % 3:
            a = 3**h * A - 1; d = int(C[a]) - 3*math.log(a, 3)
            if s3(A) >= math.floor(d) + 3 and is_prime(a):
                k = 1
                while 3**h * (a * 3**k + A) <= LIM:
                    N = a * 3**k + A; L = [int(C[3**j * N]) - 3*j for j in range(h + 1)]
                    tot += 1; ok_i += L[h] <= int(C[a]) + 3*k + 2
                    good = min(L[:h]) > L[h]; ok_ii += good
                    if not good and len(fails) < 5: fails.append((a, A, k, L))
                    k += 1
        A += 1
    print(f"h={h}: {tot} pairs (a,k); L_h <= C(a)+3k+2 in {ok_i}; K>=h (min_(j<h) L_j > L_h) in {ok_ii}; first failures {fails}", flush=True)

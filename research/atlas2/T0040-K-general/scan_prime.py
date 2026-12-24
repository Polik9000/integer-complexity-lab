"""T0040: certified instances of the shift construction (Věta 1 of README).
For a = 3^h*A - 1 <= 4e9 with 3 not | A, a prime, and s(A) >= floor(delta(a)) + 3 (so Delta(a) + 2 <= floor(delta(a)) + 2
< min(s(A), gamma(a)) = s(A)), Věta 1 gives K(N) >= h and delta_st(N) < delta(a) + 2 for N = a*3^k + A, k large.
H-0008 (K <= 2 delta_st - 2) fails for N whenever h >= 2*delta(a) + 2.
Prints, per h, the instance with the least delta(a), and all H-0008 violations.
Usage: python3 scan_prime.py <cost.bin> hmin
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
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for b in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):   # n <= 4e9 here; the 12 bases are deterministic far beyond (bound recalled, UNVERIFIED); the one H-0008 violation is also proved prime by trial division and lucas_prove.py
        x = pow(b, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
viol = []
for h in range(int(sys.argv[2]), 21):
    A = 1; best = None; cnt = 0
    while 3**h * A - 1 <= LIM:
        if A % 3:
            a = 3**h * A - 1; d = int(C[a]) - 3*math.log(a, 3)
            if s3(A) >= math.floor(d) + 3 and is_prime(a):
                cnt += 1
                if best is None or d < best[0]: best = (d, A, a)
                if h >= 2*d + 2: viol.append((h - 2*d - 2, h, A, a, d, int(C[a])))
        A += 1
    if best:
        d, A, a = best
        print(f"h={h:2d}: {cnt} instances; least delta(a)={d:.3f} at A={A} (s(A)={s3(A)}), a={a}; K>={h}, delta_st<{d+2:.3f}, ratio K/delta_st>{h/(d+2):.3f}", flush=True)
print("H-0008 violations (margin h-2delta-2, h, A, a, delta(a), C(a)):")
for v in sorted(viol, reverse=True): print("  %.3f %d %d %d %.3f %d" % v)

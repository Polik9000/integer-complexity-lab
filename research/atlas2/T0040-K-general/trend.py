"""T0040: trend in k of L_j(N_k) - 3k, N_k = a*3^k + A, for a few small instances (exact table).
Věta 1 predicts, for k beyond the threshold of Theorem A: L_j - 3k >= C_*(a) + min(s(A), gamma(a)) for j < h and
L_h - 3k <= C(a) + 2.  Usage: python3 trend.py <cost.bin> a h"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
a, h = int(sys.argv[2]), int(sys.argv[3]); A = (a + 1) // 3**h; assert (a + 1) % 3**h == 0
def s3(n):
    t = 0
    while n: t += n % 3; n //= 3
    return t
print(f"a={a} C(a)={int(C[a])} h={h} A={A} s(A)={s3(A)}; predicted: L_j-3k >= C_*(a)+{s3(A)} (j<h), L_h-3k <= {int(C[a])+2}")
k = 0
while 3**h * (a * 3**k + A) <= LIM:
    N = a * 3**k + A
    print(f"k={k:2d}: L_j-3k for j=0..{h}:", [int(C[3**j * N]) - 3*j - 3*k for j in range(h + 1)])
    k += 1

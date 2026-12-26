"""Red team T0047: exact (integer + high-precision) evaluation of the two T47 boundary cases and of the script's loop bound.
D = delta(Y) - dst_obs(H) - log2 W and E = delta(u) + delta(Z/u) - dst_obs(H) - log2 W are, up to a tiny log term,
integers minus log2 W; with W = 4 both statistics land exactly on the pre-registered threshold -3, and the verdict is decided
by the sign of the log term. Also counts the RA triples with Y <= limit that t47.py skips because its K-loop stops when
H*3^K - 1 > limit.
Usage: python3 t47_exact.py <cost.bin>
"""
import sys
from decimal import Decimal, getcontext
import numpy as np
getcontext().prec = 50
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
def Lmin(A):
    best, j = 99, 0
    while 3**j * A <= LIM:
        best = min(best, int(C[3**j * A]) - 3*j); j += 1
    return best
ln3 = Decimal(3).ln()
def l3(x): return Decimal(x).ln() / ln3
# F1 boundary: H=16140827 K=5 c=1 W=4
H, K, c, W = 16140827, 5, 1, 4
Y = H * 3**K - c
I = int(C[Y]) - 3*K - Lmin(H) - 2           # integer part; D = I - 3 log3(Y/(H 3^K)) = I + eps, eps > 0
eps = -3 * l3(Decimal(Y) / Decimal(H * 3**K))
print(f"F1 case: C(Y)={int(C[Y])}, Lmin(H)={Lmin(H)}, integer part {I}, D = {I} + {eps:.3E}  -> D >= -3: {I + eps >= -3}")
# F3 boundary: H=5315177 beta=6 L=7 u=4 W=4
H, b, L, u, W = 5315177, 6, 7, 4, 4
Z = H * 3**b + L
I2 = int(C[u]) + int(C[Z // u]) - 3*b - Lmin(H) - 2
eps2 = -3 * l3(Decimal(Z) / Decimal(H * 3**b))
print(f"F3 case: Z={Z}, C(u)={int(C[u])}, C(Z/u)={int(C[Z//u])}, Lmin(H)={Lmin(H)}, integer part {I2}, "
      f"E = {I2} + ({eps2:.3E})  -> E >= -3: {I2 + eps2 >= -3}")
# triples skipped by the K-loop bound of t47.py
heads = set()
def gen(es):
    last = es[-1] if es else None
    l = 4 if last is None else last + 2
    while True:
        h = 3**l + 11 + sum(3**e for e in es)
        if 9 * h > LIM: break
        heads.add(h); l += 1
    f = 3 if last is None else last + 2
    while 9 * (3**(f + 2) + 11 + sum(3**e for e in es) + 3**f) <= LIM:
        gen(es + [f]); f += 1
gen([])
skipped = 0
for h in heads:
    K = 2
    while h * 3**K - 1 <= LIM: K += 1
    for c in range(1, 31):
        if c < 3**(K - 1) and h * 3**K - c <= LIM: skipped += 1
print(f"heads {len(heads)}; RA triples with Y <= limit skipped by the loop bound: {skipped}")

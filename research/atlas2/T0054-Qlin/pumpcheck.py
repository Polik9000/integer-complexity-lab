"""Numeric sanity check of Věta 2 (minus-side affine pumping) on random heads (not a proof check).
For random a in [3^6, 3^9), e <= 8, c in {1,2,4,5}, M | c(3^e - 1), the first base K0 <= e+2 with M | a 3^K0 - c, it evaluates
the Horner certificate B_t = C(M) + C(y0) + t (3e + C(d)), d = c(3^e - 1)/M, and checks: B_t <= 3(K0 + t e) + C(a) + 1
implies t C(d) <= Delta_K0(a) + C(c) + 1, Delta_K0(a) = C(a) + 3 K0 - C(a 3^K0).
Usage: python3 pumpcheck.py <cost.bin> [trials] [seed]"""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'T0050-Q-long'))
import qlib
from qlib import C
LIM = qlib.load(sys.argv[1])
trials = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 54)
bad = tested = tested_pos = tight = maxt = 0
for _ in range(trials):
    a = rng.randrange(3 ** 6, 3 ** 9)
    if a % 3 == 0:
        continue
    e = rng.randrange(1, 9)
    c = rng.choice((1, 2, 4, 5))
    M0 = 3 ** e - 1
    for M in [m for m in range(2, c * M0 + 1) if (c * M0) % m == 0][:8]:
        d = c * M0 // M
        for K0 in range(0, e + 3):
            Z0 = a * 3 ** K0 - c
            if Z0 <= 0 or Z0 % M or a * 3 ** K0 > LIM:
                continue
            y0 = Z0 // M
            if not 1 <= y0 <= LIM:
                continue
            DK = C(a) + 3 * K0 - C(a * 3 ** K0)
            for t in range(0, 12):
                Bt = C(M) + C(y0) + t * (3 * e + C(d))
                if Bt <= 3 * (K0 + t * e) + C(a) + 1:
                    tested += 1
                    tested_pos += t >= 1
                    maxt = max(maxt, t)
                    bad += t * C(d) > DK + C(c) + 1
                    tight += t * C(d) == DK + C(c) + 1
            break
print(f"violating Horner certificates: {tested} (with t >= 1: {tested_pos}, max t {maxt}); bound failures {bad}; tight {tight}")

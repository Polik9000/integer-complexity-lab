"""Defect delta(a) = C(a) - 3 log3 a of random primes a = 2 (mod 3) per level (exact C from the EXP-0011 table).
Usage: python3 deltaprime.py <cost.bin> [sample] [seed]"""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'T0050-Q-long'))
import qlib
from qlib import C, is_prime
qlib.load(sys.argv[1])
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 7)
print("ell  mean_delta  mean/ell  median  p10  p90")
for l in (8, 10, 12, 14, 16, 18, 19):
    ds = []
    while len(ds) < n:
        a = rng.randrange(3 ** l, 3 ** (l + 1))
        if a % 3 == 2 and is_prime(a):
            ds.append(C(a) - 3 * math.log(a, 3))
    ds.sort()
    m = sum(ds) / n
    print(f"{l:3d}  {m:9.2f}  {m/l:8.3f}  {ds[n//2]:6.2f}  {ds[n//10]:5.2f}  {ds[9*n//10]:5.2f}")

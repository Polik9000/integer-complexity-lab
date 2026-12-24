"""T0040: list m <= mmax for which a_m (family_am.py) is prime, proved by lucas_prove.prove (probable-prime prefilter
with one Fermat test base 2).  Usage: python3 search_am.py mmax"""
import sys, math
sys.argv, mmax = sys.argv[:1], int(sys.argv[1])
from lucas_prove import a_of, prove
for m in range(2, mmax + 1):
    N, h = a_of(m)
    if pow(2, N - 1, N) != 1: continue
    ok, info = prove(N, h)
    print(f"m={m} h={h} digits={len(str(N))} {'PRIME (proved)' if ok else 'not proved'} {info}", flush=True)

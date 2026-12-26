"""Red team T0053: is the exploratory prime window [3^18, 3^18 + 2e7) representative of the level l = 18?

For primes a = 2 (mod 3) in a window, report the share with C(3a) < C(a) + 3 (drop at j = 1 only, so that windows
with different table coverage are comparable) and the share with any certified drop (all usable j).

Usage: python3 my_window_bias.py <cost.bin> lo1:span1 [lo2:span2 ...]
"""
import sys
import numpy as np

C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
NT = C.shape[0] - 1


def primes_in(lo, hi):
    r = int(hi**0.5) + 2
    sm = np.ones(r + 1, dtype=bool)
    sm[:2] = False
    for p in range(2, int(r**0.5) + 1):
        if sm[p]:
            sm[p * p::p] = False
    seg = np.ones(hi - lo, dtype=bool)
    for p in np.flatnonzero(sm):
        p = int(p)
        start = ((lo + p - 1) // p) * p
        seg[start - lo::p] = False
    a = lo + np.flatnonzero(seg).astype(np.int64)
    return a[a % 3 == 2]


for arg in sys.argv[2:]:
    lo, span = map(int, arg.split(':'))
    a = primes_in(lo, lo + span)
    ca = C[a].astype(np.int64)
    c3 = C[3 * a].astype(np.int64)
    d1 = (c3 < ca + 3).mean()
    best = ca.copy()
    m = a.copy()
    j = 0
    while True:
        j += 1
        m = 3 * m
        ok = m <= NT
        if not ok.any():
            break
        best = np.minimum(best, np.where(ok, C[np.where(ok, m, 0)].astype(np.int64) - 3 * j, 999))
    dall = (best < ca).mean()
    print(f"[{lo}, {lo + span}): primes = 2 mod 3: {len(a)}; drop at j=1: {100 * d1:.2f} %; any certified drop: "
          f"{100 * dall:.2f} %; mean C(a) - 3 log3 a = {np.mean(ca - 3 * np.log(a) / np.log(3)):.3f}")

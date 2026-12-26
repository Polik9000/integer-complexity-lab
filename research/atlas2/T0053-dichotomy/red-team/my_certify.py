"""Red team T0053: independent certification of drop-3 members.

For each given a: build an expression for 3a with the table as an oracle but with a different search order than the
authors' drops3.py (sums with the smaller summand first, then products with the LARGEST divisor <= sqrt first; own
factorisation), then check it with the strict parser algorithms/expression.py (evaluate()).  Also recheck, as a local
consistency test of the table at a, that no split a = x + y (all x <= a/2) and no a = d * e gives fewer than C(a) ones.

Usage: python3 my_certify.py <cost.bin> <repo root> a1 [a2 ...]
"""
import sys
import numpy as np

C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
sys.path.insert(0, sys.argv[2])
from algorithms.expression import evaluate  # noqa: E402

sys.setrecursionlimit(20000)
memo = {}


def factorize(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def divisors(n):
    ds = [1]
    for p, e in factorize(n).items():
        ds = [d * p**k for d in ds for k in range(e + 1)]
    return ds


def build(n):
    if n in memo:
        return memo[n]
    if n == 1:
        return '1'
    c = int(C[n])
    res = None
    # sums, small summand first, in chunks (vectorised)
    h = n // 2
    step = 1 << 16
    lo = 1
    while lo <= h and res is None:
        hi = min(h, lo + step - 1)
        xs = np.arange(lo, hi + 1, dtype=np.int64)
        tot = C[xs].astype(np.int16) + C[n - xs].astype(np.int16)
        hit = np.nonzero(tot == c)[0]
        if len(hit):
            x = int(xs[hit[0]])
            res = '(' + build(x) + ')+(' + build(n - x) + ')'
        lo = hi + 1
        if lo > 4096 and res is None:
            break  # give up on sums beyond small summands, try products
    if res is None:
        for d in sorted((d for d in divisors(n) if 2 <= d and d * d <= n), reverse=True):
            if int(C[d]) + int(C[n // d]) == c:
                res = '(' + build(d) + ')*(' + build(n // d) + ')'
                break
    if res is None:  # fall back to all sums
        for x in range(1, h + 1):
            if int(C[x]) + int(C[n - x]) == c:
                res = '(' + build(x) + ')+(' + build(n - x) + ')'
                break
    memo[n] = res
    return res


def local_check(a):
    """min over all splits of a, from the table (consistency of the table at a)"""
    h = a // 2
    best = 255
    chunk = 20_000_000
    for lo in range(1, h + 1, chunk):
        hi = min(h, lo + chunk - 1)
        s = C[lo:hi + 1].astype(np.int16) + C[a - hi:a - lo + 1][::-1].astype(np.int16)
        best = min(best, int(s.min()))
    pbest = min((int(C[d]) + int(C[a // d]) for d in divisors(a) if 2 <= d and d * d <= a), default=255)
    return best, pbest


for a in map(int, sys.argv[3:]):
    n = 3 * a
    e = build(n)
    ev = evaluate(e)
    ca = int(C[a])
    print(f"a={a}: C(a)={ca} (table), C(3a)={int(C[n])} (table); expression for 3a: value ok={ev.value == n}, "
          f"ones={ev.ones}, length={len(e)}; certified C(3a) <= {ev.ones} -> drop at j=1 >= {ca + 3 - ev.ones}")
    sb, pb = local_check(a)
    print(f"   local table check at a: min sum split {sb}, min product split {pb}, table C(a) {ca} -> "
          f"{'consistent' if min(sb, pb) == ca else 'INCONSISTENT'}")

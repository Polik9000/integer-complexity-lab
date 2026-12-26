"""T0050 red team: (1) numbers of the 'Rozbor' example a' = (3^m+1)/4 (m = 7: cost 69 vs 70 at M = 8, 118 = 118 at
M = 16), (2) exact search for (Q-) violations in the side regime with LONGER tails c (27 <= c < 243 and c = multiples of
a), prime heads a < 2187, Z <= LIM (every factorisation exact).  Independent helpers (no qlib).
Usage: python3 longc.py <cost.bin>
"""
import sys
import math
import numpy as np

cost = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
LIM = len(cost) - 1
N0 = 63300
sv = np.ones(N0 + 1, dtype=bool)
sv[:2] = False
for i in range(2, int(N0 ** 0.5) + 1):
    if sv[i]:
        sv[i * i::i] = False
P = np.flatnonzero(sv).astype(np.int64)


def isprime(n):
    if n < 2:
        return False
    k = np.searchsorted(P, math.isqrt(n), 'right')
    return not np.any(n % P[:k] == 0)


def divisors(n):
    k = np.searchsorted(P, math.isqrt(n), 'right')
    m, ds = n, [1]
    for p in P[:k][n % P[:k] == 0].tolist():
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        ds = [d * p ** j for d in ds for j in range(e + 1)]
    if m > 1:
        ds = ds + [d * m for d in ds]
    return ds


def tf(n):
    while n % 3 == 0:
        n //= 3
    return n


def L3(n):
    t = 0
    while n:
        n //= 3
        t += 1
    return t


def C(n):
    return int(cost[n])


def minus_min(Z, a):
    best, wit = None, None
    for x in divisors(Z):
        if x < 2 or x * x > Z:
            continue
        y = Z // x
        if tf(x) in (1, a) or tf(y) in (1, a):
            continue
        v = C(x) + C(y)
        if best is None or v < best:
            best, wit = v, (x, y)
    return best, wit


print("== (1) a' = (3^m+1)/4 ==")
for m in range(3, 16, 2):
    ap = (3 ** m + 1) // 4
    d = C(ap) - 3 * math.log(ap, 3)
    print(f"m={m} a'={ap} prime={isprime(ap)} len3={L3(ap)} C(a')={C(ap)} delta={d:.3f}")
ap, m = 547, 7
R2 = lambda M: (9 ** M - 1) // 8
x = 2 * (3 ** m + 1)
for M in (8, 16):
    K = 2 * M
    Z = ap * (3 ** K - 1)
    assert Z == x * R2(M)
    if R2(M) <= LIM:
        cy = C(R2(M))
    else:   # R2_16 = R2_8 * (9^8 + 1): certified upper bound from two exact table values
        cy = C(R2(8)) + C(9 ** 8 + 1)
    bound = 3 * K + C(ap) + 2
    Wc = K - L3(ap)
    print(f"a'=547 M={M} K={K} c=a' W_c={Wc} side-regime={Wc >= 2 * L3(ap) + 2}: "
          f"C(x)+UB(y) = {C(x)} + {cy} = {C(x) + cy} vs bound {bound}")

print("\n== (2) exact side-regime (Q-) search with longer c, prime heads a < 2187, Z <= LIM ==")
tot = {}
viol = []
for a in range(2, 2187):
    if a % 3 == 0 or not isprime(a):
        continue
    Ca, la = C(a), L3(a)
    K = 1
    while a * 3 ** K - 1 <= LIM:
        cs = set(range(27, 243)) | {a * j for j in range(1, 4)}
        for c in sorted(cs):
            if c >= 3 ** K or a * 3 ** K - c < 2:
                continue
            Wc = K - L3(c)
            if Wc < la + L3(c) + 2:
                continue
            kind = 'c=ja' if c % a == 0 else f'len3c={L3(c)}'
            tot[kind] = tot.get(kind, 0) + 1
            mcost, w = minus_min(a * 3 ** K - c, a)
            if mcost is not None and mcost < 3 * K + Ca + 2:
                viol.append((a, K, c, Wc, w, mcost, 3 * K + Ca + 2, kind))
        K += 1
print("points tested by kind:", dict(sorted(tot.items())))
print("violations:", len(viol), " by kind:",
      {k: sum(1 for v in viol if v[7] == k) for k in sorted({v[7] for v in viol})})
for v in viol[:40]:
    print("  a=%d K=%d c=%d W_c=%d x,y=%s cost=%d bound=%d %s" % (v[0], v[1], v[2], v[3], v[4], v[5], v[6], v[7]))
print("max W_c among violations:", max((v[3] for v in viol), default=None))

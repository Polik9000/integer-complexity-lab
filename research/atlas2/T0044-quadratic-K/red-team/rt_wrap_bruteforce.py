#!/usr/bin/env python3
"""Red-team (independent) brute force of the arithmetic core of T0044 Veta 1.

For small n, q and several l >= h+n+1 it checks, with exact integers:
  (W) 3^h * b = U*a + 1,                       (wrap identity)
  (S) s(b) = 2n+1,
  (P) for every j < h:  M(j) >= n+2, where
        M(j) = min( s(3^j b),  min_{v>=0, y>=1, 3^v*a*y <= 3^j b} s(3^j b - 3^v a y) + s(y) )
      is the exact cost (above star a) of the cheapest certificate that never uses a nontrivial
      factorisation of a (pure path, or peel off a whole multiple 3^v*a*y of the coefficient),
  (U) at j = h the peel y = U, T = 1 costs s(1)+s(U) = n+1  (upper bound side).
It also records min_{j<h} M(j) (tightness of n+2) and M(h).
No pruning: all (v, y) with 3^v*a*y <= 3^j*b are enumerated (only feasible for small parameters).
"""
import sys

def s(x):
    t = 0
    while x:
        t += x % 3
        x //= 3
    return t

def M(x, a):
    best = s(x)
    arg = ("pure",)
    v = 0
    while 3**v * a <= x:
        base = 3**v * a
        for y in range(1, x // base + 1):
            val = s(x - base * y) + s(y)
            if val < best:
                best, arg = val, ("peel", v, y)
        v += 1
    return best, arg

def run(nmax, qmax, extra_l, ymax_work=3_000_000):
    bad = 0
    rows = []
    for n in range(1, nmax + 1):
        for q in range(1, qmax + 1):
            h = q * n
            U = (3**n - 1) // 2
            c0 = 2 * sum(3**(i * n) for i in range(q))
            assert U * c0 + 1 == 3**h
            for l in [h + n + 1 + e for e in extra_l]:
                a = 3**l + 3**h + c0
                b = 3**(l - h) * U + U + 1
                assert 3**h * b == U * a + 1, "wrap"
                assert s(b) == 2 * n + 1, "s(b)"
                assert a % 3 == 2
                # work estimate: sum over j of (3^j b)/a
                work = sum((3**j * b) // a for j in range(h + 1))
                if work > ymax_work:
                    rows.append((n, q, l, "skipped (work %d)" % work))
                    continue
                mins = []
                for j in range(h):
                    m, arg = M(3**j * b, a)
                    mins.append(m)
                    if m < n + 2:
                        bad += 1
                        print("VIOLATION", n, q, l, j, m, arg)
                mh, argh = M(3**h * b, a)
                rows.append((n, q, l, "min_{j<h} M = %d (n+2 = %d), argmin j = %d, M(h) = %d via %s"
                             % (min(mins), n + 2, mins.index(min(mins)), mh, argh)))
    return bad, rows

if __name__ == "__main__":
    bad, rows = run(int(sys.argv[1]) if len(sys.argv) > 1 else 4,
                    int(sys.argv[2]) if len(sys.argv) > 2 else 3,
                    [0, 1, 3])
    for r in rows:
        print(*r)
    print("violations:", bad)

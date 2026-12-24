#!/usr/bin/env python3
# Sanity check of the combinatorial lemma (A) of T0044 for small parameters.
# a = 3^l + 3^h + c0, U = (3^n-1)/2, c0 = 2*sum_{i<q} 3^{i n}, h = q n, b = (U a + 1)/3^h.
# Claim: for 0 <= j < h, x = 3^j b: s(x) >= n+2 and every x = T + 3^v*a*y (y>=1) has s(T)+s(y) >= n+2.
def s(x):
    t = 0
    while x:
        t += x % 3; x //= 3
    return t
bad = 0; cases = 0
for n in range(1, 6):
    for q in range(1, 5):
        h = q*n; U = (3**n-1)//2
        c0 = 2*sum(3**(i*n) for i in range(q))
        assert U*c0 == 3**h - 1
        for l in range(h+n+1, h+n+4):
            a = 3**l + 3**h + c0
            assert (U*a+1) % 3**h == 0
            b = (U*a+1)//3**h
            assert b == U*3**(l-h) + U + 1 and s(b) == 2*n+1
            for j in range(h):
                x = 3**j*b
                assert s(x) >= n+2
                v = 0
                while 3**v*a <= x:
                    for y in range(1, x//(3**v*a)+1):
                        T = x - 3**v*a*y
                        cases += 1
                        if s(T)+s(y) < n+2:
                            bad += 1; print("BAD", n, q, l, j, v, y, T)
                    v += 1
print("cases", cases, "bad", bad)

# Control: without the extra digit 3^h (a = 3^l + c0) the bound n+2 fails; the minimum over
# s(b) and all peelings drops to n+1, which only ties with the wrap cost n+1 (no strict separation).
ties = 0; total = 0
for n in range(1, 5):
    for q in range(1, 4):
        h = q*n; U = (3**n-1)//2
        c0 = 2*sum(3**(i*n) for i in range(q))
        l = h+n+2
        a = 3**l + c0
        b = (U*a+1)//3**h
        best = s(b)
        for j in range(h):
            x = 3**j*b
            v = 0
            while 3**v*a <= x:
                for y in range(1, x//(3**v*a)+1):
                    best = min(best, s(x-3**v*a*y)+s(y))
                v += 1
        total += 1
        if best <= n+1: ties += 1
print("control without 3^h digit: parameter sets", total, "with min cost <= n+1:", ties)

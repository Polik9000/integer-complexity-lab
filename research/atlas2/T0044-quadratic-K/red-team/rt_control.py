#!/usr/bin/env python3
"""Red-team: (1) count the peelings enumerated by rt_wrap_bruteforce.py's range;
(2) independent check of the author's control claim: without the digit 3^h (a = 3^l + c0) the
non-factorisation cost min_{j<h} M(j) drops to <= n+1 (tie with the wrap cost n+1)."""
from rt_wrap_bruteforce import s, M

def peel_count(x, a):
    cnt, v = 0, 0
    while 3**v * a <= x:
        cnt += x // (3**v * a)
        v += 1
    return cnt

total = 0
for n in range(1, 9):
    for q in range(1, 6):
        h = q*n; U = (3**n-1)//2; c0 = 2*sum(3**(i*n) for i in range(q))
        for l in [h+n+1, h+n+2, h+n+4]:
            a = 3**l + 3**h + c0; b = 3**(l-h)*U + U + 1
            total += sum(peel_count(3**j*b, a) for j in range(h))
print("peelings enumerated (n<=8, q<=5, 3 values of l):", total)

ties = sets = 0
for n in range(1, 9):
    for q in range(1, 6):
        h = q*n; U = (3**n-1)//2; c0 = 2*sum(3**(i*n) for i in range(q))
        for l in [h+n+1, h+n+2, h+n+4]:
            a = 3**l + c0
            assert (U*a+1) % 3**h == 0
            b = (U*a+1)//3**h
            assert s(b) == n+1
            best = min(M(3**j*b, a)[0] for j in range(h))
            sets += 1
            ties += best <= n+1
print("control without 3^h digit: sets", sets, "with min_{j<h} M <= n+1:", ties)

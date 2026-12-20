"""Finite offset DP and all eventual root labels for a fixed coefficient.

The argument 'stable' supplies the base costs on divisors of a. A score is
an offset from 3k. Restricted mode permits addition only via +1.
"""

from functools import lru_cache


def strip(d):
    r = 0
    while d % 3 == 0:
        d //= 3
        r += 1
    return d, r


def make(cost, stable, restricted=False):
    @lru_cache(None)
    def profile(a, b):
        if not b:
            return stable[a], ()
        scores = {}
        for x in range(1, (1 if restricted else b) + 1):
            scores["+", x] = cost[x] + profile(a, b - x)[0]
        for d in range(2, b + 1):
            e, r = strip(d)
            if b % d == 0 and a % e == 0:
                scores["*", d] = cost[d] - 3 * r + profile(a // e, b // d)[0]
        best = min(scores.values())
        return best, tuple(sorted(key for key, price in scores.items() if price == best))

    return profile


def restricted_costs(n):
    c = [0, 1]
    for i in range(2, n + 1):
        best = 1 + c[i - 1]
        d = 2
        while d * d <= i:
            if i % d == 0:
                best = min(best, c[d] + c[i // d])
            d += 1
        c.append(best)
    return c


def cases(top):
    # Each a in P has stable cost C(a), with 1 instead assigned stable cost 0.
    # Rectangular grid deliberately includes overlapping descriptions.
    for a in (1, 2, 5, 7, 13, 73):
        for b in range(1, 81):
            k = 1
            while a * 3**k + b <= top:
                if 3**k > b:
                    yield a, b, k, a * 3**k + b
                k += 1

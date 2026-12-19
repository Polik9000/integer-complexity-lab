"""Independent finite audit of BLIND.md (6115634), using only Python 3.10+.

No checkout of the candidate, floating-point logarithm or convergence test.
The generator is untrusted. In particular, check() does not use its indexing.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import ceil, prod

M = 20160
S = 10**6
C = Fraction(166, 125)
DELTA = Fraction(1, 2000)
COST = {2: 1, 3: 2, 5: 3, 7: 4}
FLUSH = (2,) * 6 + (3, 3, 5, 7)


def require(ok, label):
    if not ok:
        raise ValueError(label)


def reconstruct():
    """Aggregate by the inverse image of each successor. Round once per state."""
    v = [0] * M
    weights = {d: 1328 * ((d**1000).bit_length() - 1) for d in COST}
    for _ in range(30):
        best = [None] * M
        for d, price in COST.items():
            # A successor y contributes to all s with s//d = y mod (M/d).
            sums = [0] * (M // d)
            for y, value in enumerate(v):
                sums[y % len(sums)] += value
            for s in range(M):
                q, r = divmod(s, d)
                z = 210 * (S * (price + r) - weights[d]) + (210 // d) * sums[q]
                if best[s] is None or z < best[s]:
                    best[s] = z
        # The ceiling commutes with the finite minimum, including negative values.
        v = [(x + 209) // 210 for x in best]
    return v


@cache
def direct_floor(d):
    """Round only after applying the full coefficient S*c."""
    return (d**int(S * C)).bit_length() - 1


def check(v):
    """Check all four options, then certify D1's chosen action twice per state."""
    require(len(v) == M and all(type(x) is int for x in v), "integer vector")
    span = max(v) - min(v)
    require(span < 8 * S, "span")
    require(prod(FLUSH) == M and prod(COST) == 210, "moduli")
    require(S * C == 1_328_000 and S * DELTA == 500, "units")
    floors = dict(zip(COST, (1000, 1584, 2321, 2807)))
    for d, ell in floors.items():
        require(M % d == 0 and 2**ell <= d**1000 < 2**(ell + 1), f"log {d}")

    choices, rounded, raw, tight = [], [], [], []
    for s, value in enumerate(v):
        candidates = []
        for d, price in COST.items():
            lifts = [divmod(s + j * M, d) for j in range(d)]
            require(all(0 <= y < M and r == s % d for y, r in lifts), f"lift {s} {d}")
            numerator = sum(v[y] - value + S * (price + r) for y, r in lifts)
            mean = Fraction(numerator, d)
            residual = mean - 1328 * floors[d]
            candidates.append((ceil(residual), d, residual, mean - direct_floor(d)))
        score, d, coarse, fine = min(candidates)  # smallest d on a rounded tie
        require(fine <= coarse <= -S * DELTA, f"drift {s}")
        choices.append(d)
        rounded.append(score)
        raw.append(coarse)
        tight.append(fine)

    digest = sha256("".join(f"{x}\n" for x in v).encode("ascii")).hexdigest()
    return {
        "states": len(choices),
        "counts": dict(sorted(Counter(choices).items())),
        "range": (min(v), max(v), span),
        "rounded": (min(rounded), max(rounded), rounded.index(max(rounded))),
        "max_raw": max(raw),
        "max_direct": max(tight),
        "vector_sha256": digest,
    }


def budgets():
    """Check the numerical bounds in both transfers. No construction of D or P."""
    require(max(COST) < 8 and 0 < 3 * C < 4, "price correction")
    require(max(cost + d - 1 for d, cost in COST.items()) == 10, "price")
    require(prod(FLUSH) == M and len(FLUSH) == 10, "flush")
    require(2**15 > M, "15 zero choices")
    # A, BLOCK sections 3-5, with D1's stronger local drift.
    moment = 1 + 30 * 7**15
    u = 10**9 * moment
    t = u**3
    overflow = Fraction(4 * moment, u)
    overhead = 8 + 10 * (4 * u**2 + 14) + 10 * (2 * t + 4 * u**2 + 14) * overflow
    require(overhead / t <= Fraction(988, 10**9) < DELTA, "A quotas")

    # D1, sections 5.1-5.3. All bounds below use the original constants.
    steps, k = 100_000, 10**24
    b = steps + len(FLUSH)
    flush_price = sum(COST[d] + d - 1 for d in FLUSH)
    require(flush_price == 37 and 8 - steps * DELTA + flush_price == -5, "cycle")
    exponent = 2 * k * (b + 1) + 10
    require(k * (steps + max(Counter(FLUSH).values())) + 6 <= exponent, "supply")
    require(ceil(k * (b + Fraction(1, 100))) <= k * (b + 1) <= exponent, "D divides P")
    bad = Fraction((10 * b)**2 + 4 * (100 * b)**2, k)
    require(bad < Fraction(5, 10**10), "Chebyshev")
    require(40 * (Fraction(2 * k, 100) + 1) <= k, "padding")
    mean_bound = -3 * (1 - bad) + 40 * (b + 1) * bad
    require(mean_bound < -2, "mean / K")
    require(12 * (b + 1) < 2 * 10**6 and C > Fraction(1, 10**6), "tau")
    require(C - 1 == Fraction(41, 125) and 4 - 3 * C == Fraction(2, 125), "thresholds")
    require(4 - 3 * C - Fraction(133, 10000) == Fraction(27, 10000), "gain vs E")
    return bad, mean_bound


if __name__ == "__main__":
    for key, result in check(reconstruct()).items():
        print(key, result)
    bad, bound = budgets()
    print("A quotas PASS")
    print("D1 bad <=", bad)
    print("D1 mean gap / K <=", bound)

"""Exact finite checks for H-0010, including the optional low-defect staircase.

No stored complexity table, optimization solver or floating point. Run directly
to print the checks. With --csv PATH also export the complete relaxed list.
"""
from argparse import ArgumentParser
import csv
from fractions import Fraction as Q
from math import factorial
from pathlib import Path


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def digits(n):
    total = 0
    while n:
        n, r = divmod(n, 3)
        total += r
    return total


def weight_lt(n, cost, m, price):
    """Sufficient strict comparison with p bounded above or below.

    Returns False on unresolved comparisons, including equality. All positives
    have been proved by a cross product, including for negative price differences.
    """
    k = 1893 if n >= m else 1892
    return ((digits(n) << price)**1000 * n**k
            < (digits(m) << cost)**1000 * m**k)


def below(n, cost, k):
    """Assigned defect strictly below k times delta(2)."""
    return 3**cost * 2**(3*k) < 3**(2*k) * n**3


def sums_and_constants():
    require(3**1892 < 2**3000 < 3**1893, "p bounds")
    require(929**1000 * 2**107 > 1000**1000, "two to minus e")
    require(80**100 > 26**100 * 2**162, "initial record above 5.2")
    require(2**2 * 15**3 < 28**3, "large b")
    q = Q(56, 55)**2 * Q(1929, 2000)
    require(q * Q(59049, 59048)**2 < 1, "b=1, including limiting gain")
    caps = []
    for price in range(5, 13):
        u = max(n for n in range(5, 56) if (n-1)**3 <= 3**(price-1))
        require(32*u*u <= 25*2**price, "sum cap")
        caps.append(u)
    require(caps == [5, 7, 10, 13, 19, 28, 39, 55], "table in proof")
    require(82**6 < 2*81**6 and 32*82**4 <= 25*2**26, "multiplicities")
    log_bound = 2*sum(Q(1, (2*i+1)*2**(2*i+1)) for i in range(5))
    exp_bound = sum(Q(996, 1000)**k / factorial(k) for k in range(7))
    require(log_bound > Q(1098, 1000) and exp_bound > Q(2706, 1000),
            "elementary series")
    require(2*10**9*10 < 63*107*1098*2706, "6.3")
    require(Q(25, 32)*Q(63, 10)*Q(81, 77) < Q(26, 5), "small factors")
    require(Q(24, 5)*Q(81, 77) < Q(26, 5), "other powers")
    expected = [1, 2, 2, 4, 4, 4, 4, 6, 4, 8, 8, 10, 10, 8, 10, 16, 12, 14,
                12, 16, 14, 18, 16, 12, 10, 12]
    for a, s in enumerate(expected):
        require(digits(1 << a) == s, ("digit table", a))
        if a != 15:
            require((5*s)**1000 < 24**1000 * 2**(107*a), ("seed", a))
    require((1262*26+100)**1000 < 4800**1000 * 2**(107*26)
            and 27*929 < 26*1000, "decreasing tail")
    require(4*16 < 81 and 6*32 < 3**10 and 3**10 > 2, "first carry")
    require(int("1122221122", 3) == 1 << 15, "word")
    for t in range(10):
        require(digits((1 << 15)*(3**t+1)) < 32, ("overlap", t))
    require((59049**3000 < 3*59048**3000), "limit correction below .001")
    return caps


def check_stabilization():
    for m, cost in enumerate((2, 3, 4, 5, 5, 6, 6, 6), 2):
        require((3*m-1)**3 > 3**(cost+2), ("terminal multiple", m))
    require(29**2*1000 > 30**2*929, "positive valuation costs at least one")
    require(3**7 > 2**11, "large summand vs valuation")
    # T < 21/4 needs tighter p than the rest of the proof.
    require(3**18927 < 2**30000 < 3**18928, "p refinement")
    require(64**10000 * 59049**20000
            < 21**10000 * 2**(15*1072) * 59048**20000, "T below 5.25")


def atoms():
    """Relaxation: include EVERY candidate 5..55 at cost from (1)."""
    items = [(2, 2)]
    for n in range(5, 56):
        cost = 1
        while 3**(cost-1) < (n-1)**3:
            cost += 1
        items.append((n, cost))
    return items


def relaxed():
    """All multisets of atoms up to but excluding defect 15e."""
    pool = atoms()
    require(all(3**c > x**3 for x, c in pool), "strict increase")

    def visit(i, n, c, path):
        yield (n, c, path)
        for j in range(i, len(pool)):
            x, price = pool[j]
            if below(n*x, c+price, 15):
                yield from visit(j, n*x, c+price, path+(x,))
    return list(visit(0, 1, 0, ()))


def verify_small(rows, record=(0, 1, 3, 7, 9, 11)):
    counts = [0]*len(record)
    winners = [0]*len(record)
    for n, cost, path in rows:
        i = max(i for i, exponent in enumerate(record)
                if not below(n, cost, exponent))
        k = record[i]
        counts[i] += 1
        if (n, cost) == (2**k, 2*k):
            winners[i] += 1
        else:
            require(weight_lt(n, cost, 2**k, 2*k), ("off staircase", path, k))
    require(winners == [1]*len(record), ("missing or duplicate", winners))
    for k, h in zip(record, record[1:]+(15,)):
        require(weight_lt(2**k, 2*k, 2**h, 2*h), ("order", k, h))
    # F_4 and larger shifts cost > .96 in defect. Their residual
    # seed has defect < 7e. W(8)*gain < W(128).
    require(82**75 < 3*81**75 and 8*108 < 960, "small shift")
    require((4*82**2)**1000 * 2**(4*108) < (6*81**2)**1000, "small shift gain")
    return counts


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    print("Sum caps", sums_and_constants())
    check_stabilization()
    print("Analytic constants and stabilization checks PASS")
    data = relaxed()
    counts = verify_small(data)
    print("Relaxed products below 15e", len(data))
    print("Counts for lower endpoints 0,1,3,7,9,11 times e", counts)
    print("One winner per interval, all other comparisons strict")
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as file:
            table = csv.writer(file, lineterminator="\n")
            table.writerow(["atoms", "value", "cost", "digit_sum"])
            for n, c, factors in data:
                table.writerow(["*".join(map(str, factors)), n, c, digits(n)])

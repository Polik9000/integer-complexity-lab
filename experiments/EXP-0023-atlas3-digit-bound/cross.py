"""Independent arithmetic checks of scan.cpp and the low-defect relaxation.

This file imports no research code. It uses a different product enumeration
and bounds log_2(s/t) by integer bit lengths, not by bounding p.
"""
from argparse import ArgumentParser
from collections import Counter
import csv
from itertools import combinations_with_replacement
from math import isqrt, prod
from pathlib import Path


def trits(n):
    # Repeated subtraction of the leading power, one digit unit per step.
    powers = [1]
    while powers[-1] <= n:
        powers.append(3*powers[-1])
    weight = 0
    while n:
        if powers[-1] <= n:
            n -= powers[-1]
            weight += 1
        else:
            powers.pop()
    return weight


def compare(x, c, y, b):
    """Prove W(x,c) < W(y,b) strictly. Exact equalities handled outside."""
    sx, sy = trits(x), trits(y)
    # 3^(d_x-d_y) = A/B.  Certify an upper bound h/q for log2(sx/sy).
    A, B = 3**c * y**3, 3**b * x**3
    for q in (32, 128, 512, 2048):
        h = (sx**q-1).bit_length() - (sy**q).bit_length()+1
        if B**q * 3**max(0, h) < A**q * 3**max(0, -h):
            return
    raise ArithmeticError(("weight not resolved", x, c, y, b))


def price_prefix(limit):
    costs = [0, 1]
    for n in range(2, limit+1):
        a = min(costs[i]+costs[n-i] for i in range(1, n//2+1))
        for d in range(2, isqrt(n)+1):
            if n%d == 0:
                a = min(a, costs[d]+costs[n//d])
        costs.append(a)
    return bytes(costs)


def read_small(path):
    with path.open(encoding="utf-8") as file:
        entries = list(csv.DictReader(file))
    checked = Counter()
    for row in entries:
        x, c = int(row["value"]), int(row["cost"])
        powers = tuple(map(int, row["atoms"].split("*"))) if row["atoms"] else ()
        if prod(powers) != x or int(row["digit_sum"]) != trits(x):
            raise ArithmeticError(("bad row", row))
        checked[powers, x, c] += 1
    return checked


def check_small(path):
    # Non-two factors have defect > .39, so at most four. The ceiling
    # table here comes from cubing the eight caps, independently of recursion.
    pool = [(u, next(i for i, cap in enumerate((5, 7, 10, 13, 19, 28, 39, 55), 5)
                     if u <= cap)) for u in range(5, 56)]
    if not all(3**(l-2) < (u-1)**3 <= 3**(l-1) and 3**(100*l-39) > u**300
               for u, l in pool):
        raise ArithmeticError("atom ceilings")
    seen = Counter()
    wins = set()
    for size in range(5):
        for other in combinations_with_replacement(pool, size):
            n, c = prod(u for u, _ in other), sum(l for _, l in other)
            if 3**c * 2**45 >= 3**30 * n**3:
                continue
            for j in range(15):
                x, l = n * 2**j, c + 2*j
                if 3**l * 2**45 >= 3**30 * x**3:
                    break
                key = (2,)*j + tuple(u for u, _ in other)
                seen[key, x, l] += 1
                record = next(k for k in (11, 9, 7, 3, 1, 0)
                              if 3**l * 2**(3*k) >= 3**(2*k)*x**3)
                if (x, l) == (2**record, 2*record):
                    wins.add(record)
                else:
                    compare(x, l, 2**record, 2*record)
    if seen != read_small(path) or wins != {0, 1, 3, 7, 9, 11}:
        raise ArithmeticError("incomplete or modified relaxation")
    return len(seen)


def check_cells(prices, path, limit):
    table = prices.read_bytes()
    if not 2 <= limit < len(table) or table[:limit+1] != price_prefix(limit):
        raise ArithmeticError("disagreement with complete recurrence")
    with path.open(encoding="utf-8") as file:
        cells = list(csv.DictReader(file))
    counts = Counter(table[1:])
    champions = []
    used = set()
    for row in cells:
        c, s, count, n = map(int, (row[k] for k in ("price", "digit_sum", "count", "largest")))
        if (table[n] != c or trits(n) != s or (c, s) in used or count <= 0):
            raise ArithmeticError(("wrong cell", row))
        used.add((c, s))
        counts[c] -= count
        u, l = n, c
        while u%3 == 0:
            u, l = u//3, l-3
        if (u, l) == (32768, 30):
            champions.append(n)
        else:
            compare(u, l, 32768, 30)
    if any(counts.values()):
        raise ArithmeticError("price frequencies disagree")
    target = []
    n = 32768
    while n < len(table):
        target.append(n)
        n *= 3
    if sorted(champions) != target:
        raise ArithmeticError(("unexpected champions", champions))
    return len(cells), sorted(champions)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("prices", type=Path)
    parser.add_argument("--cells", type=Path, default=Path("cells.csv"))
    parser.add_argument("--short", type=Path, default=Path("short.csv"))
    parser.add_argument("--prefix", type=int, default=10000)
    args = parser.parse_args()
    print("Independent multiset checks", check_small(args.short))
    total, winners = check_cells(args.prices, args.cells, args.prefix)
    print("Unpruned prefix", args.prefix, "price/digit cells", total)
    print("Exact interval maximizers", winners)

"""Small independent checks. No external data or candidate witnesses."""

from collections import Counter
from functools import cache
from itertools import combinations
from math import comb, isqrt
import resource
import sys
import time

PRICES = {2: 1, 3: 2, 5: 3, 7: 4}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def binary(n):
    require(n >= 2, "binary base")
    return n.bit_length() + n.bit_count() - 4


# A tree is the leaf 1 or a tuple (operator, left, right).
def add(a, b):
    return ("+", a, b)


def mul(a, b):
    return ("*", a, b)


def evaluate(tree):
    if tree == 1:
        return 1, 1
    op, a, b = tree
    require(op in ("+", "*"), "operator")
    x, u = evaluate(a)
    y, v = evaluate(b)
    return (x + y if op == "+" else x * y), u + v


def step(tree):
    return add(mul(tree, add(1, 1)), 1)


def geometric(q, d):
    def power(m):
        expr = add(1, 1)
        for _ in range(m - 1):
            expr = mul(expr, add(1, 1))
        return expr

    if d == 2:
        return add(1, power(q))
    if d == 3:
        return add(1, mul(power(q), add(1, power(q))))
    require(d in (5, 7), "geometric radix")
    a = (d - 1) // 2
    return add(1, mul(power(q), mul(add(1, power(a * q)), geometric(q, a))))


def tree_checks():
    count = 0
    for q in range(1, 8):
        for d, cost in PRICES.items():
            for r in range(d):
                # Fresh M_q from M_1 by q-1 increments. Its excess is q-2.
                expr = 1
                for _ in range(q - 1):
                    expr = step(expr)
                expr = mul(expr, geometric(q, d))
                for _ in range(r):
                    expr = step(expr)
                n = d * q + r
                require(evaluate(expr) == ((1 << n) - 1, 2 * n + q - 2 + cost + r),
                        ("tree", q, d, r))
                count += 1
    # Deliberately duplicate a nontrivial subtree. Both occurrences count.
    x = step(1)
    require(evaluate(mul(x, x)) == (9, 8), "copies")
    return count


@cache
def upper(k, radices):
    if k <= 2:
        require(k >= 1, "positive quotient")
        return -1
    if k == 3:
        return 0  # one increment from M_2, not a division down to M_1
    return min(upper(k // d, radices) + PRICES[d] + k % d
               for d in radices if d <= k)


def exact_small():
    """All positive last-operation splits, terms strictly smaller than n."""
    end = (1 << 13) - 1
    c = [0, 1]
    for n in range(2, end + 1):
        best = min(c[a] + c[n-a] for a in range(1, n // 2 + 1))
        for a in range(2, isqrt(n) + 1):
            if n % a == 0:
                best = min(best, c[a] + c[n // a])
        c.append(best)
    exact = [c[(1 << k) - 1] for k in range(2, 14)]
    for k, cost in enumerate(exact, 2):
        require(cost <= 2 * k + upper(k, tuple(PRICES)) <= 2 * k + binary(k),
                ("small optimum", k))
    return exact


def checks_96():
    # Place the one ternary step at each possible position, units first.
    hist = Counter()
    for r in range(96):
        costs = []
        for j in range(6):
            q, price = r, 0
            for d in [2] * j + [3] + [2] * (5 - j):
                q, digit = divmod(q, d)
                price += PRICES[d] + digit
            require(q == 0, "residue range")
            costs.append(price)
        hist[min(costs)] += 1
    total = sum(v * f for v, f in hist.items())
    require(total == 945 and 2**105 < 96**16, "96 check")
    return dict(sorted(hist.items())), total


def layer(r):
    n = 3 * r
    # Two distinct enumerations, including the leading one exactly once.
    members = {(1 << (n - 1)) + sum(1 << j for j in pos)
               for pos in combinations(range(n - 1), r - 1)}
    scan = {k for k in range(1 << (n - 1), 1 << n) if k.bit_count() == r}
    require(scan == members and len(members) == comb(n - 1, r - 1),
            ("layer", r))
    gains = Counter()
    old_strict = 0
    prefixes = Counter()
    for k in members:
        b = binary(k)
        u = upper(k, (2, 3))
        v = upper(k, tuple(PRICES))
        require(b == 4 * r - 4 and v <= u <= b, ("upper", k))
        old_strict += u < b
        gains[b - v] += 1
        for width in range(2, n + 1):
            a = k >> (n - width)
            tail = k - (a << (n - width))
            require(b == binary(a) + n - width + tail.bit_count(), ("bits", k))
            if upper(a, tuple(PRICES)) < binary(a):
                require(v < b, ("prefix", k))
                prefixes[a] += 1
                break
    for a, count in prefixes.items():
        require(count == comb(n - a.bit_length(), r - a.bit_count()),
                ("prefix multiplicity", a))
    require(sum(prefixes.values()) == len(members) - gains[0], ("cover", r))
    return (r, len(members), old_strict, sum(prefixes.values()),
            gains[0], dict(sorted(gains.items())))


def main():
    print("tree cases:", tree_checks())
    print("C(M_k), 2 <= k <= 13:", exact_small())
    print("D=96 histogram and sum:", checks_96())
    print("r size strict23 strict2357 undecided gain_histogram")
    for r in range(1, 7):
        row = layer(r)
        require(row[1] == (1, 5, 28, 165, 1001, 6188)[r-1], "control size")
        print(*row)
    require(upper(15, tuple(PRICES)) < binary(15) and
            upper(47, tuple(PRICES)) == binary(47), "internal word")
    require(upper(513, tuple(PRICES)) == 8 and
            upper(2565, tuple(PRICES)) == 11 and
            upper(2565, (2, 3)) == binary(2565) == 12, "radix five")
    # A numerical sanity check on the change of measure in the report.
    require(27**100 < 4**100 * 2**299, "entropy comparison")


if __name__ == "__main__":
    start, cpu = time.perf_counter(), time.process_time()
    main()
    print(f"wall_s={time.perf_counter()-start:.4f} cpu_s={time.process_time()-cpu:.4f}"
          f" maxrss_linux_KiB={resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}",
          file=sys.stderr)

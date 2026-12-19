"""Finite exclusions for the direct repricing of earlier constructions.

No solver, downloaded tables, floating point or unproved optimality claims.
Run with Python 3.10+ from the repository root. See FINITE.md for proofs.
"""
from collections import Counter
from functools import cache
from itertools import product
from math import prod
from time import process_time, monotonic
from resource import getrusage, RUSAGE_SELF

COST = {2: 1, 3: 2, 5: 3, 7: 4, 11: 5}
P = (2, 3, 5, 7)
SCALE = 10_000


def require(condition, label):
    if not condition:
        raise ValueError(label)


@cache
def upper(p):
    """Integer strictly above SCALE * (4/3) * log2(p)."""
    return ((p ** (4 * SCALE)).bit_length() - 1) // 3 + 1


def potential(m, rounds=32):
    primes = [p for p in COST if m % p == 0]
    prices = {p: [SCALE * (COST[p] + i) - upper(p) for i in range(p)]
              for p in primes}
    h = [0] * m
    for _ in range(rounds):
        new = [10**12] * m
        for p in primes:
            step = m // p
            for b in range(step):
                average = sum(h[b::step]) // p
                for r, fee in enumerate(prices[p]):
                    x = p*b + r
                    new[x] = min(new[x], average + fee)
        h = new
    return h


def residuals(m, h):
    """Recheck every prime action from its actual quotient states."""
    require(len(h) == m and all(type(v) is int for v in h), "potential")
    for p, a in COST.items():
        if m % p:
            continue
        target = upper(p)
        for x in range(m):
            left = p * (SCALE * (a + x % p) - target - h[x])
            left += sum(h[(x + j*m) // p] for j in range(p))
            yield left // p, x, p


def check_policies():
    for m in (6, 2310, 27720):
        h = potential(m)
        minimum = min(residuals(m, h))
        require(minimum[0] > 0, (m, minimum))
        print("M", m, "span", max(h)-min(h), "min (slack,x,p)", minimum)


@cache
def best_first(m, r):
    """Optimal digit sum and first prime, breaking ties by smaller prime."""
    if m == 1:
        return 0, 0
    return min((r % p + best_first(m//p, r//p)[0], p) for p in P if m % p == 0)


def canonical_end(word):
    # All suffixes ending at the newly appended letter must be canonical.
    m, r, total = 1, 0, 0
    for p, digit in reversed(word):
        m *= p
        r = r*p + digit
        total += digit
        if best_first(m, r) != (total, p):
            return False
    return True


@cache
def factors(d):
    require(d >= 1, "positive product")
    result = []
    for p in P:
        while d % p == 0:
            result.append(p)
            d //= p
    require(d == 1, "unsupported prime")
    return tuple(result)


def divisors(d):
    powers = [[p**j for j in range(a+1)] for p, a in Counter(factors(d)).items()]
    return (prod(t) for t in product(*powers))


def low_sums(targets, width, cap):
    """Count locally canonical words of sum < cap by product and suffix."""
    require(width >= 2 and cap >= 1, "window / cap")

    @cache
    def extend(suffix, p):
        for_next = []
        for digit in range(p):
            word = suffix + ((p, digit),)
            if canonical_end(word):
                for_next.append((word[1-width:], digit))
        return for_next

    # A row is needed only until its last extension to a larger divisor.
    needed = {b for d in targets for b in divisors(d)}
    uses = Counter(b//p for b in needed for p in P if b % p == 0)
    tab = {1: {(): [1]+[0]*(cap-1)}}
    for b in sorted(needed - {1}):
        row = {}
        for p in P:
            if b % p:
                continue
            for suffix, counts in tab[b//p].items():
                for word, shift in extend(suffix, p):
                    if word not in row:
                        row[word] = [0]*cap
                    dest = row[word]
                    for i in range(cap-shift):
                        dest[i+shift] += counts[i]
            uses[b//p] -= 1
            if not uses[b//p]:
                del tab[b//p]
        if uses[b]:
            tab[b] = row
        if b in targets:
            yield b, list(map(sum, zip(*row.values())))


def digit_lower(d, counts):
    left, bound = d, 0
    for count in counts:
        left = max(0, left-count)
        bound += left
    return bound


def margin(d, counts):
    # Lower bound on the sum of d costs minus an upper bound on the threshold.
    primes = factors(d)
    raw = d * sum(COST[p] for p in primes) + digit_lower(d, counts)
    return SCALE * raw - d * sum(upper(p) for p in primes)


def smooth(limit, primes=P):
    if not primes:
        yield 1
        return
    for d in smooth(limit, primes[1:]):
        while d <= limit:
            yield d
            d *= primes[0]


def check_blocks():
    pairs = {2**a * 3**b for a in range(32) for b in range(32-a) if a+b}
    box = set(smooth(2**40)) - {1}
    named = {24, 2**9 * 3**8, 2**11 * 3**9, 2**17 * 3**14, 2**15 * 3**14 * 5}
    require(len(pairs) == 527 and len(box) == 14854, "grid")
    pending = pairs | box
    for width in (2, 4, 5):
        excluded = set()
        # One further pass specifically for pure binary-ternary bases.
        group = pending if width < 5 else {d for d in pending if d % 5 and d % 7}
        for d, counts in low_sums(group, width, 15):
            if margin(d, counts) > 0:
                excluded.add(d)
                if d in named:
                    print("D", d, "width", width, "digit sum >=", digit_lower(d, counts))
        pending -= excluded
        print("width", width, "remaining in pairs", len(pending & pairs),
              "remaining in box", len(pending & box))
    require(not pending & (pairs | named), "published bases / pairs")
    require(not pending or min(pending) > 2**26, "small bases")
    require(len(pending) == 322 and min(pending) == 70778880, "box replay")
    require(all(d % 5 == 0 or d % 7 == 0 for d in pending), "binary-ternary")
    print("first unresolved D", min(pending, default=None))
    print("unresolved", *sorted(pending))


if __name__ == "__main__":
    start, cpu = monotonic(), process_time()
    check_policies()
    check_blocks()
    print("wall_s %.3f cpu_s %.3f maxrss_Linux_KiB %d" %
          (monotonic()-start, process_time()-cpu, getrusage(RUSAGE_SELF).ru_maxrss))

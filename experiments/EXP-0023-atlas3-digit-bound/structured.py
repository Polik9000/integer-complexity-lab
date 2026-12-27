"""Independent counterexample searches using expression upper costs only.

No floating-point evaluation of the offset, including near N_5.  A violation
at an upper cost would be a genuine violation for the optimal expression.
"""
from collections import Counter
from itertools import combinations_with_replacement
from math import prod
from random import Random


TARGET = 82024788684617382726280562119678361600
SEEDS = ((1, 0), (80, 13), (2048, 22), (32768, 30))
# 80=5*2^4. 1 with zero price is an omitted factor.
BLOCK = 3**10
SUM = bytearray(BLOCK)
for j in range(1, BLOCK):
    SUM[j] = SUM[j//3] + j%3


def weight(n):
    w = 0
    while n:
        n, m = divmod(n, BLOCK)
        w += SUM[m]
    return w


def cap(n, cost, s):
    """Require strict inequality against N_5, or identify its shifted cost."""
    if cost >= 243 and (cost-243)%3 == 0 and n == TARGET*3**((cost-243)//3) and s == 128:
        return True
    # Compare (s/128) with 2^(d(n,cost)-d(TARGET,243)).
    A = 3**cost * TARGET**3
    B = 3**243 * n**3
    for q in (1, 8, 64, 256, 1024):
        h = (s**q - 1).bit_length() - 7*q
        if B**q * 3**max(h, 0) < A**q * 3**max(-h, 0):
            return False
    raise ArithmeticError(("counterexample candidate or unresolved bound", n, cost, s))


def structured(max_shift, depth):
    for r in range(depth+1):
        for shifts in combinations_with_replacement(range(1, max_shift+1), r):
            n = prod(3**t+1 for t in shifts)
            c = 3*sum(shifts)+r
            for a, l in SEEDS:
                if n*a > 1:
                    yield n*a, c+l


def nested(samples, seed):
    rng = Random(seed)
    constants = [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (7, 6), (11, 8),
                 (13, 8), (19, 9), (55, 12), *SEEDS[1:]]
    for _ in range(samples):
        # Independent variable per shift. Products use disjoint variables.
        parts = [rng.choice(constants) for _ in range(rng.randint(1, 5))]
        for _ in range(rng.randint(1, 7)):
            i = rng.randrange(len(parts))
            a, c = parts[i]
            if len(parts) >= 2 and rng.randrange(3) == 0:
                u, v = parts.pop(i)
                j = rng.randrange(len(parts))
                a, c = parts[j]
                parts[j] = (u*a, v+c)
            else:
                b, cost = rng.choice(constants[:6])
                t = rng.randrange(0, 51)
                parts[i] = (a*3**t+b, c+3*t+cost)
        yield prod(a for a, _ in parts), sum(c for _, c in parts)


def check(stream):
    cells = {}
    count = 0
    for n, c in stream:
        count += 1
        key = (c, weight(n))
        cells[key] = max(n, cells.get(key, 0))
    winners = [(n, c) for (c, s), n in cells.items() if cap(n, c, s)]
    return count, len(cells), sorted(winners)


def first_carry(depth):
    # Carry-free geometric prefixes, then overlap at all ten offsets
    # around a duplicated final block, plus two further shifts. Verify the
    # loss relative to the prefix by a rational upper bound on the bonus.
    counts = Counter()
    x = 32768
    for r in range(depth+1):
        length = 10*2**r
        if weight(x) != 16*2**r or x*59048 != 32768*(3**length-1):
            raise ArithmeticError(("family", r))
        shifts = list(range(max(4, length-10), length))
        if r:
            shifts.append(length//2)
        for t in shifts:
            for tail in ((), (t+1,), (t+1, 2*t+3)):
                tags = (t,)+tail
                factor = prod(3**a+1 for a in tags)
                if weight(x*factor)*factor**2 >= weight(x)*2**len(tags)*3**(2*sum(tags)):
                    raise ArithmeticError(("tail", r, tags))
                counts[r] += 1
        x *= 1+3**length
    return sum(counts.values())


if __name__ == "__main__":
    print("Shift products (count, cells, maximizing pairs)", check(structured(40, 5)))
    print("Nested expressions (count, cells, maximizing pairs)", check(nested(150000, 9000)))
    print("First-carry tests through r=10", first_carry(10))

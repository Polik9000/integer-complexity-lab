"""Post-lock checks of proof ingredients. All arithmetic here is integral."""

import json
from itertools import product

from affine import make, restricted_costs
from common import W, gate, need, weight
from panel import prime
from wide import flags, splits


def grid(c):
    # Check the recursive minimizer by forward relaxation.
    from math import inf

    stable = [0, 0, *c[2:107]]
    dp = make(c, stable)
    states = {}
    n = 150
    for a in range(1, 107):
        f = [stable[a]] + [inf] * n
        labels = [set() for _ in f]

        def relax(b, v, tag):
            if v < f[b]:
                f[b] = v
                labels[b].clear()
            if v == f[b]:
                labels[b].add(tag)

        for e in range(1, a + 1):
            if a % e:
                continue
            d = e
            while d % 3 == 0:
                d //= 3
            if d != e or e == 1:
                continue
            mult = e
            r = 0
            while mult <= n:
                for j in range(1, n // mult + 1):
                    relax(mult * j, states[a // e][j] + c[mult] - 3 * r, ("*", mult))
                mult *= 3
                r += 1
        for b in range(n + 1):
            if b:
                need((f[b], tuple(sorted(labels[b]))) == dp(a, b), ("offset", a, b))
            for x in range(1, n - b + 1):
                relax(x + b, c[x] + f[b], ("+", x))
            d = 3
            r = 1
            while b and b * d <= n:
                relax(b * d, f[b] + c[d] - 3 * r, ("*", d))
                d *= 3
                r += 1
        states[a] = f
    return n * len(states)


def gap_checks():
    # Exhaustive small products. Check the exact implication including every
    # boundary k with 3^k<n. Use the actual number of input terms as M.
    cases = valid = 0
    for x in range(2, 351):
        for y in range(x, 1001):
            n = x * y
            a = n
            terms = weight(x) * weight(y)
            k, b, L = 0, 0, -1
            top = 0
            while 3 ** (top + 1) <= n:
                top += 1
            while a >= 3:
                b += a % 3 * 3**k
                if a % 3:
                    L = k
                a //= 3
                k += 1
                if b:
                    cases += 1
                    if k - terms > 2 * L and 2 * (k - terms - L) > top:
                        valid += 1
                        need(b % x == 0 and (n - b) % x == 0, ("carry", x, y, k))
    # The simple range may contain few separated examples. Add deliberate
    # examples near boundaries, without using any atlas costs.
    extra = 0
    for a, b, x in product(range(1, 13), range(1, 13), range(2, 20)):
        for k in range(1, 36):
            n = a * 3**k + b
            if b >= 3**k or n % x:
                continue
            L = 0
            while 3 ** (L + 1) <= b:
                L += 1
            hi = k
            while 3 ** (hi + 1) <= n:
                hi += 1
            terms = weight(x) * weight(n // x)
            if k - terms > 2 * L and 2 * (k - terms - L) > hi:
                need(b % x == 0 and (n - b) % x == 0, "extra")
                extra += 1
    return [cases, valid, extra]


def jumps(c, limit):
    # From a prime and the special residual t=1 predict one eventual jump.
    # A finite match demands two observations AFTER h and checks all later
    # observations through the endpoint. This is post-test exploration.
    rays = []
    for p in range(5, 107):
        if not prime(p):
            continue
        b = p + 1
        h = 0
        while b % 3 == 0:
            b //= 3
            h += 1
            g = weight(b) - 2
            if g <= 0:
                continue
            good = []
            bad = []
            k = 1
            while (p * 3**k + b) * 3 ** (h + 2) <= limit:
                x = p * 3**k + b
                v = x
                j = 0
                exact = True
                while v <= limit:
                    expected = 3 * (k + j) + c[p] + weight(b) - (g if j >= h else 0)
                    exact &= c[v] == expected
                    j += 1
                    v *= 3
                (good if exact else bad).append(k)
                k += 1
            rays.append([p, b, h, g, good, bad])
    return rays


def main():
    gate("400m", "1m")
    c = (W / "400m/cost.bin").read_bytes()
    f = (W / "400m/flags.bin").read_bytes()
    need((W / "1m/cost.bin").read_bytes() == c[:1_000_001], "price prefix")
    need(3**22 < 2**35 and 2501 * 35 < 3980 * 22, "log constants")
    need(
        [divmod(79 * 3**i, 73)[1] for i in range(7)] == [6, 18, 54, 16, 48, 71, 67]
        and weight(788) == 6,
        "73 division",
    )
    r = restricted_costs(10000)
    need(r == list(c[:10001]), "restricted prefix")
    dp = make(c, [0, 0, *c[2:107]])
    inc = make(r, [0, 0, *r[2:107]], True)
    need(dp(73, 79) == (19, (("+", 6),)) and inc(73, 79)[0] == 20, "73 profile")
    # Preserve full witnesses to the *minimality* checks of FIRST.
    checked = {}
    for n in [
        2,
        3,
        4,
        5,
        6,
        8,
        9,
        10,
        11,
        13,
        17,
        19,
        23,
        29,
        34,
        39,
        46,
        49,
        57,
        69,
        71,
        73,
        115,
        230,
        245,
        289,
        299,
        513,
        578,
        897,
        1156,
        1794,
        2987,
        56879,
        478960,
        38249,
        236519,
        4721323,
        28727339,
        21080618,
    ]:
        a, m = splits(n, c)
        need(flags(a, m) == f[n], n)
        checked[n] = [c[n], a, m]
    need([c[i] for i in [2, 5, 10, 23, 46, 115, 230]] == [2, 5, 7, 11, 12, 15, 17], "hole")
    need(3**17 * 107**3 < 3**16 * 230**3, "small defect")
    chains = {}
    for n in [23 * 3**11 + 8, 71 * 3**10 + 8, 38249, 236519, 4721323, 28727339, 299]:
        v = n
        rows = []
        while v < len(c):
            rows.append([v, c[v], c[v] - 3 * len(rows)])
            v *= 3
        chains[n] = rows
    return dict(
        cases=checked,
        chains=chains,
        grid=grid(c),
        carry=gap_checks(),
        special=jumps(c, len(c) - 1),
        powers=[(j, c[(1 << j) + 1], f[(1 << j) + 1]) for j in range(1, 29)],
        cross=[c[10_000_000] - c[10_000_001], f[1]],
    )


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, indent=1))

"""Small affine stress panels, also valid before loading the wide layer."""

from collections import Counter, defaultdict
from math import isqrt

from common import weight


def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def panel(c, f, lo, hi, restricted=None):
    rows = defaultdict(Counter)
    first, last = {}, {}
    samples = []

    def hit(tag, n, k, v, *label):
        rows[tag].update({"N": 1, "hits": int(v)})
        line = [n, k, *label]
        if not v and (tag not in first or first[tag] > line):
            first[tag] = line
        if not v and (tag not in last or last[tag][1] < k):
            last[tag] = line

    for p in (1, *[x for x in range(5, 101) if prime(x)]):
        base = 0 if p == 1 else c[p]  # 2..100 stable by Altman 8.2
        k = 1
        while p * 3**k <= hi:
            z = p * 3**k
            for b in range(1, min(3**k, p if p > 1 else 81, hi - z + 1)):
                n = z + b
                if n < lo:
                    continue
                cost = 3 * k + base + weight(b)
                flag = [2, 13, 5][b % 3]  # b mod 3 = 2 allows both +1,+2
                good = c[n] == cost
                tag = "pure" if p == 1 else "prime"
                for key in (tag, tag + "-s" + str(weight(b)), tag + "-k" + str(k)):
                    hit(key, n, k, good, p, b, cost, c[n])
                hit(tag + "-flags", n, k, good and f[n] == flag, p, b, cost, c[n], flag, f[n])
            if p == 1:
                k += 1
                continue
            n = z + p
            if lo <= n <= hi:
                pred = weight(p - 1) - 1
                hit("cliff", n, k, c[n - 1] - c[n] == pred, p, pred, c[n - 1] - c[n])
            for h in (1, 2, 3):
                r = 3**h
                b = (p + r - 1) // r
                if r * b >= 2 * p or 3 ** (h - 1) * b >= p or b >= 3**k:
                    continue
                n = z + b
                if not lo <= n * r <= hi:
                    continue
                pred = 3 * k + base + weight(b)
                gain = weight(b) - 1 - c[r * b - p]
                vals = [c[n * 3**j] - 3 * j for j in range(h + 1)]
                plateau = all(v == pred for v in vals[:-1])
                hit("flat" + str(h), n * r, k, plateau, p, n, pred, vals)
                if gain > 0:
                    hit(
                        "drop" + str(h),
                        n * r,
                        k,
                        plateau and vals[0] - vals[-1] >= gain,
                        p,
                        n,
                        gain,
                        vals,
                    )
                    samples.append([p, h, k, n, gain, pred, vals])
            if p == 73:
                n = z + 79
                if lo <= n <= hi:
                    hit("73cost", n, k, c[n] == 3 * k + 19, c[n] - 3 * k)
                    samples.append(
                        [
                            "73",
                            k,
                            n,
                            c[n] - 3 * k,
                            f[n],
                            None if restricted is None else restricted[n] - 3 * k,
                        ]
                    )
            k += 1
    return dict(rows=rows, first=first, last=last, cases=samples)

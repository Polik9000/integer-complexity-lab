"""Use only the admitted overlay. The independent wide table remains separate."""

import json
from collections import Counter

from common import W, admitted, gate, need
from wide import splits


def value(mask):
    v = 1
    for bit in range(mask.bit_length()):
        if mask >> bit & 1:
            v *= (1 << (1 << bit)) + 1
    return v


def subsets(m):
    u = (m - 1) & m
    while u:
        if u < (m ^ u):
            yield u, m ^ u
        u = (u - 1) & m


def analyze():
    prices = admitted()
    gate("400m")
    with (W / "400m/cost.bin").open("rb") as f:
        c = f.read()
    need(all(c[n] == v for n, v in prices.items() if n < len(c)), "overlap")
    pairs = Counter(v + 3 - prices[3 * n] for n, v in prices.items() if 3 * n in prices)
    inter = Counter(
        v + 3 - prices[3 * n] for n, v in prices.items() if 3 * n in prices and 3 * n >= len(c)
    )
    mask = {m: prices[value(m)] for m in range(1, 70) if value(m) in prices}
    need(set(mask) == set(range(1, 60)) | set(range(64, 70)), "mask domain")
    cuts = [(m, u, v) for m in mask for u, v in subsets(m) if u in mask and v in mask]
    masktriples = [m for m in mask if m % 2 == 0 and m + 1 in mask]
    full, seen, misses = [], set(), []
    for m in mask:
        n = value(m)
        if n >= len(c):
            continue
        plus, times = splits(n, c)
        expected = [min(value(a), value(b)) for a, b in subsets(m)]
        need(set(expected) <= set(times), ("missing cut", m))
        full.append([m, n, plus, times, sorted(set(times) - set(expected))])
        if m % 2 == 0:
            for d in {n, *times, *(n // x for x in times)}:
                if 3 * d < len(c):
                    seen.add(d)
                    if c[3 * d] != c[d] + 3:
                        misses.append([m, d])
    # Domain k=2..40. The gaps in direct sparse selection are deliberately visible.
    mersenne = []
    for k in range(2, 41):
        n = (1 << k) - 1
        v = prices.get(n)
        origin = "B"
        if v is None:
            need(n < len(c), k)
            v = c[n]
            origin = "DP supplement"
        mersenne.append([k, v, origin, 2 * k + k.bit_length() - 1 + k.bit_count() - 3 - v])
    return dict(
        admitted=len(prices),
        above=sum(n >= len(c) for n in prices),
        savings=pairs,
        above_target_savings=inter,
        mask=mask,
        mask_deviations=[m for m, v in mask.items() if v != 2 * m + m.bit_count()],
        cuts=len(cuts),
        cut_misses=[x for x in cuts if mask[x[0]] != mask[x[1]] + mask[x[2]]],
        masktriples=masktriples,
        full=full,
        divisors=sorted(seen),
        misses=misses,
        mersenne=mersenne,
    )


if __name__ == "__main__":
    print(json.dumps(analyze(), sort_keys=True, indent=1))

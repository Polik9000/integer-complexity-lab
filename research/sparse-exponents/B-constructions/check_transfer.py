"""Recompute the finite certificate without transfer.py, gap updates or its solver."""
from collections import Counter
from fractions import Fraction
import json
from math import comb
from pathlib import Path
import sys

from construct import ROOT, anchors, require

sys.path.insert(0, str(ROOT / "experiments" / "EXP-0009-mersenne-rank"))
from structures import exponent_costs


def start_rows(costs, depth):
    # Store every witness price relative to the price at the top, which is B(n).
    rows = [Counter() for _ in range(depth+1)]
    for n in range(131072, 262144):
        top = 14 + n.bit_count()
        require(costs[n] <= top, n)
        if costs[n] == top:
            prices = tuple(costs[n // 3**j] - top for j in range(1, depth+1))
            rows[depth][n % 3**depth, prices] += 2**(18 - n.bit_count())
    return rows


def step(r, prices, bit):
    # Standard digit DP, using just the new prefix residues and additive homogeneity.
    n = 2*r + bit
    new = [1 + bit]
    for i, cost in enumerate(prices, 1):
        new.append(cost + 1 + (n // 3**i) % 2)
    for i in range(len(prices)-1, -1, -1):
        new[i] = min(new[i], new[i+1] + 2 + (n // 3**i) % 3)
    if new[0] == 1 + bit:
        return n % 3**len(prices), tuple(x - new[0] for x in new[1:])
    return None


def gap_hist(rows):
    observed = Counter()
    for pool in rows:
        for (res, prices), weight in pool.items():
            gap = prices[0] + 2 + res % 3
            require(gap >= 0, (res, prices))
            observed[gap] += weight
    return observed


def survival(hist, denom):
    return sum(Fraction(w*((1 << (d+1))-1), denom << (d+1)) for d, w in hist.items())


def audit(data):
    require([data[k] for k in ("width", "depth", "steps", "scale")] ==
            [18, 8, 120, 2000000], "parameters")
    for seeds, label in [({}, "primary"), (anchors(), "archived")]:
        g, _ = exponent_costs(262143, seeds)
        hist = gap_hist(start_rows(g, 1))
        record = data["one_level"][label]
        require({str(e): w for e, w in hist.items()} == record["by_gap"], label)
        require(survival(hist, 3**17) == Fraction(record["one_gap_limit"]), label)
    rows = start_rows(g, 8)
    peak = 0
    count = 0
    require(len(data["trace"]) == 13, "trace")
    for t in range(121):
        denom = 3**(17+t)
        mass = sum(sum(pool.values()) for pool in rows)
        # Process higher depths first. On forgetting an alternative the other
        # prices do not change, even if they used that alternative earlier.
        cutoff = (denom+1999999)//2000000
        for j in range(8, 1, -1):
            keep = Counter()
            for (r, costs), w in rows[j].items():
                if w < cutoff:
                    rows[j-1][r % 3**(j-1), costs[:-1]] += w
                else:
                    keep[r, costs] = w
            rows[j] = keep
        size = sum(map(len, rows))
        peak = max(peak, size)
        require(sum(sum(pool.values()) for pool in rows) == mass, ("projection", t))
        if t % 10 == 0:
            s = data["trace"][t//10]
            require((t, size, mass, denom) == tuple(s[k] for k in
                    ("step", "states", "remaining", "denominator")), ("trace", t))
            require(survival(gap_hist(rows), denom) == Fraction(s["harmonic"]), ("tail", t))
        if t == 120:
            break
        for j in range(1, 9):
            nxt = Counter()
            count += 2*len(rows[j])
            for (r, costs), w in rows[j].items():
                for x in (0, 1):
                    state = step(r, costs, x)
                    if state is not None:
                        nxt[state] += (w << (1-x))
            rows[j] = nxt
    require(peak == data["peak_after_projection"], "peak")
    p = Fraction(mass, denom)
    require(p == Fraction(data["product_mass"]) < Fraction(39, 1000), "product")
    # At r=1000 compare every single-word probability via a direct binomial count.
    ratios = [Fraction(comb(3000-138, 1000-j)*3**137,
                       comb(2999, 999)*2**(138-j)) for j in range(1, 139)]
    worst = max(ratios)
    require(worst == ratios[45] == Fraction(data["ratio_at_1000"]), "max ratio")
    require(worst*p == Fraction(data["bound_at_1000"]) < Fraction(1, 25), "slice")
    require(survival(gap_hist(rows), denom) < Fraction(38715, 10**6), "infinite tail")
    print("OK", count, "transitions,", peak, "peak states, 13 checkpoints, 138 ratios")


if __name__ == "__main__":
    audit(json.loads(Path(sys.argv[1]).read_text()))

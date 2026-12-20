"""Upper bounds only. All steps are on the exponent of 2**k - 1."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from functools import cache
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from algorithms.expression import evaluate

START = {2: "1+1+1", 3: "(1+1)*(1+1+1)+1"}
EXPECTED = {3: 28, 4: 165, 5: 1001, 6: 6188}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def check_tree(expr, k, price):
    ev = evaluate(expr)
    require((ev.value, ev.ones) == ((1 << k) - 1, price), ("tree", k, price))


def anchors():
    """Reject missing / duplicate rows, and verify values and costs independently of optimality."""
    exp = ROOT / "experiments"
    early = exp / "EXP-0002-exact-mersenne-pilot" / "results_k20-61.jsonl"
    later = exp / "EXP-0008-mersenne-k62plus"
    data = json.loads((HERE / "early.json").read_text())
    require(set(data) == set(map(str, range(20, 40))), "early coverage")
    seeds = {}
    for path, lo, hi in [(early, 20, 39), (later / "results_k40-54.jsonl", 40, 54),
                         (later / "results.jsonl", 55, 69)]:
        for line in path.read_text().splitlines():
            row = json.loads(line)
            k = row["k"]
            if path == early and k >= 40:
                continue
            require(type(k) is int and lo <= k <= hi and k not in seeds, ("archive", k))
            expr, price = ((data[str(k)], row["exact"]) if k < 40 else
                           (row["ub_expression"], row["v_exact"]))
            require(type(price) is int, ("price", k))
            check_tree(expr, k, price)
            seeds[k] = expr
    require(set(seeds) == set(range(20, 70)), "seed coverage")
    return seeds


def binary(k):
    require(k >= 2, k)
    return k.bit_length() + k.bit_count() - 4


class PathCost(NamedTuple):
    excess: int
    threes: int
    start: int
    steps: str  # one letter per exponent digit, in forward order


# Digit d is the index in the corresponding alphabet.
DIGITS = {2: "01", 3: "abc"}
DECODE = {letter: (p, d) for p, word in DIGITS.items() for d, letter in enumerate(word)}


def solver(seeds):
    """Minimum in the digit grammar. Break ties by (number of 3s, start, word)."""
    bases = START | seeds

    @cache
    def best(k):
        require(k >= 2, k)
        options = []
        if k in bases:
            options.append(PathCost(bases[k].count("1") - 2*k, 0, k, ""))
        for p in (2, 3):
            q, d = divmod(k, p)
            if q >= 2:
                e, t, s, w = best(q)
                options.append(PathCost(e + p-1 + d, t + (p == 3), s, w + DIGITS[p][d]))
        return min(options)

    return best


def replay(k, price, start, word, bases, *, expand=False):
    """Read the proof forward, charging each leaf. Optional literal expansion for small k."""
    require(type(start) is int and start in bases, ("start", start))
    expr = bases[start]
    q = start
    leaves = expr.count("1")  # bases are parsed once before replay
    for letter in word:
        require(letter in DECODE, ("letter", letter))
        p, d = DECODE[letter]
        # Multiply by (P+1) or by (P*(P+1)+1). P is q separate copies of (1+1).
        if expand:
            power = "*".join(["(1+1)"] * q)
            factor = f"({power}+1)"
            if p == 3:
                factor = f"({power}*{factor}+1)"
            expr = f"({expr})*{factor}"
        leaves += 2*q + 1
        if p == 3:
            leaves += 2*q + 1
        q *= p
        for _ in range(d):
            if expand:
                expr = f"(1+1)*({expr})+1"
            leaves += 3
            q += 1
    require((q, leaves) == (k, price), ("replay", k, price, q, leaves))
    if expand:
        check_tree(expr, k, price)
        return expr


def layer(r):
    lead = 1 << (3*r-1)
    return sorted(lead + sum(1 << i for i in places)
                  for places in combinations(range(3*r-1), r-1))


def classify(a, b, bound):
    if a.excess < bound:
        return "raw+extra" if b.excess < a.excess else "raw"
    if b.excess < bound:
        return "seed-only"
    return "unresolved"


def scan(csv_file):
    old = anchors()
    for k, expr in START.items():
        check_tree(expr, k, 2*k + binary(k))
    tables = [START, START | old]
    plain, seeded = solver({}), solver(old)
    writer = csv.writer(csv_file, lineterminator="\n")
    writer.writerow(["r", "k", "U", "V0", "start0", "word0", "V1", "start1", "word1", "origin"])
    results = {}
    for r, count in EXPECTED.items():
        ks = layer(r)
        require(len(set(ks)) == len(ks) == count == comb(3*r-1, r-1), ("size", r))
        hist0, hist1, origins, extra, winners = (Counter() for _ in range(5))
        for k in ks:
            bound = 4*r - 4
            require((k.bit_length(), k.bit_count(), binary(k)) == (3*r, r, bound), ("layer", k))
            a, b = plain(k), seeded(k)
            require(b.excess <= a.excess <= bound, ("domination", k))
            row = [r, k, 2*k + bound]
            for path, bases, hist in zip((a, b), tables, (hist0, hist1)):
                price = 2*k + path.excess
                replay(k, price, path.start, path.steps, bases)
                hist[bound - path.excess] += 1
                row += [price, path.start, path.steps]
            origin = classify(a, b, bound)
            origins[origin] += 1
            if b.excess < a.excess:
                require(b.start in old, ("missing source", k))
                extra[a.excess - b.excess] += 1
                source = "EXP-0002" if b.start < 40 else "EXP-0008"
                winners[source + (" mixed" if b.threes else " binary")] += 1
            writer.writerow(row + [origin])
        results[r] = dict(n=count, raw=hist0, seeded=hist1, origins=origins,
                          additional_gain=extra, extra_witnesses=winners)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, help="output with both witnesses for every exponent")
    args = parser.parse_args()
    with args.csv.open("w", newline="", encoding="utf-8") as f:
        print(json.dumps(scan(f), indent=2, sort_keys=True))

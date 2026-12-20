"""Fixed B1 experiment. All assertions remain active with -O."""
import argparse
from collections import Counter
import json
from math import isqrt
from pathlib import Path
import tempfile

from by_leaves import first_occurrences
from depth import min_depth
from reference import (Root, check_observation, evaluate, expression, solve,
                       tight, write_rows)
import sources

N = 20_000
BUDGET = 33


def require(condition, where):
    if not condition:
        raise ArithmeticError(where)


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def published_witnesses(t):
    # Iraids et al., arXiv:1203.6462, section 5.2. Expand small constants
    # to actual trees. A power uses fresh copies each time.
    def power(base, exponent):
        unit = expression(t, base)
        s = unit
        for _ in range(1, exponent):
            s = f"({s}*{unit})"
        return s

    two, six = expression(t, 2), expression(t, 6)
    a = f"(1+({power(2, 2)}*{power(3, 2)}))"
    b = f"({two}+({power(3, 4)}*(1+({two}*{power(3, 10)}))))"
    c = f"(1+(({two}*{power(3, 2)})*(1+{power(2, 4)})))"
    d = f"(1+({power(3, 14)}*(1+{six})))"
    p, q = 353942783, 5139300347
    require(prime(p) and prime(q), "prime parameters")
    require(evaluate(f"({six}+({a}*{b}))") == (p, 63), "prime witness")
    require(evaluate(f"({six}+({c}*{d}))") == (2*q, 72), "twice-prime witness")
    # Other examples within the exhaustive interval.
    require([t[n].cost for n in (2, 41, 59, 82, 118, 2419, 4838)] ==
            [2, 12, 14, 13, 15, 25, 27], "Altman-Zelinsky good factors")
    require(all(Root("*", a, 4838 // a) in t[4838].roots for a in (2, 41, 59)),
            "three factorizations")
    require(t[1094].cost == t[2188].cost == 22, "Altman-Arias de Reyna")
    return {str(p): 63, str(2*q): 72}


def cross_check(t, layers, external):
    for n, row in t.items():
        require(layers.get(n) == (row.cost, set(row.roots), row.trees), ("layers", n))
    totals = Counter(k for k, _, _ in layers.values())
    first = {}
    drops = {}
    for n, row in t.items():
        first.setdefault(row.cost, n)
        if n > 1:
            drops.setdefault(t[n-1].cost - row.cost, n)
    lengths = [2*r.cost-1 for r in t.values()]
    series = {
        "A005245": [r.cost for r in t.values()],
        "A195101": [n for n, r in t.items() if not any(x.op == "+" for x in r.roots)],
        "A210659": min_depth(t),
        "A213923": lengths,
        "A005520": [first[k] for k in range(1, BUDGET+1)],
        "A005421": [totals[k] for k in range(1, BUDGET+1)],
        "A244743": [drops[k] for k in range(6)],
        "Ekhad": lengths,
    }
    sources.check({key: series[key][:size] for key, (_, size) in sources.SCOPE.items()},
                  external)
    sources.check_b_files(series)
    return dict(first_10000_solids_end=series["A195101"][9999],
                b_file_hashes_matched=sorted(sources.B_FILES),
                external_terms={key: n for key, (_, n) in sources.SCOPE.items()})


def verify(t, limit):
    cost = {n: t[n].cost for n in range(1, limit + 1)}
    categories, counts, flags = Counter(), Counter(), Counter()
    flags["add_without_one"] = 0
    lost, eligible, narrow = [], [], []
    total_trees = checked = max_a = 0
    for n, k in cost.items():
        row = t[n]
        require(n**3 <= 3**k, ("lower bound", n))
        profile = check_observation(t, n, k, row.roots, complete=True)
        categories[profile["category"]] += 1
        counts[len(row.roots)] += 1
        for flag in ("can_add", "can_multiply", "can_add_one", "must_add_one"):
            flags[flag] += profile[flag]
        if n > 1:
            require(profile["can_add_one"] == (k == 1 + cost[n-1]), ("+1", n))
        if prime(n):
            require(profile["category"] == "add", ("prime", n))
            flags["primes"] += 1
            flags["prime_can_add_one"] += profile["can_add_one"]
            flags["prime_must_add_one"] += profile["must_add_one"]
        if profile["can_add"] and not profile["can_add_one"]:
            flags["add_without_one"] += 1
        total_trees += row.trees
        for r in row.roots or (None,):
            require(evaluate(expression(t, n, r)) == (n, k), ("witness", n, r))
            checked += 1
            if r is None:
                continue
            require(tight(n, r, cost) is True, ("root", n, r))
            if r.op == "+":
                max_a = max(max_a, r.a)
                cube = (r.a * r.b)**3
                require(cube <= 3**k, ("threshold", n, r))
                if cube > 3**(k-1):
                    lost.append((n, r.a))
                if any(x.op == "+" for x in t[r.a].roots):
                    narrow.append((n, r.a))
                if cube == 3**k:
                    eligible.append((n, r.a))
                flags["add_roots"] += 1
            else:
                flags["mul_roots"] += 1
    max_roots = max(counts)
    return dict(limit=limit, categories=categories, flags=flags,
                sum_pairs=limit**2 // 4,
                factor_pairs=sum(limit//a - a + 1 for a in range(2, isqrt(limit)+1)),
                root_histogram={str(i): c for i, c in counts.items()},
                max_root_rows=[n for n in cost if len(t[n].roots) == max_roots],
                nonleaf_roots=checked-1, witnesses=checked, ordered_trees=total_trees,
                max_cost=max(cost.values()), max_small_addend=max_a,
                wrong_exponent_lost=len(lost), wrong_exponent_lost_rows=len({n for n, _ in lost}),
                wrong_exponent_first=lost[:5], solid_only_lost=len(narrow),
                threshold_equality=len(eligible))


def main(out, external):
    t = solve(N)
    layers = first_occurrences(BUDGET)
    evidence = cross_check(t, layers, external)
    summary = dict(
        prefix=verify(t, 10000), full=verify(t, N),
        by_leaves=dict(max_leaves=BUDGET, distinct_values=len(layers),
                       largest_value=max(layers), compared_rows=N),
        sources=evidence, checked_upper_bounds=published_witnesses(t))
    with out.open("w", encoding="ascii", newline="\n") as f:
        write_rows(t, f)
    summary["jsonl"] = dict(sha256=sources.digest(out.read_bytes()), bytes=out.stat().st_size)
    print(json.dumps(summary, indent=2, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=Path, help="keep the generated JSONL at this path")
    parser.add_argument("--external", type=Path, help="also read the raw sources on disk")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        main(args.rows or Path(tmp) / "rows.jsonl", args.external)

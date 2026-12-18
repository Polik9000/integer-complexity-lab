"""Secondary checks using the pinned EXP-0009 code and direct integer evaluation."""
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

from construct import ROOT, START, anchors, require, solver
from algorithms.expression import evaluate

EXP = ROOT / "experiments" / "EXP-0009-mersenne-rank"
sys.path.insert(0, str(EXP))
import structures

LIMIT = (1 << 18) - 1
EXPECTED_DIGEST = {
    EXP / "structures.py": "a5155c9d802e05b955cd8be78c1788ced7fe43604b96eb98558221673d3a96fb",
    EXP / "structures.json": "30b899fce707a386f4a0704742e24381d51c179487df1306425b814e9609ddb6",
}


def value_check(k, price, root, word, bases):
    """No DP, no decoding table from the generator. Shifts just evaluate multiplication."""
    require(root in bases, ("seed", root))
    ev = evaluate(bases[root])
    x, c, q = ev.value, ev.ones, root
    for ch in word:
        if ch in "01":
            x = (x << q) + x
            c += 2*q + 1
            q *= 2
            d = int(ch)
        elif ch in "abc":
            x = (x << (2*q)) + (x << q) + x
            c += 4*q + 2
            q *= 3
            d = ord(ch) - ord("a")
        else:
            raise ValueError(ch)
        x = ((x+1) << d) - 1  # numerical evaluation of d successive 2*x+1 operations
        c += 3*d
        q += d
    require((x, c, q) == ((1 << k)-1, price, k), ("evaluation", k, price))


def prefix_counts(costs):
    # Coefficient by weight of prefixes still unresolved in the given grammar.
    h = Counter(k.bit_count() for k in range(1 << 17, LIMIT+1)
                if costs[k] == 14 + k.bit_count())
    mass = Fraction(sum(n << (18-j) for j, n in h.items()), 3**17)
    return dict(by_weight=h, total=sum(h.values()), mass=str(mass))


def compare(old, summary):
    results = []
    for seeds, label in [({}, "raw_gain"), (old, "seeded_gain")]:
        g, _ = structures.exponent_costs(LIMIT, seeds)
        solve = solver(seeds)
        for k in range(2, LIMIT+1):
            require(solve(k).excess == g[k] <= structures.binary_excess(k), (label, k))
        for band in summary["scans"]:
            delta = Counter(str(structures.binary_excess(k) - g[k])
                            for k in range(band["lo"], band["hi"]+1))
            require(dict(delta) == band[label], ("§7.2", label, band["lo"]))
        solve.cache_clear()
        results.append(g)
    return results


def read_rows(path, old, arrays):
    counts = Counter()
    hist = {}
    bases = [START, START | old]
    expected = ((r, k) for r in range(3, 7)
                for k in range(1 << (3*r-1), 1 << (3*r)) if k.bit_count() == r)
    with path.open(newline="") as stream:
        rows = csv.DictReader(stream)
        for r, k in expected:
            row = next(rows)
            u = 2*k + 4*r - 4
            require((r, k, u) == tuple(int(row[x]) for x in ("r", "k", "U")), ("row", k))
            prices = []
            for j in (0, 1):
                v = int(row[f"V{j}"])
                require(v == 2*k + arrays[j][k], ("cost", j, k))
                value_check(k, v, int(row[f"start{j}"]), row[f"word{j}"], bases[j])
                hist.setdefault(r, [Counter(), Counter()])[j][u-v] += 1
                prices.append(v)
            a, b = prices
            require(b <= a <= u, k)
            name = {(True, True): "raw+extra", (True, False): "raw",
                    (False, True): "seed-only", (False, False): "unresolved"}
            require(row["origin"] == name[a < u, b < a], ("source", k))
            counts[r] += 1
        require(next(rows, None) is None, "extra data")
    require(counts == {3: 28, 4: 165, 5: 1001, 6: 6188}, counts)
    return hist


def moments(blocks):
    for (a, b), record in zip([(5, 1), (6, 1), (10, 2), (16, 3)], blocks, strict=True):
        w, _ = structures.cost_block(a, b)
        require(len(w) == record["base"] and sum(w) == record["sum"] and
                Counter(map(str, w)) == record["hist"], ("§7.3", a, b))
        if (a, b) == (5, 1):
            for r in range(96):
                direct = min((r % 2**i).bit_count() + ((r >> i) % 3) +
                             ((r >> i) // 3).bit_count() for i in range(6))
                require(7 + direct == w[r], ("96", r))
            require(sum(w) == 945 and 2**105 < 96**16, "96 mean")
    D = len(w)
    z = Fraction(6, 5)
    moment = sum(n * z**i for i, n in Counter(w).items()) / D
    require(D == 2**16 * 3**3 and D**293 > 2**6080, "D")
    require(D * moment**300 < z**9120, "upper tail")
    require(4*Fraction(15, 16)**600 < Fraction(7, 8)**279, "lower tail")
    # c_D > 4/3 for each tabulated D. Use an integer separator t with
    # 3 sum(w) > 4 D t/10 and D**10 < 2**t.
    for block, t in zip(blocks, [66, 76, 132, 208], strict=True):
        D = block["base"]
        require(30*block["sum"] > 4*D*t and D**10 < 2**t, ("4/3", D))
    return str(moment)


def main(csv_path):
    for path, digest in EXPECTED_DIGEST.items():
        require(sha256(path.read_bytes()).hexdigest() == digest, path.name)
    data = json.loads((EXP / "structures.json").read_text())
    old = anchors()
    arrays = compare(old, data["exponent"]["data"])
    hist = read_rows(csv_path, old, arrays)
    out = dict(range_checked=[2, LIMIT], histograms=hist, blocks_checked=4,
               moment=moments(data["blocks"]["data"]),
               raw18=prefix_counts(arrays[0]), seeded18=prefix_counts(arrays[1]))
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main(Path(sys.argv[1]))

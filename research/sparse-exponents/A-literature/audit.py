"""Small independent checks on EXP-0009 and the exponent operations. No search for C."""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from algorithms.expression import add, evaluate, mul, ones_sum

EXP = ROOT / "experiments" / "EXP-0009-mersenne-rank"
OLD = ROOT / "experiments" / "EXP-0008-mersenne-k62plus"


def require(test, label):
    if not test:
        raise ValueError(label)


def power(n):
    require(n >= 1, n)
    return "*".join(["(1+1)"] * n)


def next_m(s):
    return add(mul(s, "1+1"), "1")


def repunit(p, q):
    x = power(q)
    if p == 2:
        return add("1", x)
    if p == 3:
        return add("1", mul(x, add("1", x)))
    if p == 5:
        return add("1", mul(x, mul(add("1", x), add("1", power(2*q)))))
    if p == 7:
        return add("1", mul(x, mul(repunit(3, q), add("1", power(3*q)))))
    raise ValueError(p)


def trees():
    count = 0
    s = "1"
    for q in range(1, 17):
        for p, extra in [(2, 1), (3, 2), (5, 3), (7, 4)]:
            v = mul(s, repunit(p, q))
            for d in range(p):
                t = evaluate(v)
                require(t.value == 2**(p*q+d)-1, (q, p, d, "value"))
                require(t.ones == s.count("1") + 2*(p-1)*q + extra + 3*d,
                        (q, p, d, "cost"))
                count += 1
                v = next_m(v)
        s = next_m(s)
    return count


def prefixes():
    # 7, 9, 513 cost at most 6, 6, 18. Build the first five inputs explicitly.
    three = ones_sum(3)
    seven = next_m(three)
    nine = mul(three, three)
    u7 = next_m(mul(seven, nine))
    u9 = mul(seven, add("1", mul(power(3), nine)))
    plus9 = mul(mul(three, nine), add("1", mul("1+1", nine)))
    u18 = mul(u9, plus9)
    seeds = {35: mul(u7, repunit(5, 7)), 36: mul(u18, repunit(2, 18))}
    for k in range(37, 40):
        seeds[k] = next_m(seeds[k-1])
    for name in ("results_k40-54.jsonl", "results.jsonl"):
        for line in (OLD / name).read_text().splitlines():
            row = json.loads(line)
            k = row["k"]
            require(k not in seeds, k)
            seeds[k] = row["ub_expression"]
    require(set(seeds) == set(range(35, 70)), "seed range")
    for k in range(70, 128):
        v = mul(seeds[k//2], repunit(2, k//2))
        seeds[k] = next_m(v) if k % 2 else v
    via42 = evaluate(next_m(mul(seeds[42], repunit(3, 42))))
    require(via42.value == 2**127 - 1 and via42.ones == 259, "127 via 42")
    for k, s in seeds.items():
        t = evaluate(s)
        bound = 2*k + k.bit_length() + k.bit_count() - 4
        require(t.value == 2**k - 1, (k, "value"))
        require(t.ones < bound if k < 64 or k >= 70 else t.ones == bound, (k, "cost"))
    return {"parsed": len(seeds), "strict": 29 + 58,
            "binary_from_63": evaluate(seeds[127]).ones, "via_42": via42.ones}


def block(a, b):
    # Generate by total radix count. Adjacent columns are extended separately.
    layer = {0: bytearray([0])}
    for size in range(1, a+b+1):
        more = {}
        for j in range(max(0, size-a), min(b, size)+1):
            i = size-j
            size_d = 2**i * 3**j
            rows = []
            for p, old in ((2, j), (3, j-1)):
                if old not in layer:
                    continue
                v = bytearray(size_d)
                for d in range(p):
                    v[d::p] = layer[old].translate(bytes((x+p-1+d) % 256 for x in range(256)))
                rows.append(v)
            more[j] = rows[0] if len(rows) == 1 else bytearray(map(min, *rows))
        layer = more
    return layer[b]


def density():
    old = json.loads((EXP / "density.json").read_text())
    archive = json.loads((EXP / "structures.json").read_text())["blocks"]["data"]
    totals = {}
    for row in archive:
        a, b = row["a"], row["b"]
        require(2*a + 4*b < 256, "cost could overflow")
        costs = block(a, b)
        d = len(costs)
        hist = Counter(costs)
        require(d == row["base"] and sum(costs) == row["sum"], d)
        require(dict(hist) == {int(k): x for k, x in row["hist"].items()}, d)
        totals[d] = sum(costs)
        if d == 96:
            brute = [7 + min((n % (2**i)).bit_count() + ((n >> i) % 3)
                             + ((n >> i)//3).bit_count() for i in range(6))
                     for n in range(96)]
            require(brute == list(costs) and 2**105 < 96**16, "96")
    require(totals == {96: 945, 192: 2161, 9216: 176545, 1769472: 52526047}, "totals")
    require(d == old["D"] == 2**16 * 3**3, "final base")
    require(hashlib.sha256(costs).hexdigest() == old["vector_sha256"], "digest")
    z, u = Fraction(6, 5), Fraction(7, 8)
    moment = sum(m*z**c for c, m in hist.items()) / d
    require(moment == Fraction(old["moment"]), "moment")
    require(d**293 > 2**6080 and d * moment**300 < z**9120, "upper tail")
    require(4*((1+u)/2)**600 < u**279, "lower tail")
    # 1.430 < sum/(d log2(d)) < 1.431 follows using this rational bracket.
    lo = (d**10000).bit_length() - 1
    require(1430*d*(lo+1) < 1000*10000*sum(costs) < 1431*d*lo, "ratio")
    return {"sums": totals, "log_floor_10000": lo, "moments_and_digest": True}


def history_test(csv_path):
    """Check all stopped paths for selected initial states with one copy per prime."""
    actions = [int(line.split(",")[1]) for line in csv_path.read_text().splitlines()]
    modulus = 20160
    primes = (2, 3, 5, 7)
    supply = 210
    require(len(actions) == modulus and set(actions) == set(primes), "policy")
    starts = {0, 1, 105, 110, 210, 637, 10146, 16667, modulus-1}
    stopped = Counter()
    histories = 0
    for start in sorted(starts):
        # Actual divisions for every allowed high part, grouping entire histories.
        observed = Counter()
        for z in range(supply):
            value = start + modulus*z
            states = [start]
            used = set()
            while (p := actions[states[-1]]) not in used:
                used.add(p)
                value //= p
                states.append(value % modulus)
            observed[tuple(states)] += 1
            stopped[len(used)] += 1
        # The ideal Markov law stops before requesting a repeated factor.
        expected = {}
        stack = [((start,), supply)]
        while stack:
            path, multiplicity = stack.pop()
            x = path[-1]
            p = actions[x]
            if multiplicity % p:
                expected[path] = multiplicity
            else:
                for j in range(p):
                    y = x//p + j*(modulus//p)
                    stack.append((path+(y,), multiplicity//p))
        require(observed == expected, ("stopped paths", start))
        histories += len(observed)
    require(set(stopped) == {1, 2, 3, 4}, "missing history length")
    return dict(starts=sorted(starts), inputs=len(starts)*supply,
                histories=histories, divisions=dict(sorted(stopped.items())))


if __name__ == "__main__":
    start, wall = time.process_time(), time.monotonic()
    report = dict(transition_trees=trees(), prefix_tests=prefixes(), density=density())
    if len(sys.argv) > 1:
        require(len(sys.argv) == 2, "usage: audit.py [potential.csv]")
        report["coupling"] = history_test(Path(sys.argv[1]))
    report.update(python=sys.version.split()[0], cpu_s=round(time.process_time()-start, 4),
                  wall_s=round(time.monotonic()-wall, 4),
                  maxrss_linux_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    print(json.dumps(report, indent=2))

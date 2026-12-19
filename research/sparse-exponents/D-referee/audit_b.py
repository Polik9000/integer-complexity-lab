"""D2. Verify A's auxiliary arithmetic and B's finite bounds, from data only.

Default: read nine files by git show at pinned commits. Optional argument DIR
selects a flat export under DIR/base and DIR/B (filenames are unique per set).
No candidate code or precomputed costs are used for the dynamic programs.
"""
import ast
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import resource
import subprocess
import sys
import time

BASE = "536c5ddab793c271b338a2e0a3aad023664e9319"
B = "8bdfa203a14f51c1e2320ca29714ac12f4453423"
LAST = 2**18 - 1
CONTROL = {3: 28, 4: 165, 5: 1001, 6: 6188}


def check(test, why):
    if not test:
        raise ValueError(why)


def read(name, folder=None):
    ref = BASE if folder else B
    if len(sys.argv) > 1:
        data = (Path(sys.argv[1]) / ("base" if folder else "B") / name).read_bytes()
    else:
        path = ("experiments/" + folder if folder else
                "research/sparse-exponents/B-constructions")
        data = subprocess.check_output(["git", "show", f"{ref}:{path}/{name}"])
    if name.endswith(".jsonl"):
        return [json.loads(row) for row in data.splitlines()]
    return json.loads(data)


def binary(n):
    return n.bit_length() + n.bit_count() - 4


def parse(expr):
    """Observe every 1 leaf and reject everything except addition and product."""
    def walk(a):
        if type(a) is ast.Constant and type(a.value) is int and a.value == 1:
            return 1, 1
        check(type(a) is ast.BinOp and type(a.op) in (ast.Add, ast.Mult), "operator")
        x, i = walk(a.left)
        y, j = walk(a.right)
        return (x+y if type(a.op) is ast.Add else x*y), i+j
    check(set(expr) <= set("1+*()"), "alphabet")
    return walk(ast.parse(expr, mode="eval").body)


def seeds():
    base = {2: "1+1+1", 3: "1+(1+1)*(1+1+1)"}
    early = read("early.json")
    rows = read("results_k20-61.jsonl", "EXP-0002-exact-mersenne-pilot")
    prices = {2: 3, 3: 6}
    for row in rows:
        k = row["k"]
        if 20 <= k < 40:
            base[k], prices[k] = early[str(k)], row["exact"]
    for name in ("results_k40-54.jsonl", "results.jsonl"):
        for row in read(name, "EXP-0008-mersenne-k62plus"):
            k = row["k"]
            check(k not in base, "duplicate seed")
            base[k], prices[k] = row["ub_expression"], row["v_exact"]
    check(set(base) == {2, 3, *range(20, 70)}, "coverage")
    for k, tree in base.items():
        check(parse(tree) == (2**k-1, prices[k]), ("seed", k))
    c = {k: v-2*k for k, v in prices.items()}
    for k in c:
        check(c[k] >= k.bit_length()-4 and
              (k.bit_count() > 1 or c[k] == binary(k)), ("barrier", k))
    check(all(c[k+1] <= c[k]+1 for k in range(20, 69)) and
          c[69] == binary(69), "normalization")
    return c


def trees(c):
    def x(q):
        return "("+"*".join(["(1+1)"]*q)+")"

    def factor(p, q):
        if p == 2:
            return "(1+"+x(q)+")"
        a = (p-1)//2
        if a == 1:
            return "(1+"+x(q)+"*(1+"+x(q)+"))"
        return "(1+"+x(q)+"*(1+"+x(q*a)+")*"+factor(a, q)+")"

    def succ(z):
        return "(1+("+z+")*(1+1))"

    seed = "1"
    for q in range(1, 17):
        for d, p in enumerate([2, 3, 5, 7], 1):
            t = seed+"*"+factor(p, q)
            for r in range(p):
                check(parse(t) == (2**(p*q+r)-1, 3*q-2+2*q*(p-1)+d+3*r),
                      ("A tree", q, p, r))
                t = succ(t)
        seed = succ(seed)
    # Reconstruct A's first five seed choices separately from B's archive.
    three, nine = "(1+1+1)", "(1+1+1)*(1+1+1)"
    seven = succ(three)
    m7 = succ(seven+"*"+nine)
    m9 = seven+"*(1+"+x(3)+"*"+nine+")"
    f9 = three+"*"+nine+"*(1+(1+1)*"+nine+")"
    t = m9+"*"+f9+"*"+factor(2, 18)
    costs = c.copy()
    for k in range(35, 40):
        v, ones = parse(m7+"*"+factor(5, 7) if k == 35 else t)
        check(v == 2**k-1, ("short seed", k))
        costs[k] = ones-2*k
        if k >= 36:
            t = succ(t)
    for k in range(70, 128):
        costs[k] = costs[k//2]+1+k%2
    for k in range(35, 128):
        check((costs[k] == binary(k) if 64 <= k <= 69 else costs[k] < binary(k)),
              ("six bits", k))
    check(254+costs[127] == 260 and 254+costs[42]+3 == 259, "127")
    print("verified 52 seeds, 272 trees, 93 prefix costs")


def blocks(record):
    # Minimum digit sums alone. Add the common factor cost only at the end.
    @cache
    def sums(n):
        if n == 1:
            return bytes(1)
        if n % 3:
            return bytes(x.bit_count() for x in range(n))
        a = sums(n//3)
        if n % 2:
            return bytes(a[x//3]+x%3 for x in range(n))
        b = sums(n//2)
        return bytes(min(a[x//3]+x%3, b[x//2]+(x & 1)) for x in range(n))

    totals = []
    for row, t in zip(record, [66, 76, 132, 208], strict=True):
        n = row["base"]
        costs = bytes(v+row["a"]+2*row["b"] for v in sums(n))
        check(n == 2**row["a"]*3**row["b"] and
              Counter(map(str, costs)) == row["hist"] and sum(costs) == row["sum"], n)
        check(n**10 < 2**t and 30*sum(costs) > 4*n*t, "4/3")
        totals.append(sum(costs))
    check(totals == [945, 2161, 176545, 52526047] and 2**105 < 96**16, "totals")
    density = read("density.json", "EXP-0009-mersenne-rank")
    check(sha256(costs).hexdigest() == density["vector_sha256"], "vector")
    z = F(6, 5)
    moment = sum(z**i*v for i, v in Counter(costs).items())/n
    check(moment == F(density["moment"]) == F(read("checked.json")["moment"]), "moment")
    check(n**293 > 2**6080 and n*moment**300 < z**9120 and
          4*F(15, 16)**600 < F(7, 8)**279, "tails")
    lo = (n**10000).bit_length()-1
    check(lo == 207548 and
          1430*n*(lo+1) < 10**7*sum(costs) < 1431*n*lo, "ratio")
    for u, price, digit_mass in [(2**17*3**14, 45, 7941127132545),
                                 (2**15*3**14*5, 46, 9111121836916)]:
        check(u < 2**40 and 3*(price*u+digit_mass) > 160*u, "Amano comparison")
    print("EXP-0009", totals, "moments, histograms, digest OK")


def grammar(seeds):
    # Push forward through the acyclic graph. Tuple minimization also
    # reconstructs all tied witnesses by B's canonical rule.
    g = [None]*(LAST+1)
    loose = [10**6]*(LAST+1)
    loose[1] = -1
    for k, cost in seeds.items():
        g[k] = (cost, 0, k, "")
        loose[k] = cost
    for k in range(2, LAST+1):
        loose[k] = min(loose[k], loose[k-1]+1)
        for p in (2, 3):
            if k % p == 0:
                loose[k] = min(loose[k], loose[k//p]+p-1)
        cost, count, start, code = g[k]
        check(cost == loose[k] <= binary(k), ("normalized", k))
        for p, letters in [(2, "01"), (3, "abc")]:
            for r, symbol in enumerate(letters):
                j = k*p+r
                if j > LAST:
                    break
                proposal = cost+p+r-1, count+p-2, start, code+symbol
                if g[j] is None or proposal < g[j]:
                    g[j] = proposal
    return g


def budgets(seeds):
    # With exactly b ternary steps, strip the last operation.
    # Initial seeds are allowed only at b=0.
    @cache
    def exact(k, b):
        if k < 2 or b < 0:
            return 100
        return min(seeds.get(k, 100) if not b else 100,
                   1+k%2+exact(k//2, b), 2+k%3+exact(k//3, b-1))
    return exact


def layers(seeds, arrays, scans):
    expected = read("summary.json")
    csv = sha256(b"r,k,U,V0,start0,word0,V1,start1,word1,origin\n")
    exact = [budgets(s) for s in seeds]
    for g, label in zip(arrays, ["raw_gain", "seeded_gain"]):
        for band in scans:
            cnt = Counter(str(binary(k)-g[k][0]) for k in range(band["lo"], band["hi"]+1))
            check(cnt == band[label], label)
    for r, size in CONTROL.items():
        summary = {k: Counter() for k in ("raw", "seeded", "origins", "additional_gain",
                                          "extra_witnesses")}
        budgets_used = [Counter(), Counter()]
        undecided = []
        ks = [k for k in range(2**(3*r-1), 2**(3*r)) if k.bit_count() == r]
        check(len(ks) == size == comb(3*r-1, r-1), "layer")
        for k in ks:
            top = binary(k)
            row = [r, k, 2*k+top]
            for i, label in enumerate(["raw", "seeded"]):
                v, cnt, root, word = arrays[i][k]
                row.extend([2*k+v, root, word])
                summary[label][str(top-v)] += 1
                b = next((b for b in range(7) if exact[i](k, b) < top), None)
                check((b is None) == (v == top), ("budget", k))
                budgets_used[i][b] += 1
                # Check the value as an integer, using the geometric sum and
                # no stored intermediate Mersenne expressions.
                q, leaves = root, seeds[i][root]+2*root
                value = 2**q-1
                for ch in word:
                    p, digit = (2, int(ch)) if ch in "01" else (3, "abc".index(ch))
                    value = sum(value << (q*j) for j in range(p))
                    leaves += (p-1)*(2*q+1)+3*digit
                    q = p*q+digit
                    for _ in range(digit):
                        value = 2*value+1
                check((q, value, leaves) == (k, 2**k-1, 2*k+v), ("word", k))
            raw = arrays[0][k][0]
            if v < raw:
                tag = "seed-only" if raw == top else "raw+extra"
                summary["additional_gain"][str(raw-v)] += 1
                origin = ("EXP-0002" if root < 40 else "EXP-0008")
                summary["extra_witnesses"][origin+(" mixed" if cnt else " binary")] += 1
            else:
                check(v == raw, "domination")
                tag = "unresolved" if v == top else "raw"
            if v == top:
                undecided.append(k)
            summary["origins"][tag] += 1
            csv.update((",".join(map(str, row+[tag]))+"\n").encode())
        check(dict(summary, n=size) == expected[str(r)], ("summary", r))
        if r == 3:
            check(undecided == [262, 268, 274], "S3")
        print("r", r, "unresolved", len(undecided),
              "first strict budgets 0..6", [[c[i] for i in range(7)] for c in budgets_used])
    check(csv.hexdigest() == "05aa0e56950a8ca53236b29bee671406ba7159bfd230625a7acca78dc46d8ae9",
          "reconstructed CSV")
    check([min(exact[1](131227, j) for j in range(i+1)) for i in range(7)] == [20]*6+[19],
          "six ternary steps")
    for k, gap, saving in [(1030, 0, 2), (1042, 1, 0)]:
        check(arrays[1][k][0] == binary(k) == arrays[1][k//3][0]+3-gap and
              binary(2*k+1)-arrays[1][2*k+1][0] == saving, "contexts")
    print("7382 rows and 14764 values checked", csv.hexdigest())


@cache
def digit_sum(n):
    return 0 if n == 0 else n%3 + digit_sum(n//3)


def initial(g, label):
    checked = read("checked.json")[label+"18"]
    counts = Counter()
    pool = defaultdict(int)
    for k in range(2**17, 2**18):
        if g[k][0] != binary(k):
            continue
        counts[str(k.bit_count())] += 1
        # Cost penalty of the *whole* path back from quotient i,
        # including i ternary digits, relative to the binary top.
        d = tuple(g[k//3**i][0]+2*i+digit_sum(k % 3**i)-binary(k) for i in range(1, 9))
        check(tuple(sorted(d)) == d and d[0] >= 0, "monotone penalties")
        pool[k % 3**8, d] += 2**(18-k.bit_count())
    check(counts == checked["by_weight"] and sum(counts.values()) == checked["total"] and
          F(sum(pool.values()), 3**17) == F(checked["mass"]), "prefix counts")
    return pool


@cache
def changes(r, depth, bit):
    # Stored r gives every low ternary subword. Use digit sums before/after
    # a binary append and do not propagate gaps or savings between levels.
    k = 2*r+bit
    return tuple(((k//3**i) & 1)-bit + digit_sum(k % 3**i)-digit_sum(r % 3**i)
                 for i in range(1, depth+1))


def move(r, penalties, bit):
    n = len(penalties)
    shift = changes(r, n, bit)
    # From level i one may use any j >= i before climbing back up.
    best = [a+b for a, b in zip(penalties, shift)]
    if min(best) < 0:
        return None
    for i in range(n-2, -1, -1):
        if best[i+1] < best[i]:
            best[i] = best[i+1]
    return (2*r+bit) % 3**n, tuple(best)


def project(pool, denom):
    total = sum(pool.values())
    for i in range(8, 1, -1):
        drop = [key for key, w in pool.items() if len(key[1]) == i and 2000000*w < denom]
        for r, d in drop:
            pool[r % 3**(i-1), d[:-1]] += pool.pop((r, d))
    check(sum(pool.values()) == total, "projection mass")


def harmonic(pool, denom):
    gaps = Counter()
    for (_, d), w in pool.items():
        gaps[d[0]] += w
    power = max(gaps)+1
    lost = sum(w << (power-i-1) for i, w in gaps.items())
    return {str(k): v for k, v in gaps.items()}, F((sum(gaps.values()) << power)-lost,
                                                   denom << power)


def transfer(arrays):
    data = read("projection.json")
    check([data[k] for k in ("width", "depth", "steps", "scale")] == [18, 8, 120, 2000000],
          "parameters")
    for g, label, name in zip(arrays, ["raw", "seeded"], ["primary", "archived"]):
        pool = initial(g, label)
        hist, risk = harmonic(pool, 3**17)
        row = data["one_level"][name]
        check(hist == row["by_gap"] and risk == F(row["one_gap_limit"]), name)
    peak, transitions = 0, 0
    check(len(data["trace"]) == 13, "trace length")
    for t in range(121):
        denom = 3**(17+t)
        project(pool, denom)
        peak = max(peak, len(pool))
        if t % 10 == 0:
            mass = sum(pool.values())
            risk = harmonic(pool, denom)[1]
            check(dict(step=t, denominator=denom, states=len(pool), remaining=mass,
                       harmonic=str(risk)) == data["trace"][t//10], ("trace", t))
        if t == 120:
            break
        nxt = defaultdict(int)
        eliminated = 0
        transitions += 2*len(pool)
        for (r, d), w in pool.items():
            for bit, weight in [(0, 2*w), (1, w)]:
                state = move(r, d, bit)
                if state is None:
                    eliminated += weight
                else:
                    nxt[state] += weight
        check(eliminated+sum(nxt.values()) == 3*sum(pool.values()), ("branches", t))
        pool = nxt
    check(peak == data["peak_after_projection"] == 52376 and transitions == 2479710, "counts")
    p = F(mass, denom)
    # Direct hypergeometric/Bernoulli probabilities, then an independent
    # consecutive-ratio product. Also scan the first feasible threshold.
    ratios = [F(comb(2862, 1000-j)*3**137, comb(2999, 999)*2**(138-j))
              for j in range(1, 139)]
    check(ratios.index(max(ratios)) == 45 and ratios.count(max(ratios)) == 1, "mode")
    check(max(ratios) == F(data["ratio_at_1000"]), "ratio")
    check(p == F(data["product_mass"]) < F(39, 1000) and
          p*max(ratios) == F(data["bound_at_1000"]) < F(1, 25), "finite bound")
    check(risk < F(38715, 10**6), "infinite bound")

    def step(x):
        return F(9*x*(2*x-1), 2*(3*x-1)*(3*x-2))

    ratio = F(1)
    for x in range(955, 1001):
        ratio *= step(x)
    check(ratio == max(ratios), "product")
    r = 1000
    while r > 46 and p*ratio < F(1, 25):
        ratio *= step(r-46)/step(r)
        r -= 1
    check(p*ratio >= F(1, 25) > p*ratio*step(r+1)/step(r-45), "threshold")
    bounds = [p*ratio, p*ratio*step(r+1)/step(r-45), p*max(ratios)]
    floors = [int(x*10**12) for x in bounds]
    check(r == 882 and floors == [40000422896, 39999177210, 39871248937], "bounds")
    print("scaled floors at 882, 883, 1000", floors)
    print("projection", transitions, peak, "remaining", mass)
    print("risk", risk, "first r for this bound", r+1)


def main():
    c = seeds()
    trees(c)
    ref = read("structures.json", "EXP-0009-mersenne-rank")
    blocks(ref["blocks"]["data"])
    modes = [{2: -1, 3: 0}, c]
    arrays = [grammar(s) for s in modes]
    layers(modes, arrays, ref["exponent"]["data"]["scans"])
    transfer(arrays)


if __name__ == "__main__":
    start, cpu = time.monotonic(), time.process_time()
    main()
    print("wall_s %.4f cpu_s %.4f maxrss_Linux_KiB %d" %
          (time.monotonic()-start, time.process_time()-cpu,
           resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))

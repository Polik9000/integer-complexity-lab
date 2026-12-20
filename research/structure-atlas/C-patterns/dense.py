"""Complete tight root graph, with endpoints censored by phase."""

import collections as co
import json
import sqlite3
import sys
from math import gcd, isqrt

from affine import cases, make
from common import DISC, W, gate, need, weight


def load(nmax):
    gate("1m")
    with (W / "1m/cost.bin").open("rb") as f:
        c = f.read(nmax + 1)
    con = sqlite3.connect((W / "1m/atlas.sqlite").as_uri() + "?mode=ro&immutable=1", uri=True)
    con.execute("PRAGMA query_only=ON")
    where = " WHERE CAST(n AS INTEGER)<=?"
    fields = "n,op,a"
    roots = [([], []) for _ in range(nmax + 1)]
    for key, op, x in con.execute("SELECT " + fields + " FROM root_splits" + where, (nmax,)):
        roots[int(key)][op == "*"].append(int(x))
    for adds, muls in roots:
        adds.sort()
        muls.sort()
    data = [(0,) * 7] * (nmax + 1)
    for row in con.execute(
        "SELECT n,omega_total,p_min,v2,v3,sum2,sum3,len3 FROM features" + where, (nmax,)
    ):
        data[int(row[0])] = (row[1], int(row[2] or 1), *row[3:])
    con.close()
    return c, roots, data


def analyze(test):
    lo, hi = (DISC + 1, 1_000_000) if test else (2, DISC)
    c, roots, data = load(hi)
    counts, first, groups, hist = co.Counter(), {}, co.defaultdict(co.Counter), co.Counter()
    records = {}
    seen = co.Counter()

    def event(tag, n, applies, value):
        if applies:
            seen[tag] += 1
            if value:
                counts[tag] += 1
                first.setdefault(tag, [n, c[n], *roots[n]])

    def high(tag, n, x):
        if tag not in records or x > records[tag][0]:
            records[tag] = [x, n]

    # Max number of consecutive additions or products down a single path
    # and extremal lengths of complete multiplicative decompositions.
    htadd = bytearray(hi + 1)
    htmul = bytearray(hi + 1)
    short, long = bytearray(hi + 1), bytearray(hi + 1)
    for n in range(2, hi + 1):
        a, m = roots[n]
        need(a or m, n)
        if a:
            htadd[n] = 1 + max(max(htadd[x], htadd[n - x]) for x in a)
        if m:
            htmul[n] = 1 + max(max(htmul[x], htmul[n // x]) for x in m)
            short[n] = min(short[x] + short[n // x] for x in m)
            long[n] = max(long[x] + long[n // x] for x in m)
        else:
            short[n] = long[n] = 1
        if n < lo:
            continue
        omega, p, *_ = data[n]
        cat = "both" if a and m else "add" if a else "mul"
        forced = int(a == [1] and not m)
        # Exact bins delta < 1, [1,3), [3,5), >=5
        level = sum(3 ** c[n] >= (n**3) * 3**j for j in (1, 3, 5))
        for key in (
            "all",
            "prime" if omega == 1 else "composite",
            "def" + str(level),
            "p" + ("2" if p == 2 else "3" if p == 3 else "5-7" if p <= 7 else ">7"),
            "Omega" + str(min(omega, 4)),
            "size2^" + str(n.bit_length() - 1),
        ):
            groups[key].update({"N": 1, cat: 1, "possible": int(1 in a), "forced": forced})
        for label, h in [
            ("total", len(a) + len(m)),
            ("adds", len(a)),
            ("muls", len(m)),
            ("height+", htadd[n]),
            ("height*", htmul[n]),
            ("lengthSpread", long[n] - short[n]),
            ("leastPrime", p if omega > 1 and not m else 0),
        ]:
            high(label, n, h)
        for tag, b in (("+", a), ("*", m)):
            hist[tag + str(len(b))] += 1
            for x in b:
                name = "roots" + tag
                groups[name].update(
                    {
                        "N": 1,
                        "<=3": int(x <= 3),
                        ">100": int(x > 100),
                        "symmetric": int((x + x if tag == "+" else x * x) == n),
                        "cheap": int(3 ** c[x] < 3 * x**3),
                        "power3": int(3 ** c[x] == x**3),
                    }
                )
                high("operand" + tag, n, x)
        event("threeSteps", n, n > 3, c[n] == c[n - 3] + 3)
        event("leastOver3", n, a, min(a, default=0) > 3)
        event("nonUnit", n, a, 1 not in a)
        event("lengthSpread", n, m, short[n] != long[n])
        event("primeMiss", n, m, p not in m)
        if len(m) >= 2:
            S = {1, n, *m, *(n // x for x in m)}
            bad = any(gcd(x, y) not in S for x in S for y in S)
            event("gcdHole", n, True, bad)
            event("gcdHoleSolid", n, not a, bad)
            event("holeWithEqualLengths", n, short[n] == long[n], bad)
            event("holeWithSpread", n, short[n] != long[n], bad)
        if n % 3 == 0 and n >= 6:
            u = n // 3
            factors = roots[u][1]
            fresh = all(c[3 * d] == c[d] + 3 for x in factors for d in (x, u // x))
            event("freshTriple", u, factors and c[n] < c[u] + 3, fresh)
            event("freshSolid", u, factors and not roots[u][0] and c[n] < c[u] + 3, fresh)
        u = isqrt(n)
        if u * u == n:
            event("solidSquare", u, not a and not roots[u][0], c[n] < 2 * c[u])
        j = (n - 1).bit_length() - 1
        if n == 2**j + 1:
            ok = {2**b + 1 for b in range(1, j) if j % b == 0}
            event("binaryProduct", n, m, any(x not in ok and n // x not in ok for x in m))
        if n >= 11 and weight(n - 2) == 1:
            event("ternaryTwo", n, True, bool(m) or a != [1, 2])
    return (
        {
            "interval": [lo, hi],
            "groups": groups,
            "hist": hist,
            "records": records,
            "events": {t: [counts[t], seen[t], first.get(t)] for t in seen},
        },
        c,
        roots,
    )


def panel(lo, hi, c, roots):
    # For 1 the stable value is zero. Only divisors in the listed set occur.
    dp = make(c, [0, 0, *c[2:74]])
    rows = co.defaultdict(co.Counter)
    worst = {}
    for a, b, k, n in cases(hi):
        if n < lo:
            continue
        price, labels = dp(a, b)
        adds, muls = roots[n]
        actual = tuple(sorted([("+", x) for x in adds] + [("*", x) for x in muls]))
        for tag in ("all", f"a{a}", f"k{k}", f"s{weight(b)}", "small" if b <= 8 else "larger"):
            rows[tag].update(
                {
                    "N": 1,
                    "price": int(c[n] == 3 * k + price),
                    "exact": int((price, labels) == (c[n] - 3 * k, actual)),
                    "over": int(c[n] > 3 * k + price),
                }
            )
            if actual != labels or c[n] != 3 * k + price:
                v = [n, a, b, k, price, labels, c[n] - 3 * k, actual]
                if tag not in worst or n < worst[tag][0]:
                    worst[tag] = v
    return {"rows": rows, "first": worst}


if __name__ == "__main__":
    phase = sys.argv[1]
    need(phase in ("train", "test"), phase)
    out, costs, roots = analyze(phase == "test")
    out["panel"] = panel(*out["interval"], costs, roots)
    print(json.dumps(out, sort_keys=True, indent=1))

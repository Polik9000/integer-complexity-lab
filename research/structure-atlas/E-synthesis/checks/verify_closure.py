"""Recompute costs, all unordered cuts and closure statistics. No Atlas inputs required."""
import argparse
import csv
import hashlib
import itertools
import json
import math
from pathlib import Path
import sqlite3

LIMIT = 1_000_000
COST_SHA = "8b01d94156e7ffb802e42b058e449a2b2126b2cf4285fa144f7b123738036f58"
DB_SHA = "ef94b0d92bb12d2f9a7462a3dbd12327f86c44b018fb8f01f6036d9671be8950"


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def rebuild(limit):
    """Yield n, price, sorted smaller summands and factors, min/max factor lengths."""
    cost = bytearray(limit + 1)
    cost[1] = 1
    short, long = bytearray(limit + 1), bytearray(limit + 1)
    divisors = [[] for _ in range(limit + 1)]
    for x in range(2, math.isqrt(limit) + 1):
        for n in range(x*x, limit + 1, x):
            divisors[n].append(x)
    powers = [3**i for i in range(2 + 3*limit.bit_length())]
    for n in range(2, limit + 1):
        best = cost[n-1] + 1
        products = []
        for x in divisors[n]:
            price = cost[x] + cost[n//x]
            if price < best:
                best, products = price, []
            if price == best:
                products.append(x)
        sums = []
        for x in range(1, n//2 + 1):
            # For a competitive sum, (xy)^3 <= 3^(C(x)+C(y)) <= 3^best.
            # x(n-x) increases up to n/2. Keep equality. No pruning through 4096.
            if n > 4096 and (x*(n-x))**3 > powers[best]:
                break
            price = cost[x] + cost[n-x]
            if price < best:
                best, products, sums = price, [], []
            if price == best:
                sums.append(x)
        check(sums or products, n)
        cost[n] = best
        if products:
            short[n] = min(short[x] + short[n//x] for x in products)
            long[n] = max(long[x] + long[n//x] for x in products)
        else:
            short[n] = long[n] = 1
        yield n, best, sums, products, short[n], long[n]


def holes(n, products):
    ds = {1, n, *products, *(n//x for x in products)}
    # Test the two properties separately, including complementary divisors.
    g = any(math.gcd(x, y) not in ds for x, y in itertools.combinations(ds, 2))
    l = any(math.lcm(x, y) not in ds for x, y in itertools.combinations(ds, 2))
    check(g == l, ("duality", n))
    if len(products) == 1:
        x = products[0]
        check(g == (math.gcd(x, n//x) not in (1, x)), ("criterion", n))
    return g


def audit_db(path, c, total):
    with path.open("rb") as f:
        check(hashlib.file_digest(f, "sha256").hexdigest() == DB_SHA, "database")
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    # Pinned schema primary key and canonical decimal forms guarantee uniqueness.
    seen = 0
    for ns, op, xs, ys, cx, cy in db.execute("SELECT n,op,a,b,ca,cb FROM root_splits"):
        n, x, y = int(ns), int(xs), int(ys)
        check((ns, xs, ys) == (str(n), str(x), str(y)), ("key", ns))
        check(1 <= x <= y and ((op == "+" and n == x+y) or
              (op == "*" and x > 1 and n == x*y)), ("root", n, op, x, y))
        check((c[x], c[y], c[n]) == (cx, cy, cx+cy), ("cost", n, x, y))
        seen += 1
    db.close()
    check(seen == total, "completeness")


def scan(out, db=None, patched=None):
    panels = {p: {} for p in ("train", "test")}
    c = bytearray([0, 1])
    add = mul = 0
    out.mkdir(parents=True, exist_ok=True)
    with (out / "single.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["n", "C", "x", "y", "missing_gcd", "missing_lcm", "solid"])
        for n, price, a, m, low, high in rebuild(LIMIT):
            c.append(price)
            add += len(a)
            mul += len(m)
            bad = holes(n, m)
            stats = panels["train" if n <= 200_000 else "test"]
            category = ["Zero", "Single", "Multiple"][min(len(m), 2)]
            if bad and category == "Single":
                x = m[0]
                y = n//x
                writer.writerow([n, price, x, y, math.gcd(x, y), math.lcm(x, y), int(not a)])
            for suffix in ("All", category):
                tags = ["gcdHole", "holeWithSpread" if low != high else "holeWithEqualLengths"]
                if not a:
                    tags.append("gcdHoleSolid")
                for tag in tags:
                    key = tag + ("" if suffix == "Multiple" else suffix)
                    record = stats.setdefault(key, [0, 0, None])
                    record[1] += 1
                    if bad:
                        record[0] += 1
                        if record[2] is None:
                            record[2] = [n, price, a, m]
    check(hashlib.sha256(c).hexdigest() == COST_SHA, "million cost vector")
    check((add, mul) == (411198, 3864022), "root counts")
    for p, expected in zip(("train", "test"), ((183, 12204, 12387), (930, 65362, 66292))):
        stats = panels[p]
        check(tuple(stats["gcdHole" + tag][0] for tag in ("Single", "", "All")) == expected, p)
        if patched:
            events = json.loads((patched / f"dense-{p}.json").read_text())["events"]
            check({k: v for k, v in events.items() if k.startswith(("gcdHole", "holeWith"))}
                  == stats, ("panel", p))
    if db:
        audit_db(db, c, add + mul)
    (out / "closure.json").write_text(json.dumps(panels, sort_keys=True, indent=1) + "\n")
    print("411198 sums, 3864022 products, 78679 failures including 1113 single cuts")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--db", type=Path, help="closed, pinned Atlas A 1m/atlas.sqlite")
    parser.add_argument("--patched", type=Path, help="patched C data directory")
    args = parser.parse_args()
    scan(args.out, args.db, args.patched)

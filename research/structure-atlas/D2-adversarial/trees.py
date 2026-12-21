"""Independent leaf-budget enumeration and necessary conditions from BLIND.md."""
import csv
from pathlib import Path
import sqlite3
import sys


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def by_leaves(limit, increments=False):
    """Combine layers of optimal children. No cost array, digits or pruning input."""
    values = [[], [1]]
    costs = [0, 1] + [0] * (limit - 1)
    roots = [set() for _ in costs]
    left = limit - 1
    while left:
        k = len(values)
        layer = []
        for i in range(1, k // 2 + 1):
            for x in values[i]:
                for y in values[k-i]:
                    if 2*i == k and y < x:
                        continue
                    a, b = sorted((x, y))
                    for op, z in (("+", a+b), ("*", a*b)):
                        if z > limit or (costs[z] and costs[z] != k):
                            continue
                        if op == "+" and increments and a != 1:
                            continue
                        if not costs[z]:
                            costs[z] = k
                            layer.append(z)
                            left -= 1
                        roots[z].add((op, a, b))
        values.append(layer)
        require(k <= limit, "no complete layers")
    return costs, roots


def read_prices(root, overlay, wide):
    def index(path):
        with path.open() as stream:
            rows = list(csv.DictReader(stream))
        keys = [r["n"] for r in rows]
        require(len(set(keys)) == len(keys) == 739, "sparse keys")
        require(all(int(n) > 0 and n == str(int(n)) for n in keys), "decimal")
        return {r["n"]: r for r in rows}

    a, b = index(root / "sparse.csv"), index(overlay / "sparse-status.csv")
    require(a.keys() == b.keys(), "key mismatch")
    price = {}
    for key in a:
        val = b[key]["independent_exact"]
        if not val:
            continue
        require(val == a[key]["c_exact"], key)
        x = int(key)
        price[x] = int(val)
        if x < len(wide):
            require(wide[x] == price[x], x)
    require(len(price) == 606, "admitted subset")
    pairs = [x for x in price if 3*x in price]
    require(all(price[3*x] <= price[x]+3 for x in pairs), "tripling")
    print("sparse admitted, pairs, strict", len(price), len(pairs),
          sum(price[3*x] < price[x]+3 for x in pairs))


def check_roots(work, small, roots):
    top = 1_000_000
    c = (work / "1m/cost.bin").read_bytes()
    require(list(c[:len(small)]) == small, "independent price disagreement")
    db = sqlite3.connect((work / "1m/atlas.sqlite").as_uri()+"?mode=ro&immutable=1", uri=True)
    require(db.execute("SELECT COUNT(*) FROM numbers WHERE evidence_id='dp' "
                       "AND root_scope IN ('ALL','LEAF')").fetchone()[0] == top, "scope")
    seen = [set() for _ in small]
    count = prod = backwards = forwards = both_sum = mixed = symmetric = 0
    for n, op, a, b in db.execute("SELECT CAST(n AS INTEGER),op,CAST(a AS INTEGER),"
                                 "CAST(b AS INTEGER) FROM root_splits"):
        count += 1
        require(c[n] == c[a]+c[b], n)
        if n < len(small):
            seen[n].add((op, a, b))
        symmetric += a == b
        if op == "+":
            if n % 3 == 0 and a % 3:
                mixed += 1
            u, v, w, h = a, b, n, 0
            while u % 3 == v % 3 == 0:
                u, v, w, h = u//3, v//3, w//3, h+1
                require(c[w]+3*h-c[n] <= c[u]+c[v]+3*h-c[a]-c[b], n)
                both_sum += 1
            continue
        prod += 1
        # Every allocation of factors of 3 out of the product.
        u, m = a, n
        while True:
            v, w = b, m
            while True:
                if w != n:
                    require(c[w] <= c[u]+c[v], (n, a, b, u, v))
                    backwards += 1
                if v % 3:
                    break
                v, w = v//3, w//3
            if u % 3:
                break
            u, m = u//3, m//3
        # Every allocation into the product with the result still in the dense run.
        u, m = a, n
        while m <= top:
            v, w = b, m
            while w <= top:
                if w != n:
                    require(c[w] <= c[u]+c[v], (n, a, b, u, v))
                    forwards += 1
                v, w = 3*v, 3*w
            u, m = 3*u, 3*m
    db.close()
    require(count == 4275220 and seen == roots, "root coverage")
    print("dense roots, products, symmetric", count, prod, symmetric)
    print("product allocations backward, forward", backwards, forwards)
    print("sum allocations divisible, mixed mod 3 roots", both_sum, mixed)


def main():
    a, b, work = map(lambda x: Path(x).resolve(), sys.argv[1:])
    c, roots = by_leaves(4096)
    inc, _ = by_leaves(4096, increments=True)
    require(all(x <= y for x, y in zip(c, inc)), "grammar inclusion")
    print("leaf layers through, roots, restricted cost gaps", len(c)-1,
          sum(map(len, roots)), sum(x < y for x, y in zip(c, inc)))
    check_roots(work, c, roots)
    wide = (work / "400m/cost.bin").read_bytes()
    require(wide[:1_000_001] == (work / "1m/cost.bin").read_bytes(), "prefix")
    read_prices(a, b, wide)
    for n in [79, 107, 683, 4721323]:
        print("n, costs at 1x 3x 9x", n, wide[n], wide[3*n], wide[9*n])
    require((wide[4721323], wide[14163969]) == (50, 49), "unstable remainder")


if __name__ == "__main__":
    main()

"""Atlas III D. Finite certificates for exact doubling profiles.

Input pairs (base multiplier, first block). The proof checks the entire
list. No heuristic search or data table is needed for verification.
"""
import csv
import sys
from functools import lru_cache

GUARDS = {
    5: [(1, 26380)],
    8: [(1, w) for w in (
        35086151, 3910765, 146696, 2462809, 1455823, 1340741,
        1973972, 1006597, 3908252, 3733618, 772147, 179903, 20015)],
    9: [(1, w) for w in (
        305679911, 97824917, 5939947, 33700781, 14795221, 2178335,
        8201332, 5710906, 64345, 26978, 9059347, 11017, 416099, 54811,
        238417, 111844, 1489, 332, 521, 223811, 126611, 70073)],
    10: [
        (32,35305771439), (1,76733176124), (1,7136194205), (1,108114235733),
        (1,9527910841), (1,88220912), (1,2798074045), (1,16871167),
        (1,36860769899), (1,1082851), (1,87767150), (1,1220086225),
        (1,289045591), (2,2221), (1,1082638), (1,106111799), (1,135683432),
        (1,7102853542), (2,264676), (16,56352791), (1,19604851), (1,1612765),
        (1,3192733), (16,80552), (4,185008), (1,9269), (1,98716), (1,2221),
        (16,744671), (1,2377), (1,434033), (8,355), (2,256),
        (5,31), (5,1786), (5,19717), (5,20471)],
}
EXCEPTIONS = {(3,7), (2,3,7), (3,8), (3,7,8)}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def s(n):
    total = 0
    while n:
        n, digit = divmod(n, 3)
        total += digit
    return total


@lru_cache(maxsize=60000)
def mixed(n, ratio):
    """Minimum digit sum, remaining nonternary bases have product ratio."""
    if ratio == 1:
        return s(n)
    if n == 0:
        return 0
    best = n % 3 + mixed(n // 3, ratio)
    for p in (2,5):
        if ratio % p == 0:
            best = min(best, n % p + mixed(n // p, ratio // p))
    return best


def divisors(n):
    d = [1]
    for p in (2,5):
        base = d.copy()
        q = 1
        while n % p == 0:
            n //= p
            q *= p
            d.extend(x*q for x in base)
    require(n == 1, "unexpected prime")
    return sorted(d)


def grid(n, ratio):
    """Forward path costs, indexed by product of consumed nonternary bases."""
    div = divisors(ratio)
    row = {d: 10**9 for d in div}
    row[1] = 0
    while True:
        for d in div:
            for p in (2,5):
                if d*p in row:
                    row[d*p] = min(row[d*p], row[d] + (n//d) % p)
        if not n:
            return row[ratio]
        row = {d: v + (n//d) % 3 for d, v in row.items()}
        n //= 3


def price(v):
    require(v > 0 and not v % 25 == 0, "unsupported multiplier")
    f = int(v % 5 == 0)
    u = v // (5**f)
    h = u.bit_length()-1
    require(1 << h == u and h <= (10 if f else 15), "outside the proof range")
    return 2*h + 5*f


def matrix(top, w):
    require(w > 0, "positive block required")
    price(top)
    g = {}
    for a in divisors(top):
        g[a] = {}
        for d in divisors(a):
            ratio = a//d
            v = mixed(w*a, ratio)
            require(v == grid(w*a, ratio), "mixed digit algorithms disagree")
            g[a][d] = price(ratio) + v - s(w)
    return g


def columns(g):
    """Strict columns and distances (5), checked again by a fixed matrix power."""
    for u in g:
        cone = [a for a in g if u in g[a]]
        diag = g[u][u]
        if any(g[a][a] <= diag for a in cone if a != u):
            continue
        dist = {u: 0}
        for a in cone[1:]:
            dist[a] = min(g[a][v]-diag+dist[v] for v in dist if v in g[a])
        other = {u: 0}
        for _ in range(len(cone)):
            other = {a: min(g[a][v]+other[v] for v in other if v in g[a])
                     for a in cone}
        require(all(other[a]-len(cone)*diag == dist[a] for a in cone),
                "chain and matrix power disagree")
        yield u, dist


def calibration(h, base, w):
    """All candidate intercept corrections at each possible start step."""
    cols = dict(columns(matrix(base << h,w)))
    options = []
    for i in range(h+1):
        choices = {}
        for u, col in cols.items():
            if (i == 0 and u != 1) or (i and u % 2):
                continue
            if (base << i) not in col or (i and (base << (i-1)) in col):
                continue
            choices[u] = [2*(j-i)+col[base << i]-col[base << j]
                          for j in range(i,h+1)]
        options.append(choices)
    return options


def select(options, support):
    """One admissible target state per strict saving plus the baseline."""
    picked = []
    for i in (0, *support):
        for u, row in options[i].items():
            if all(loss <= sum(i<j<=i+k for j in support)
                   for k, loss in enumerate(row)):
                picked.append(u)
                break
        else:
            return None
    return picked


def cover(h, guards):
    data = [(base,w,calibration(h,base,w)) for base,w in guards]
    for mask in range(1 << h):
        support = tuple(i+1 for i in range(h) if mask >> i & 1)
        for base,w,opts in data:
            states = select(opts,support)
            if states:
                yield support, (base,w,states)
                break
        else:
            yield support, None


def main():
    out = csv.writer(sys.stdout, lineterminator="\n")
    out.writerow(["steps","support_in_time_order","base","w","states"])
    for h, guards in GUARDS.items():
        missing = set()
        for support, result in cover(h,guards):
            bits = "".join(str(int(i in support)) for i in range(1,h+1))
            if result is None:
                missing.add(support)
                out.writerow([h,bits,"","","excluded"])
            else:
                base,w,states = result
                out.writerow([h,bits,base,w," ".join(map(str,states))])
        require(missing == (EXCEPTIONS if h == 9 else set()), str((h,missing)))


if __name__ == "__main__":
    main()

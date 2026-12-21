"""Reverse paths for A, tied roots, and the competing quotients in E (4)."""
from collections import Counter
from math import gcd, isqrt
from pathlib import Path
import sqlite3
import sys
import numpy as np
from trees import require, by_leaves


def digit_sum(n):
    w = 0
    while n:
        n, r = divmod(n, 3)
        w += r
    return w


def quotient_test(a, t, S):
    """True excludes all y != 3**u for a cheap full label. No search cutoff."""
    require(a % 3 and 0 < t < a and S >= 1, (a, t, S))
    if a**3 <= 3**(S-1):
        return False
    power = 1
    while True:
        y, w = divmod((a+t)*power, a)
        require(w > 0, (a, t))
        weight = digit_sum(y)
        if weight >= S:
            return True
        if y != power and w**3 <= 3**(S-weight):
            return False
        power *= 3


def reverse(C, st, cap):
    # Source (a,0) for each coefficient. Push outgoing edges in (a,b) order.
    # A pure power traverses the same chain as repeated multiplication by 3.
    score = {}
    for a in sorted(st):
        v = np.full(cap+1, 10**6, dtype=np.int32)
        v[0] = st[a]
        for u in range(2, a+1):
            if a % u or u % 3 == 0:
                continue
            d, r = u, 0
            while d <= cap:
                to = v[d::d]
                np.minimum(to, score[a//u][1:1+len(to)] + int(C[d]) - 3*r, out=to)
                d, r = 3*d, r+1
        for b in range(cap):
            if 0 < 3*b <= cap:
                v[3*b] = min(v[3*b], v[b])
            to = v[b+1:]
            np.minimum(to, C[1:len(to)+1] + v[b], out=to)
        score[a] = v
    return score


def roots(C, table, a, b):
    # Recover all first labels, including composite pure powers.
    items = [("+", x, int(C[x]+table[a][b-x])) for x in range(1, b+1)]
    for d in range(2, b+1):
        if b % d:
            continue
        u, r = d, 0
        while u % 3 == 0:
            u, r = u//3, r+1
        if a % u == 0:
            items.append(("*", d, int(C[d]-3*r+table[a//u][b//d])))
    require(min(s for _, _, s in items) == table[a][b], (a, b))
    return {(op, x) for op, x, s in items if s == table[a][b]}


def actual_roots(C, table, work):
    db = sqlite3.connect((work / "1m/atlas.sqlite").as_uri()+"?mode=ro&immutable=1", uri=True)
    stats = Counter()
    failures = []
    for a in sorted(table):
        for b in range(1, 33):
            labels = roots(C, table, a, b)
            n, k = a*3+b, 1
            prev = False
            while n <= 10**6:
                if n > 2*b:
                    actual = {(op, int(x)) for op, x in db.execute(
                        "SELECT op,a FROM root_splits WHERE n=?", (str(n),))}
                    price = C[n] == 3*k+int(table[a][b])
                    match = price and labels == actual
                    stats["checked"] += 1
                    stats["price"] += int(price)
                    stats["both"] += int(match)
                    if prev and not match:
                        stats["relapses"] += 1
                        failures.append((n, a, b, k, int(C[n]), 3*k+int(table[a][b]),
                                         sorted(labels), sorted(actual)))
                    prev = match
                n, k = (n-b)*3+b, k+1
    db.close()
    print("A early trials", dict(stats))
    print("least n losing joint match after joint match", min(failures))


def attack(C, st, table, cap):
    def margin(a):
        return min((st[d]+st[a//d]-st[a] for d in range(2, isqrt(a)+1)
                    if a % d == 0), default=float("inf"))

    counts = Counter()
    witnesses = {}
    for a, costs in table.items():
        gamma = margin(a)
        for t in range(2, min(107, a)):
            if (a+t) % 3 or a % 3 == 0:
                continue
            h = 1
            while (a+t) % (3**h) == 0:
                b = (a+t)//3**h
                S = digit_sum(b)
                separate = gamma > S
                cert = quotient_test(a, t, S)
                j, x = 0, b
                record = 10**6
                while x <= cap:
                    if j >= h:
                        record = min(record, int(C[a*3**(j-h)]))
                    pred = min(st[a]+S, 1+int(C[t])+record)
                    got = int(costs[x])
                    require(got <= pred, ("upper construction", a, t, h, j))
                    counts["trials"] += 1
                    if separate and cert:
                        require(got == pred, ("certified discrepancy", a, t, h, j))
                        counts["certified"] += 1
                        counts["certified_strict_below_cap_score"] += int(pred < st[a]+S)
                        counts["certified_shared_factor"] += int(gcd(a, t) > 1)
                    if got != pred:
                        key = ("margin" if separate else "no_margin",
                               "quotient" if cert else "unresolved")
                        counts[str(key)] += 1
                        witnesses.setdefault(key, (a, t, h, b, j, pred, got,
                                                   sorted(roots(C, table, a, x))))
                    j, x = j+1, x*3
                h += 1
    print("E trials", dict(counts))
    for key in sorted(witnesses):
        print("first mismatch", key, witnesses[key])
    for a, t in [(79, 53), (683, 4)]:
        b = (a+t)//3
        vals = [int(table[a][b*3**j]) for j in range(3)]
        print("a t b S certified F[0:3]", a, t, b, digit_sum(b),
              quotient_test(a, t, digit_sum(b)), vals)
        if a == 683:
            require(quotient_test(a, t, 7) and vals == [27]*3, "ordinary record")
            normalized_variant = min(st[a]+7, 1+int(C[t])+min(int(C[a]), int(C[3*a])-3))
            require(normalized_variant == 25, "negative control")
        else:
            require(vals == [20, 20, 18], "small coefficient")


def main():
    work = Path(sys.argv[1]).resolve()
    cap = 4096
    wide = (work / "400m/cost.bin").read_bytes()
    costs, _ = by_leaves(cap)
    C = np.array(costs, dtype=np.int32)
    require(costs == list(wide[:cap+1]), "local DP")
    # Altman Thm 8.2 and proof for 321 and 2049. Never extrapolate a flat prefix.
    st = {1: 0, **{a: costs[a] for a in range(2, 107)},
          107: costs[321]-3, 683: costs[2049]-3}
    table = reverse(C, st, cap)
    weights = np.array([digit_sum(i) for i in range(cap+1)])
    for a, values in table.items():
        require(np.all((values >= st[a]) & (values <= st[a]+weights)), a)
        require(np.all(values[3::3] <= values[1:1+cap//3]), a)
        if a == 1 or (a > 3 and all(a % i for i in range(2, isqrt(a)+1))):
            end = cap+1 if a == 1 else a
            require(np.all(values[:end] == st[a]+weights[:end]), a)
    print("offsets incl zero, certified base coefficients", len(table)*(cap+1), len(st))
    actual_roots(wide, table, work)
    attack(C, st, table, cap)


if __name__ == "__main__":
    main()

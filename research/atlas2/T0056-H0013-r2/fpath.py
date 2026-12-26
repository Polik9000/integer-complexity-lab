"""T0056: exact path cost F(a, b) (Path grammar of lean/.../Atlas/Affine.lean, manuscript recurrence (10)).

  stop : (c, 0, C_*(c))
  plus : (c, y, z) -> (c, x + y, C(x) + z)                       x >= 1
  times: (c, y, z), y > 0 -> (u c, 3^r u y, L_r(u) + z)            3 does not divide u, 3^r u > 1

F(a, b) = min { z : Path a b z }.  Top-down: F(c, y) = min( [y = 0] C_*(c),
  min_x C(x) + F(c, y - x),  min_{u | c, 3^r u | y} L_r(u) + F(c/u, y / (3^r u)) ).
Plus amounts are restricted to C(x) <= budget; with budget >= F(a, b) - C_*(a) the value F(a, b) is exact, because every
path costs at least C_*(a) + (sum of its plus costs) (C_* is subadditive under products and L_r(u) >= C_*(u)).
Needs the exact table cost.bin (ICL_COST_BIN).  C_*(c) = min_{j <= 7} L_j(c), exact for c < 217697 (R-0337: the least
n with K(n) = 8 is 217697) as long as 3^7 c is inside the table.
"""
import mmap, os, sys
from functools import lru_cache

_f = open(os.environ.get('ICL_COST_BIN', 'cost.bin'), 'rb')
TAB = mmap.mmap(_f.fileno(), 0, access=mmap.ACCESS_READ)
NT = len(TAB) - 1


def C(n):
    return TAB[n]


def L(r, u):
    return TAB[3 ** r * u] - 3 * r


def cstar(c):
    assert c < 217697 and 3 ** 7 * c <= NT, c
    return min(L(j, c) for j in range(8))


def s3(n):
    s = 0
    while n:
        s += n % 3
        n //= 3
    return s


def divisors(n):
    ds = [d for d in range(1, int(n ** 0.5) + 1) if n % d == 0]
    return sorted(set(ds + [n // d for d in ds]))


def F(a, b, budget=None):
    """exact F(a, b) (budget defaults to s(b), which is >= F - C_*(a) by the Horner path).  Bottom-up: heads c | a in
    increasing order, offsets y = 0..b."""
    if budget is None:
        budget = s3(b)
    INF = 10 ** 9
    xs = [x for x in range(1, b + 1) if C(x) <= budget]
    heads = divisors(a)
    tab = {}
    for c in heads:
        g = [INF] * (b + 1)
        g[0] = cstar(c)
        # times steps into head c come from head c // u (smaller), offsets y = m * y', m = 3^r u
        for u in divisors(c):
            if u % 3 == 0:
                continue
            prev = tab[c // u] if u > 1 else None
            m, r = u, 0
            while m <= b:
                if m > 1:
                    src_tab = prev if u > 1 else None
                    cost = L(r, u)
                    for yp in range(1, b // m + 1):
                        if u > 1:
                            v = cost + src_tab[yp]
                        else:
                            v = None        # u = 1: same head, filled in the sweep below
                        if v is not None and v < g[m * yp]:
                            g[m * yp] = v
                m *= 3
                r += 1
        # sweep y upward: plus steps and times by pure powers of 3 (same head)
        p3 = []
        m = 3
        while m <= b:
            p3.append(m)
            m *= 3
        for y in range(1, b + 1):
            best = g[y]
            for x in xs:
                if x > y:
                    break
                v = C(x) + g[y - x]
                if v < best:
                    best = v
            for k, m in enumerate(p3, 1):
                if m > y:
                    break
                if y % m == 0:
                    v = g[y // m]          # L_k(1) = C(3^k) - 3k = 0
                    if v < best:
                        best = v
            g[y] = best
        tab[c] = g
    return tab[a][b]


def in_E(a, b):
    """b is in the exceptional set of Lemma P: some path with plus cost <= 2 can end at offset b with head a, i.e.
    b = 3^r U, b = 2 * 3^r U (U | a) or b = 3^r2 U2 (3^r1 U1 + 1) with U1 U2 | a (all U 3-free, may be 1)."""
    def split3(n):
        r = 0
        while n % 3 == 0:
            n //= 3
            r += 1
        return r, n
    _, m = split3(b)
    if a % m == 0:
        return True
    if m % 2 == 0 and a % (m // 2) == 0:
        return True
    for U2 in divisors(a):
        if U2 % 3:
            for r2 in range(0, 64):
                M2 = 3 ** r2 * U2
                if M2 > b or b % M2:
                    break
                rest = b // M2 - 1          # = 3^r1 U1
                if rest < 1:
                    continue
                _, U1 = split3(rest)
                if a % (U1 * U2) == 0:
                    return True
    return False

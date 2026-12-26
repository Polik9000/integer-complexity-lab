"""Solver for  3^k n = 3^i f(3^e_1, ..., 3^e_d)  (k, i, e_j >= 0)  for a low-defect
tree f with budget C; value of a solution = C + 3 sum e - 3(k - i).
(Algorithm 7 / Lemma 6.1 of Altman, Integers 18 (2018) A45, arXiv:1606.03635.)

With s = k - i the equation is f(3^e) = 3^s n and the value is C + 3 sum e - 3 s;
s ranges over [-v3(n), V - v3(n)] where V bounds v3(f(3^e)) (Lemma 6.1).

Certificate rule: if (v-1) - 3 log3 n < K alpha and every solution for every pair of a
covering S_K of B_{K alpha} has value >= v, then C_*(n) >= v.
Proof: if C_*(n) <= v-1, pick j with C(3^j n) - 3j = C_*(n); then
delta(3^j n) <= v-1-3log3 n < K alpha; write 3^j n = 3^t m, m leader, ||3^j n|| = ||m|| + 3t,
m in B_{K alpha} is efficiently represented by some (f,C) in S_K at e, so
3^j n = 3^t f(3^e) is a solution with value C + 3 sum e + 3t - 3j = C_*(n) <= v-1.
Conversely any solution gives C_*(n) <= ||3^k n|| - 3k <= C + 3 sum e + 3i - 3k (Prop 3.11),
so a solution with value <= v-1 refutes the claim C_*(n) >= v.
"""
import math
from fractions import Fraction
import ldp
from ldp import lead, val1, deg


def v3(n):
    c = 0
    while n % 3 == 0:
        n //= 3
        c += 1
    return c


def expand(node):
    """expanded multilinear polynomial: dict  bitmask(DFS edge order) -> coeff"""
    counter = [0]

    def rec(nd):
        a, ch = nd
        poly = {0: a}
        for c, s in ch:
            idx = counter[0]
            counter[0] += 1
            sub = rec(s)
            fac = {m | (1 << idx): co for m, co in sub.items()}
            fac[0] = fac.get(0, 0) + c
            new = {}
            for m1, c1 in poly.items():
                for m2, c2 in fac.items():
                    new[m1 | m2] = new.get(m1 | m2, 0) + c1 * c2
            poly = new
        return poly
    return rec(node)


def ilog3(n):
    """floor(log3 n), n >= 1"""
    k = 0
    p = 3
    while p <= n:
        p *= 3
        k += 1
    return k


def lemma61_bound(node):
    return sum(ilog3(c) + 1 for c in expand(node).values()) - 1


def enum_sub(node, bound):
    """all (value, sum_e) of node polynomial with value <= bound"""
    a, ch = node
    if a > bound:
        return []
    B = bound // a
    res = [(1, 0)]
    for c, s in ch:
        fac = []
        for sv, se in enum_sub(s, B - c):
            p, x = sv, 0
            while p + c <= B:
                fac.append((p + c, se + x))
                p *= 3
                x += 1
        new = []
        for v, e in res:
            lim = B // v
            for F, fe in fac:
                if F <= lim:
                    new.append((v * F, e + fe))
        res = new
        if not res:
            return []
    return [(a * v, e) for v, e in res]


def solve(node, T):
    """min sum(e) over exponent tuples with node(3^e) = T; None if no solution"""
    a, ch = node
    if T % a:
        return None
    T //= a
    if not ch:
        return 0 if T == 1 else None
    if len(ch) == 1:
        c, s = ch[0]
        G = T - c
        if G <= 0:
            return None
        best = None
        x = 0
        while True:
            r = solve(s, G)
            if r is not None and (best is None or r + x < best):
                best = r + x
            if G % 3:
                break
            G //= 3
            x += 1
        return best
    # several factors: enumerate the values of the lowest-degree factor (must divide T),
    # solve the remaining product for the cofactor
    j = min(range(len(ch)), key=lambda i: deg(ch[i][1]))
    c, s = ch[j]
    rest = (1, ch[:j] + ch[j + 1:])
    best = None
    for sv, se in enum_sub(s, T - c):
        p, x = sv, 0
        while p + c <= T:
            F = p + c
            if T % F == 0:
                r = solve(rest, T // F)
                if r is not None and (best is None or r + se + x < best):
                    best = r + se + x
            p *= 3
            x += 1
    return best


def min_value(node, C, n, V=None):
    """minimum of C + 3 sum e - 3 s over all solutions of f(3^e) = 3^s n; None if none.
    Also returns the minimizing (s, sum_e)."""
    if V is None:
        V = lemma61_bound(node)
    a = v3(n)
    best = None
    arg = None
    for s in range(-a, V - a + 1):
        T = n * 3 ** s if s >= 0 else n // 3 ** (-s)
        r = solve(node, T)
        if r is not None:
            val = C + 3 * r - 3 * s
            if best is None or val < best:
                best, arg = val, (s, r)
    return best, arg


def brute_min_value(node, C, n, V=None):
    """brute force over all exponent tuples (validation only)"""
    import itertools
    if V is None:
        V = lemma61_bound(node)
    d = deg(node)
    L = lead(node)
    a = v3(n)
    best = None
    for s in range(-a, V - a + 1):
        T = n * 3 ** s if s >= 0 else n // 3 ** (-s)
        # f(3^e) >= L * 3^(sum e)
        smax = ilog3(T // L) if T >= L else -1
        for tup in itertools.product(range(smax + 1), repeat=d):
            if sum(tup) > smax:
                continue
            if ldp.eval_list(node, tup) == T:
                val = C + 3 * sum(tup) - 3 * s
                if best is None or val < best:
                    best = val
    return best


def sign_D_minus_3log3(D, M):
    """sign of D - 3 log3 M  for int D, rational M > 0"""
    M = Fraction(M)
    lhs = Fraction(3) ** D
    rhs = M ** 3
    return (lhs > rhs) - (lhs < rhs)


def certify(n, v, S, K, want_min=False, stats=None):
    """Return (verdict, info).  verdict 'ACCEPT' if the rule proves C_*(n) >= v,
    'REJECT-cond' if (v-1) - 3log3 n < K alpha fails,
    'REJECT' with a witness solution (value <= v-1) otherwise."""
    if ldp.cmp_defect(v - 1, n, K) >= 0:
        return 'REJECT-cond', None
    best = None
    witness = None
    solved = 0
    for f, C in S.items():
        # every solution has value >= C + 3 log3 n - 3 log3 f(1,..,1);
        # skip if that is > v - 1  (values are integers)
        if not want_min and sign_D_minus_3log3(C - (v - 1), Fraction(val1(f), n)) > 0:
            continue
        solved += 1
        m, arg = min_value(f, C, n)
        if m is not None and (best is None or m < best):
            best, witness = m, (ldp.to_str(f), C, arg)
            if not want_min and best <= v - 1:
                break
    if stats is not None:
        stats['solved'] = solved
    if best is not None and best <= v - 1:
        return 'REJECT', (best, witness)
    return 'ACCEPT', (best, witness)


class Covering:
    """A covering S_K prepared for fast certificate checks."""

    def __init__(self, S, K):
        self.K = K
        self.const = {}      # 3-free part of constant -> list of (m, C)
        rows = []
        for f, C in S.items():
            if not f[1]:
                m = f[0]
                t = v3(m)
                self.const.setdefault(m // 3 ** t, []).append((m, C, t))
            else:
                rows.append((C - 3 * math.log(val1(f), 3), f, C, lemma61_bound(f)))
        rows.sort(key=lambda r: r[0])
        self.rows = rows
        self.d0 = [r[0] for r in rows]

    def certify(self, n, v, stats=None):
        K = self.K
        if ldp.cmp_defect(v - 1, n, K) >= 0:
            return 'REJECT-cond', None
        best, witness = None, None
        # constants m: solution iff m = 3^s n, value = C - 3 s
        a = v3(n)
        n0 = n // 3 ** a
        for m, C, t in self.const.get(n0, ()):
            s = t - a
            val = C - 3 * s
            if best is None or val < best:
                best, witness = val, (str(m), C, (s, 0))
        if best is not None and best <= v - 1:
            return 'REJECT', (best, witness)
        thr = v - 1 - 3 * math.log(n, 3)
        import bisect
        hi = bisect.bisect_right(self.d0, thr + 1e-9)
        solved = 0
        for idx in range(hi):
            d0, f, C, V = self.rows[idx]
            if d0 > thr - 1e-9 and sign_D_minus_3log3(C - (v - 1), Fraction(val1(f), n)) > 0:
                continue
            solved += 1
            m, arg = min_value(f, C, n, V)
            if m is not None and (best is None or m < best):
                best, witness = m, (ldp.to_str(f), C, arg)
                if best <= v - 1:
                    break
        if stats is not None:
            stats['solved'] = solved
        if best is not None and best <= v - 1:
            return 'REJECT', (best, witness)
        return 'ACCEPT', None


def kmin(n, v, kmax=40):
    """smallest K with (v-1) - 3 log3 n < K alpha"""
    for K in range(1, kmax + 1):
        if ldp.cmp_defect(v - 1, n, K) < 0:
            return K
    return None

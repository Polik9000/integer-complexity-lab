"""Red team T0053: table-free certification of C(3a) <= target for drop-3 members.

Method (independent of the EXP-0011 table and of drops3.py):
1. exact C(n) for n <= S by an own dynamic program over all sums and all products (numpy);
2. depth-first branch-and-bound from n = 3a over chain moves n -> n/d (every divisor d <= S of n, cost C(d)) and
   n -> n - x (x <= XMAX, cost C(x)), pruned by the Selfridge bound C(m) >= 3 log_3 m; leaves m <= S use the exact
   small table.  The resulting expression is checked by the strict parser algorithms/expression.py (evaluate()).
The lower bound C(a) is NOT recomputed here (it comes from the EXP-0011 table, R-0303).

Usage: python3 my_certify2.py <repo root> target:a [target:a ...]   (e.g. 62:393859055)
"""
import sys
import math
import numpy as np

sys.path.insert(0, sys.argv[1])
from algorithms.expression import evaluate  # noqa: E402

S = 60000
XMAX = 8


def small_table(S):
    c = np.zeros(S + 1, dtype=np.int16)
    c[1] = 1
    best_split = [None] * (S + 1)
    for n in range(2, S + 1):
        h = n // 2
        sums = c[1:h + 1] + c[n - 1:n - h - 1:-1]
        i = int(np.argmin(sums))
        bv, bs = int(sums[i]), ('+', i + 1)
        d = 2
        while d * d <= n:
            if n % d == 0 and int(c[d]) + int(c[n // d]) < bv:
                bv, bs = int(c[d]) + int(c[n // d]), ('*', d)
            d += 1
        c[n] = bv
        best_split[n] = bs
    return c, best_split


CS, SPLIT = small_table(S)


def small_expr(n):
    if n == 1:
        return '1'
    op, x = SPLIT[n]
    y = n - x if op == '+' else n // x
    return '(' + small_expr(x) + ')' + op + '(' + small_expr(y) + ')'


LOG3 = math.log(3)


def divisors_upto(n, bound):
    """all divisors 2 <= d <= bound of n (own trial-division factorisation)"""
    f = {}
    m, p = n, 2
    while p * p <= m:
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
        p += 1 if p == 2 else 2
    if m > 1:
        f[m] = f.get(m, 0) + 1
    ds = [1]
    for q, e in f.items():
        ds = [d * q**k for d in ds for k in range(e + 1) if d * q**k <= bound]
    return sorted(d for d in ds if d >= 2)


def search(n, used, target, seen):
    """return a list of moves reaching a small leaf with total ones <= target, or None"""
    if n <= S:
        return [('leaf', n)] if used + int(CS[n]) <= target else None
    if used + 3 * math.log(n) / LOG3 > target + 1e-9:
        return None
    if seen.get(n, 10**9) <= used:
        return None
    seen[n] = used
    moves = []
    for d in divisors_upto(n, S):
        moves.append((int(CS[d]) - 3 * math.log(d) / LOG3, 'mul', d))
    for x in range(1, XMAX + 1):
        moves.append((int(CS[x]), 'add', x))
    moves.sort()
    for _, kind, v in moves:
        if kind == 'mul':
            r = search(n // v, used + int(CS[v]), target, seen)
        else:
            r = search(n - v, used + int(CS[v]), target, seen)
        if r is not None:
            return [(kind, v)] + r
    return None


def to_expr(moves):
    kind, v = moves[0]
    if kind == 'leaf':
        return small_expr(v)
    rest = to_expr(moves[1:])
    return '(' + small_expr(v) + ')' + ('*' if kind == 'mul' else '+') + '(' + rest + ')'


for arg in sys.argv[2:]:
    target, a = map(int, arg.split(':'))
    n = 3 * a
    mv = search(n, 0, target, {})
    if mv is None:
        print(f"a={a}: no chain expression for 3a with <= {target} ones found (divisors <= S, XMAX={XMAX}, S={S})")
        continue
    e = to_expr(mv)
    ev = evaluate(e)
    print(f"a={a}: 3a={n}: chain {[m for m in mv]}; parser value ok={ev.value == n}, ones={ev.ones} "
          f"(target {target}) -> {'certified' if ev.value == n and ev.ones <= target else 'FAIL'}")

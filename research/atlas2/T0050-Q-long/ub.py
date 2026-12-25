"""T0050: a certified upper bound UB(n) >= C(n) for n beyond the table, with an explicit expression.
Rules (memoized recursion): n <= LIM -> exact table value C(n) (expression rebuilt from the table);
n = 3m -> UB(m)+3;  n -> d*(n/d) for every divisor 2 <= d <= DMAX of n (d from trial division) -> C(d)+UB(n/d);
n -> d*(n/d) for the structured divisors d in {3^j+1, (3^j+1)/2, (3^j+1)/4, 3^j-1, (3^j-1)/2, (3^j-1)/8 : j <= 80}
(cost UB(d), so that repunit-like blocks R_{2^t} = prod (3^(2^i)+1) are found);
n -> (n-1)+1 and (n-2)+2 when 3 ∤ n (the subtraction that does not reach a multiple of 3 only if a division follows and n < 3^40).  Every value is the cost of an explicit expression built by the same rules,
so UB(n) >= C(n).  Expressions are produced by expr_ub() and can be checked with certificates/verify.py's parser.
"""
import sys
from functools import lru_cache
import qlib

DMAX = 200
_SP = [p for p in range(2, DMAX + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
sys.setrecursionlimit(100000)


def small_divs(n):
    fac = {}
    m = n
    for p in _SP:
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            fac[p] = e
    ds = [1]
    for p, e in fac.items():
        ds = [d * p ** k for d in ds for k in range(e + 1) if d * p ** k <= DMAX]
    return [d for d in ds if d >= 2]


_STRUCT = sorted({d for j in range(1, 81) for d in (3 ** j + 1, (3 ** j + 1) // 2, 3 ** j - 1, (3 ** j - 1) // 2)
                   if d > DMAX} | {d for j in range(1, 81) for num, q in ((3 ** j + 1, 4), (3 ** j - 1, 8))
                                   if num % q == 0 and num // q > DMAX for d in [num // q]})
_memo = {}
NODES = 0           # nodes expanded since the last reset (memory/time guard used by test.py)
CAP = None          # if set, UB raises UBAbort after CAP new nodes


class UBAbort(Exception):
    pass


BIG = 3 ** 40  # above this only the subtraction to the next multiple of 3 is tried (speed)


def UB(n, sub=True):
    """sub=False: the previous step was a subtraction; then only divisions (or reaching a multiple of 3) are allowed"""
    if n <= qlib.LIM:
        return qlib.C(n)
    key = (n, sub)
    v = _memo.get(key)
    if v is not None:
        return v[0]
    global NODES
    NODES += 1
    if CAP is not None and NODES > CAP:
        raise UBAbort(n)
    best, how = None, None
    if n % 3 == 0:
        best, how = UB(n // 3) + 3, ('m', 3)
    for d in small_divs(n):
        if d == 3:
            continue
        v = qlib.C(d) + UB(n // d)
        if best is None or v < best:
            best, how = v, ('m', d)
    for d in _STRUCT:
        if d * d > n:
            break
        if n % d == 0:
            v = UB(d) + UB(n // d)
            if best is None or v < best:
                best, how = v, ('s', d)
    if n % 3:
        r = n % 3
        for k in (1, 2):
            if k != r and not (sub and n < BIG and small_divs(n - k)):
                continue
            v = k + UB(n - k, False)
            if best is None or v < best:
                best, how = v, ('a', k)
    _memo[key] = (best, how)
    return best


def _table_expr(n):
    """an optimal expression for n <= LIM from the table (product or sum split achieving C(n))"""
    c = qlib.C(n)
    if n <= 5:
        return '+'.join(['1'] * n) if n <= 3 else ('(1+1)*(1+1)' if n == 4 else '(1+1)*(1+1)+1')
    for d in qlib.divisors(n):
        if 1 < d and d * d <= n and qlib.C(d) + qlib.C(n // d) == c:
            return f"({_table_expr(d)})*({_table_expr(n // d)})"
    for x in range(1, n // 2 + 1):
        if qlib.C(x) + qlib.C(n - x) == c:
            return f"{_table_expr(x)}+({_table_expr(n - x)})"
    raise ValueError(n)


def expr_ub(n):
    if n <= qlib.LIM:
        return _table_expr(n)
    return _expr(n, True)


def _expr(n, sub):
    if n <= qlib.LIM:
        return _table_expr(n)
    UB(n, sub)
    kind, v = _memo[(n, sub)][1]
    if kind == 'm':
        return f"({_table_expr(v)})*({_expr(n // v, True)})"
    if kind == 's':
        return f"({_expr(v, True)})*({_expr(n // v, True)})"
    return f"({_expr(n - v, False)})+{'+'.join(['1'] * v)}"

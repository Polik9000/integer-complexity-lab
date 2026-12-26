"""T0053: list the fama members (l = 18, 19) with certified drop D(a) >= 3 and certify the drop by explicit expressions.
For each such a and the j attaining the minimum, an expression for 3^j a with C(a) + 3j - D(a) ones is rebuilt from the
exact table (optimal splits n = x*y or n = x + y with C(x) + C(y) = C(n)) and checked by the strict parser
algorithms/expression.py (value and number of ones). C(a) itself is the exact table value (EXP-0011).
Usage: python3 drops3.py <cost.bin> <repo root>"""
import sys, itertools, functools, numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); NT = len(C) - 1
sys.path.insert(0, sys.argv[2])
from algorithms.expression import evaluate
sys.setrecursionlimit(10000)


def factors(n):
    f = []; p = 2
    while p * p <= n:
        while n % p == 0:
            f.append(p); n //= p
        p += 1
    if n > 1:
        f.append(n)
    return f


def divisors(n):
    ds = {1}
    for p in factors(n):
        ds |= {d * p for d in ds}
    return sorted(ds)


@functools.lru_cache(maxsize=None)
def expr(n):
    if n <= 5:
        return '+'.join(['1'] * n) if n > 1 else '1'
    c = int(C[n])
    for d in divisors(n):
        if 2 <= d and d * d <= n and int(C[d]) + int(C[n // d]) == c:
            return f'({expr(d)})*({expr(n // d)})'
    for x in range(1, n // 2 + 1):
        if int(C[x]) + int(C[n - x]) == c:
            return f'({expr(x)})+({expr(n - x)})'
    raise RuntimeError(n)


for l in (18, 19):
    for k in range(0, l - 2):
        for low in itertools.combinations(range(3, l), k):
            a = 3**l + sum(3**e for e in low) + 11
            ca = int(C[a]); best = ca; bj = 0; m = a; j = 0
            while 3 * m <= NT:
                m *= 3; j += 1
                if int(C[m]) - 3 * j < best:
                    best = int(C[m]) - 3 * j; bj = j
            if ca - best >= 3:
                e = expr(3**bj * a); ev = evaluate(e)
                ok = ev.value == 3**bj * a and ev.ones == best + 3 * bj
                print(f"l={l} a={a} S={list(low)} C(a)={ca} j={bj} C(3^j a)={best + 3*bj} drop={ca - best} "
                      f"parser: value {'ok' if ev.value == 3**bj * a else 'WRONG'}, ones={ev.ones} -> {'certified' if ok else 'FAIL'}")

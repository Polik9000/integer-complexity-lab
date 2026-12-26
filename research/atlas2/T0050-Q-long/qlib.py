"""T0050 helpers: exact table access, factorization (Miller-Rabin + Pollard rho), the (Q) violation test for prime heads.

(Q) for a prime head a (T0047, Tvrzení 3 (c)), integer form:
  plus side:  Z = a*3^beta + L, 1 <= L < 3^alpha, factor Z = x*y, 2 <= x <= y, 3-free part of x not in {1, a}:
              (Q+) holds at Z  <=>  C(x)+C(y) >= 3*beta + C(a) + 3 for all such factorizations;
  minus side: Z = a*3^K - c, factor Z = x*y, 2 <= x <= y, 3-free parts of x AND y not in {1, a}:
              (Q-) holds at Z  <=>  C(x)+C(y) >= 3*K + C(a) + 2 for all such factorizations.
A violation needs only UPPER bounds on C(x), C(y) (and the exact C(a)), so a violation found with exact table values
(x, y <= LIM) or with explicit expressions is certified.  A non-violation is certified only if every factorization was
evaluated exactly.
"""
import math
import random
import numpy as np

_C = None
LIM = None


def load(path):
    global _C, LIM
    _C = np.memmap(path, dtype=np.uint8, mode='r')
    LIM = len(_C) - 1
    return LIM


def C(n):
    return int(_C[n])


def len3(n):
    t = 0
    while n:
        n //= 3
        t += 1
    return t


def tf(n):
    while n % 3 == 0:
        n //= 3
    return n


_SMALLP = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]


def is_prime(n):
    if n < 2:
        return False
    for p in _SMALLP:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _SMALLP:  # deterministic for n < 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _rho(n, rng):
    if n % 2 == 0:
        return 2
    while True:
        y, c, m = rng.randrange(1, n), rng.randrange(1, n), 128
        g, r, q = 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = math.gcd(q, n)
                k += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
        if g != n:
            return g


def factor(n, rng=random.Random(50)):
    out = {}
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        d = _rho(m, rng)
        stack += [d, m // d]
    return out


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** k for d in ds for k in range(e + 1)]
    return sorted(ds)


def plus_violation(a, Ca, beta, L, ub=None):
    """returns (status, witness): status 'viol' (certified), 'ok' (certified: all factorizations exact), 'unk'"""
    Z = a * 3 ** beta + L
    bound = 3 * beta + Ca + 3
    unknown = False
    for x in divisors(Z):
        if x < 2 or x * x > Z:
            continue
        if tf(x) in (1, a):
            continue
        y = Z // x
        if y <= LIM:
            cost = C(x) + C(y)
            exact = True
        elif ub is not None:
            cost = C(x) + ub(y) if x <= LIM else ub(x) + ub(y)
            exact = False
        else:
            unknown = True
            continue
        if cost < bound:
            return 'viol', (x, y, cost, bound)
        if not exact:
            unknown = True
    return ('unk' if unknown else 'ok'), None


def minus_violation(a, Ca, K, c, ub=None):
    Z = a * 3 ** K - c
    bound = 3 * K + Ca + 2
    unknown = False
    for x in divisors(Z):
        if x < 2 or x * x > Z:
            continue
        y = Z // x
        if tf(x) in (1, a) or tf(y) in (1, a):
            continue
        if y <= LIM:
            cost = C(x) + C(y)
            exact = True
        elif ub is not None:
            cost = C(x) + ub(y) if x <= LIM else ub(x) + ub(y)
            exact = False
        else:
            unknown = True
            continue
        if cost < bound:
            return 'viol', (x, y, cost, bound)
        if not exact:
            unknown = True
    return ('unk' if unknown else 'ok'), None


def cstar_obs(a):
    """observed C_*(a) = min_j C(3^j a) - 3j over 3^j a <= LIM, and the number of shifts used"""
    best, j, n = None, 0, a
    while n <= LIM:
        v = C(n) - 3 * j
        best = v if best is None else min(best, v)
        j += 1
        n *= 3
    return best, j

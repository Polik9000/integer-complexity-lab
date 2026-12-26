"""T0056: independent per-member check of Věta S with Algorithm 7 (T0015 alg7.py, structural solver) over S_34.

For a = 3^l + 3^l1 + 11, 3 <= l1 < l <= LMAX:
  * an explicit expression with v ones (v = 3l+3 for the members found by stab_r2.py --mode a, else 3l+4) is checked by
    the strict parser algorithms/expression.py, so C(a) <= v;
  * min_value(S_34, a) of alg7.py is the minimum of C + 3 sum e + 3i - 3k over all solutions of 3^k a = 3^i f(3^e);
    if it is >= v, then C_*(a) >= v (certificate principle of T0015 README: (v-1) - 3 log3 a < 3 < 34 delta(2)).
Together: C(a) = C_*(a) = v, a stable.  This does not use expsolve.py / stab_r2.py.

Factorisation: alg7.factorize (trial division) is replaced by Pollard rho + deterministic Miller-Rabin (bases = first 13
primes, exact below 3.3e24 > 3^41); the result is checked by multiplying out.
    python3 check_alg7.py LMAX
"""
import math
import os
import random
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'T0015-alg8-certificate'))
sys.path.insert(0, ROOT)
import alg7                                   # noqa: E402
from ldp import parse_line                   # noqa: E402
from algorithms.expression import evaluate   # noqa: E402

MR_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)


def is_prime(n):
    if n < 2:
        return False
    for p in MR_BASES:
        if n % p == 0:
            return n == p
    assert n < 3317044064679887385961981
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in MR_BASES:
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


def rho(n):
    if n % 2 == 0:
        return 2
    rng = random.Random(n)
    while True:
        c = rng.randrange(1, n)
        f = lambda x: (x * x + c) % n          # noqa: E731
        x = y = rng.randrange(2, n)
        d = 1
        while d == 1:
            x = f(x)
            y = f(f(y))
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factorize(n):
    fac = {}
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            fac[m] = fac.get(m, 0) + 1
            continue
        for p in (2, 3, 5, 7, 11, 13):
            if m % p == 0:
                stack += [p, m // p]
                break
        else:
            d = rho(m)
            stack += [d, m // d]
    prod = 1
    for p, e in fac.items():
        prod *= p ** e
    assert prod == n
    return fac


alg7.factorize = factorize


def pow3(k):
    assert k >= 1
    return '*'.join(['(1+1+1)'] * k)


def expression(l, l1):
    q, p = l - l1, l1
    if q == 2:      # (3^2+1)(3^p+1)+1 = 10*3^p + 11
        return '(%s+1)*(%s+1)+1' % (pow3(2), pow3(p))
    if (l, l1) == (4, 3):   # 119 = 7*17
        return '((1+1)*(1+1+1)+1)*((1+1)*(1+1)*(1+1)*(1+1)+1)'
    if (l, l1) == (7, 3):   # 2225 = 5*445, 445 = 4*37*3+1, 37 = 4*9+1
        return '((1+1)*(1+1)+1)*((1+1)*(1+1)*((1+1)*(1+1)*%s+1)*(1+1+1)+1)' % pow3(2)
    # Horner: ((3^q+1)3^(p-2)+1)3^2+2, 3(p+q)+4 ones
    return '((%s+1)*%s+1)*%s+1+1' % (pow3(q), pow3(p - 2), pow3(2))


def main():
    lmax = int(sys.argv[1])
    cov = os.path.join(HERE, '..', 'T0015-alg8-certificate', 'covering_S34.txt')
    pairs = [parse_line(line.rstrip('\n')) for line in open(cov) if line.strip()]
    bad = 0
    n = 0
    t0 = time.time()
    for l in range(4, lmax + 1):
        for l1 in range(3, l):
            a = 3 ** l + 3 ** l1 + 11
            ev = evaluate(expression(l, l1))
            assert ev.value == a, (l, l1)
            v = ev.ones
            exceptional = (l - l1 == 2) or (l, l1) in ((4, 3), (7, 3))
            assert v == 3 * l + (3 if exceptional else 4)
            best, arg, hits = alg7.min_value(pairs, a)
            ok = best is None or best >= v
            n += 1
            if not ok:
                bad += 1
            print('l=%d l1=%d a=%d v=%d alg7_min=%s hits=%d %s' % (l, l1, a, v, best, hits, 'OK' if ok else 'FAIL'),
                  flush=True)
    print('members %d, failures %d, %.0f s' % (n, bad, time.time() - t0))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())

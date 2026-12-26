"""Recursive Pocklington primality certificate.
cert(n) = ('small', n)                      if n < 10**12 (verified by trial division)
        | ('pock', n, [(q, e, g, cert(q))...]) with prod q^e = F | n-1, F*F > n,
          g^(n-1) = 1 mod n and gcd(g^((n-1)/q) - 1, n) = 1 for each listed q.
Pocklington: then every prime p | n has p = 1 mod F, so p > sqrt(n) and n is prime."""
import math, random, sys, json
sys.setrecursionlimit(10000)
from fac import factor, is_probable_prime
def small_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
def cert(n):
    if n < 10**12:
        assert small_prime(n), n
        return ['small', n]
    assert is_probable_prime(n)
    out = []; factor(n - 1, out)
    if any(not isinstance(x, int) for x in out): raise RuntimeError('incomplete factorization of n-1 for %d' % n)
    fs = {}
    for p in out: fs[p] = fs.get(p, 0) + 1
    # choose prime powers, largest first, until F^2 > n
    items = sorted(fs.items(), key=lambda t: -t[0]); F = 1; chosen = []
    for q, e in items:
        chosen.append((q, e)); F *= q**e
        if F * F > n: break
    assert F * F > n
    res = []
    for q, e in chosen:
        g = 2
        while True:
            if pow(g, n - 1, n) == 1 and math.gcd(pow(g, (n - 1) // q, n) - 1, n) == 1: break
            g += 1
        res.append([q, e, g, cert(q)])
    return ['pock', n, res]
if __name__ == '__main__':
    m = int(sys.argv[1]); E_ = (81**m - 1) // 80; a = 999 * E_ + 11
    c = cert(a)
    json.dump(c, open(sys.argv[2], 'w')); print('certificate written', sys.argv[2])

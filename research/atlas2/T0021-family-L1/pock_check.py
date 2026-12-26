"""Independent checker for pock.py certificates (no factoring, no probabilistic tests)."""
import math, json, sys
def check(c):
    if c[0] == 'small':
        n = c[1]; assert n >= 2
        i = 2
        while i * i <= n:
            assert n % i, 'composite small %d' % n
            i += 1
        return n
    _, n, items = c
    F = 1
    for q, e, g, sub in items:
        assert check(sub) == q
        assert (n - 1) % (q**e) == 0
        F *= q**e
        assert pow(g, n - 1, n) == 1
        assert math.gcd(pow(g, (n - 1) // q, n) - 1, n) == 1
    assert (n - 1) % F == 0 and F * F > n
    return n
c = json.load(open(sys.argv[1])); n = check(c); print('PRIME', n)

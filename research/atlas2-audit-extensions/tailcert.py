"""Own tail certificate for chosen witnesses (review of PR #33, item 3). Does not import tails.py.

Statement for a target (n, v), reduced to 3 \\nmid n by C_*(3m) = C_*(m) + 3: C(3^j n) >= v + 3j for every j >= 0, i.e. C_*(n) >= v.
Columns with 3^j n <= M are read from the table (L_j is non-increasing, so the last visible column suffices).
For a larger column let j be the first index with L_j(n) <= v - 1. Then m = 3^j n is a leader
(3 \\nmid n for j = 0, a strict drop at j otherwise) with delta(m) <= v - 1 - 3 log3 n. If this is < k*alpha,
Altman 2015 Thm 4.10 gives a pair (f, C) of the covering and e with m = f(3^e), C(m) = C + 3 sum(e).
We enumerate every (pair, e) whose value is 3^u * t with t a target and value > M, and require
C + 3 sum(e) - 3u >= v_t. Enumeration: let u0 = nu_3(constant term). If every exponent is > u0, the
valuation of the value is exactly u0, so value <= 3^u0 * max target bounds the exponents. Otherwise some
exponent is <= u0: branch on the variable and its value.
Usage: python3 tailcert.py TABLE COVER k alpha_num alpha_den n:v n:v ... (an argument @FILE reads n:v items from FILE)
"""
import mmap
import sys


def nu3(x):
    u = 0
    while x % 3 == 0:
        x //= 3
        u += 1
    return u, x


def main():
    table, cover = sys.argv[1], sys.argv[2]
    k, an, ad = map(int, sys.argv[3:6])
    fh = open(table, 'rb')
    C = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
    M = len(C) - 1
    targets = {}
    items = []
    for a in sys.argv[6:]:
        items += open(a[1:]).read().split() if a.startswith('@') else [a]
    for item in items:
        n, v = map(int, item.split(':'))
        # C_*(3m) = C_*(m) + 3 (L_j non-increasing), so a target 3^u m reduces to m with v - 3u
        u, n = nu3(n)
        v -= 3 * u
        if n in targets:
            v = max(v, targets[n])
        # visible columns
        j = 0
        while 3 ** (j + 1) * n <= M:
            j += 1
        assert C[3 ** j * n] - 3 * j >= v, ('table refutes', n, v)
        # covering range: v - 1 - 3 log3 n < k*alpha  <=>  3^(ad*(v-1) - an*k) < n^(3*ad)
        e = ad * (v - 1) - an * k
        assert e < 0 or 3 ** e < n ** (3 * ad), ('outside covering range', n, v)
        targets[n] = v
    top = max(targets)
    stats = {'pairs': 0, 'calls': 0, 'leaves': 0, 'hits': 0}

    def leaf(val, c):
        stats['leaves'] += 1
        if val <= M:
            return
        u, t = nu3(val)
        if t in targets:
            stats['hits'] += 1
            assert c - 3 * u >= targets[t], ('cheaper column found', t, u, c)

    def exact_val(p, c, u0):
        # all remaining exponents > u0; enumerate the top variable from u0+1 upward
        stats['calls'] += 1
        if len(p) == 1:
            return leaf(p[0], c)
        h = len(p) // 2
        low, high = p[:h], p[h:]
        z = u0 + 1
        t = 3 ** z
        cap = top * 3 ** u0
        while True:
            q = [a + t * b for a, b in zip(low, high)]
            # remaining exponents > u0 >= 0, so the value is at least q(1,..,1)
            if sum(q) > cap:
                break
            exact_val(q, c + 3 * z, u0)
            z += 1
            t *= 3

    def visit(p, c):
        stats['calls'] += 1
        if len(p) == 1:
            return leaf(p[0], c)
        u0, _ = nu3(p[0])
        if top * 3 ** u0 > M:
            exact_val(p, c, u0)
        d = len(p).bit_length() - 1
        for i in range(d):
            b = 1 << i
            for z in range(u0 + 1):
                t = 3 ** z
                visit([x + t * p[j | b] for j, x in enumerate(p) if not j & b], c + 3 * z)

    with open(cover) as f:
        for line in f:
            c, d, *p = map(int, line.split())
            assert len(p) == 1 << d and p[0] > 0
            stats['pairs'] += 1
            visit(p, c)
    print('targets', len(targets), stats, 'ALL TARGETS CERTIFIED: C_*(n) >= v')


if __name__ == '__main__':
    main()

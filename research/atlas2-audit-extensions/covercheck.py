"""Completeness test of a covering file against the exact table (review of PR #33, item 2).

Altman 2015, Thm 4.10 promises: every leader N with delta(N) < k*alpha equals f(3^e) for some pair (f, C)
of S_{k,alpha} with C(N) = C + 3*sum(e). This script enumerates, for every pair, all points e with
f(3^e) <= X, keeps the least C + 3*sum(e) per value, and lists the leaders N <= X with delta(N) < k*alpha
that receive no efficient representation. A non-empty list refutes the covering file.
Usage: python3 covercheck.py TABLE FILE k alpha_num alpha_den X
"""
import mmap
import sys


def main():
    table, path, k, an, ad, X = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
    fh = open(table, 'rb')
    C = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
    best = bytearray([255]) * (X + 1)
    points = 0

    def walk(p, c):
        nonlocal points
        if len(p) == 1:
            v = p[0]
            if v <= X:
                points += 1
                if c < best[v]:
                    best[v] = min(c, 254)
            return
        # specialize the highest variable: p = low + x * high
        h = len(p) // 2
        low, high = p[:h], p[h:]
        z, t = 0, 1
        while True:
            q = [a + t * b for a, b in zip(low, high)]
            if sum(q) > X:  # value with remaining variables at 1 is a lower bound
                break
            walk(q, c + 3 * z)
            z += 1
            t *= 3

    pairs = 0
    with open(path) as f:
        for line in f:
            c, d, *p = map(int, line.split())
            assert len(p) == 1 << d
            pairs += 1
            if sum(p) <= X:
                walk(p, c)
    leaders = missing = 0
    miss = []
    for n in range(1, X + 1):
        if n % 3 == 0 and C[n] >= C[n // 3] + 3:
            continue  # not a leader
        e = ad * C[n] - an * k  # delta(n) < k*alpha  <=>  3^(ad*C - an*k) < n^(3*ad)
        if e >= 0 and 3 ** e >= n ** (3 * ad):
            continue
        leaders += 1
        if best[n] != C[n]:
            assert best[n] > C[n], (n, best[n], C[n])  # a cheaper representation would contradict the table
            missing += 1
            if len(miss) < 20:
                miss.append(n)
    print('file', path, 'k', k, 'pairs', pairs, 'points', points, 'X', X,
          'leaders with delta<k*alpha', leaders, 'missing', missing, miss)


if __name__ == '__main__':
    main()

"""H-0010 test T1 (pre-registered): structured n with explicit cost upper bounds; report max of log2 s(n) - delta_upper(n).
Usage: python3 -I h0010_test.py"""
import itertools, math
def s3(x):
    t = 0
    while x: t += x % 3; x //= 3
    return t
CMU = {1: 1, 5: 5, 7: 6, 13: 8, 19: 9}
best = (-99, None); count = 0
Es = [1, 2, 3, 4, 5, 6, 7, 9, 11, 13, 17, 23, 31, 37, 47, 60]
for alpha in range(0, 13):
    for nI in range(0, 9):
        for I in itertools.combinations(range(8), nI):
            for nE in range(0, 3):
                for E in itertools.combinations(Es, nE):
                    for mu, cmu in CMU.items():
                        n = 2**alpha * mu; cost = 2*alpha + (cmu if mu > 1 else 0)
                        if n == 1 and not I and not E: cost = 1
                        for i in I: n *= 3**(2**i) + 1; cost += 3 * 2**i + 1
                        for e in E: n *= 3**e + 1; cost += 3*e + 1
                        if n < 2: continue
                        d = cost - 3 * math.log(n, 3); v = math.log2(s3(n)) - d; count += 1
                        if v > best[0]: best = (v, (alpha, I, E, mu, s3(n), cost))
print('cases', count, 'max log2 s - delta_upper =', round(best[0], 4), 'at', best[1])
print('H-0010 T1:', 'PASS' if best[0] <= 3 else 'REFUTED')

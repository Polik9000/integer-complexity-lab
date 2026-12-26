"""Brute-force check of cover_weight2.pair_bound: for sampled pairs of S_34 and all e in [0,5]^d (d <= 4),
log2 s(f(3^e)) - delta_{f,C}(e) <= pair_bound(f, C, E) for E = 1, 2."""
import math, random, itertools, sys
from cover_weight2 import pair_bound, s3, parse_line, t_poly, L3
from collections import Counter
pairs = [parse_line(l.strip()) for l in open('../T0015-alg8-certificate/covering_S34.txt') if ' : ' in l]
print('degree distribution', sorted(Counter(t_poly(t)[1] for t, C in pairs).items()))
random.seed(5); sample = random.sample(pairs, 400)
worst = -1e9; checked = 0
for t, C in sample:
    poly, d = t_poly(t)
    if d > 4: continue
    bd = {E: pair_bound(t, C, E)[0] for E in (1, 2)}
    for e in itertools.product(range(6), repeat=d):
        fx = 0
        for m, c in poly.items():
            v = c
            for i in range(d):
                if (m >> i) & 1: v *= 3**e[i]
            fx += v
        val = math.log2(s3(fx)) - (C + 3 * sum(e) - 3 * math.log(fx) / L3)
        checked += 1
        for E in (1, 2): assert val <= bd[E] + 1e-9, (t, C, e, val, bd)
        worst = max(worst, val)
print('checked', checked, 'points; all within the pair bounds; max actual value', round(worst, 4))

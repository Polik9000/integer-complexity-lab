"""T0059 cross-check: the region bound of T0022 (cover_weight2.pair_bound, independent polynomial expansion via ldp.t_poly,
no cap on the defect, cuts E in {1, 2, 4, 6, 10}) applied to a covering file; prints the maximum with full digits.
Without the cap the value can only be >= the capped supremum of bound.py.  Usage: python3 xcheck_t0022.py COVER.txt"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'T0022-weight-bound'))
sys.path.insert(0, os.path.join(HERE, '..', 'T0015-alg8-certificate'))
from cover_weight2 import pair_bound
from ldp import parse_line
best = (-1e18, None)
n = 0
for line in open(sys.argv[1]):
    if ' : ' not in line:
        continue
    t, C = parse_line(line.strip())
    n += 1
    b = None
    for E in (1, 2, 4, 6, 10):
        v, arg, d = pair_bound(t, C, E)
        b = v if b is None else min(b, v)
        if b <= 2.0 or d * __import__('math').log(E + 2) > 14:
            break
    if b > best[0]:
        best = (b, line.strip())
print('pairs %d  max uncapped T0022 bound %.12f  at %s' % (n, best[0], best[1]))

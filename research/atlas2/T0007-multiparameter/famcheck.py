"""T0007 data check (OBSERVATION): members N = (sum_i 3^l_i + 11) 3^k + sum_i 3^(l_i - 1) + 4 of the r-parameter
family (h = 1) that fit in the exact table C(1..4e9); report the observed drops.  The theorem predicts a single drop
of size r at step 1 only above astronomically large thresholds; small members are a sanity check, not a test."""
import itertools, mmap, sys
f = open(sys.argv[1], 'rb'); c = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); N = len(c) - 1
def traj(n):
    L = [c[n]]; m = n
    while 3 * m <= N: m *= 3; L.append(c[m] - 3 * (len(L)))
    return [L[j - 1] - L[j] for j in range(1, len(L))]
for r in (1, 2, 3):
    tot = ok = 0; bad = []
    for ls in itertools.combinations(range(3, 19), r):
        for k in range(1, 20):
            a = sum(3**l for l in ls) + 11; b = sum(3**(l - 1) for l in ls) + 4; n = a * 3**k + b
            if 3 * n > N: break
            d = traj(n); tot += 1
            good = d[0] == r and all(x == 0 for x in d[1:])
            ok += good
            if not good and len(bad) < 4: bad.append((ls, k, d[:4]))
    print(f"r={r}: members with >=1 observable step: {tot}, observed pattern = single drop r at step 1: {ok}; examples otherwise: {bad}")

# Re-run the divpaths.py sampler, memoised per distinct a, to count distinct members per r.
import sys, random, numpy as np
C = np.memmap('~/data/exp0011/cost.bin', dtype=np.uint8, mode='r'); NT = len(C) - 1
S = int(sys.argv[1]); seeds = [int(x) for x in sys.argv[2].split(',')]
def cst_ub(n):
    best = int(C[n]); m = n; j = 0
    while m * 3 <= NT:
        m *= 3; j += 1; best = min(best, int(C[m]) - 3 * j)
    return best
def divisors(n):
    ds = []; d = 2
    while d * d <= n:
        if n % d == 0: ds.append(d)
        d += 1 if d == 2 else 2
    return ds
memo = {}
def analyse(a):
    if a in memo: return memo[a]
    Ca = int(C[a]); fails = []; fails1 = []
    for d in divisors(a):
        e = a // d; v = cst_ub(d) + cst_ub(e)
        if v <= Ca + 2: fails.append((d, e, v - Ca))
        if v <= Ca + 1: fails1.append((d, e))
    memo[a] = (Ca, fails, fails1); return memo[a]
for seed in seeds:
    rng = random.Random(seed); stats = {}; distinct = {}; first = None
    for l in range(5, 20):
        pool = list(range(3, l))
        for _ in range(S):
            k = rng.randint(0, len(pool)); low = sorted(rng.sample(pool, k))
            a = 3**l + sum(3**e for e in low) + 11; r = len(low) + 1
            if first is None: first = (l, r, a)
            distinct.setdefault(r, set()).add((l, a))
            st = stats.setdefault(r, [0, 0, 0]); st[0] += 1
    print('seed', seed, 'first', first, 'counts', [stats[r][0] for r in sorted(stats)])
    if seed != seeds[-1]: continue
    print('r: samples, distinct, distinct with cheap split (<=C+2), distinct with split <=C+1, distinct with C(a)<Horner, distinct even a')
    for r in sorted(distinct):
        D = distinct[r]; cs = cs1 = lt = ev = 0
        for (l, a) in D:
            Ca, f, f1 = analyse(a)
            cs += bool(f); cs1 += bool(f1); lt += Ca < 3*l + r + 2; ev += a % 2 == 0
        print(r, stats[r][0], len(D), cs, cs1, lt, ev)
    # r = 1 detail
    print('r=1 detail:')
    for (l, a) in sorted(distinct[1]):
        Ca, f, f1 = analyse(a); print(l, a, 'C=', Ca, 'horner', 3*l+3, 'splits', [(d, x) for d, e, x in f][:4])

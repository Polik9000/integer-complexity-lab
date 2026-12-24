"""T0037 data: for T0007/T0025 family members a = 3^l + sum_{i<r} 3^{l_i} + 11 (3 <= l_1 < ... < l), l <= 19, look for
factorizations a = d*e with Cst(d) + Cst(e) <= C(a) + 1 (t >= 1 is forced, so this is the relevant test) (a cheap divisor path could then break condition (A)).
Cst is bounded above by min_j L_j over the table (n <= 4e9), so 'fail' counts are exact upper-bound witnesses; 'ok' means
no factorization passes the test with these upper bounds (true Cst could be smaller, so 'ok' is not a proof).
Usage: python3 divpaths.py <cost.bin> <samples per l> <seed>"""
import sys, random, itertools, numpy as np, math
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); NT = len(C) - 1
S, seed = int(sys.argv[2]), int(sys.argv[3])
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
rng = random.Random(seed); stats = {}; seen = set()
for l in range(5, 20):
    pool = list(range(3, l))
    for _ in range(S):
        k = rng.randint(0, len(pool)); low = tuple(sorted(rng.sample(pool, k)))
        if (l, low) in seen: continue   # count distinct members only
        seen.add((l, low))
        a = 3**l + sum(3**e for e in low) + 11; r = len(low) + 1
        Ca = int(C[a]); horner = 3 * l + r + 2
        fails = []
        for d in divisors(a):
            e = a // d
            if cst_ub(d) + cst_ub(e) <= Ca + 1: fails.append((d, e))
        key = (r >= 1)
        st = stats.setdefault(r, [0, 0, 0])
        st[0] += 1; st[1] += bool(fails); st[2] += (Ca < horner)
        if fails and st[1] <= 3: print('l=%d r=%d a=%d C(a)=%d horner=%d cheap split %s' % (l, r, a, Ca, horner, fails[:2]))
print('distinct members:', len(seen)); print('r: members, with cheap split (<= C(a)+1), with C(a) < Horner')
for r in sorted(stats): print(r, stats[r])

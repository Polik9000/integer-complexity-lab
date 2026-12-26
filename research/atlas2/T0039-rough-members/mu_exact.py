"""T0039 data: for all members with given l (as stab_data.py), compute mu(a) capped at 4:
mu(a) = min{ s(t) : 1 <= t < b, gcd(3t-1, a) > 1 } (s = ternary digit sum), via all t < b with s(t) <= 3,
and the certified drop D(a) = C(a) - min_j L_j(a) (lower bound for Delta(a), table R-0303).
Reports how often the sufficient condition Delta(a) <= mu(a) - 2 of Corollary 3 is certainly violated (D(a) > mu(a) - 2).
Usage: python3 mu_exact.py <cost.bin> l"""
import sys, math, itertools, numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); NT = len(C)-1; l = int(sys.argv[2])
def ts(bmax):
    out = set(); pw = [3**g for g in range(l+1) if 3**g < bmax]
    for x in pw: out.add(x); out.add(2*x)
    for x, y in itertools.combinations(pw, 2): out.update([x+y, 2*x+y, x+2*y])
    for x, y, z in itertools.combinations(pw, 3): out.add(x+y+z)
    return np.array(sorted(t for t in out if t < bmax), dtype=object)
def ds(t):
    s = 0
    while t: s += t % 3; t //= 3
    return s
def factor(n):
    f = []; p = 2
    while p*p <= n:
        if n % p == 0:
            f.append(p)
            while n % p == 0: n //= p
        p += 1 if p == 2 else 2
    if n > 1: f.append(n)
    return f
T = ts(3**l)       # superset; filtered by t < b per member
Tl = [int(t) for t in T]; Ts = [ds(t) for t in Tl]
hist = {}; viol = {}
for k in range(0, l-2):
    for low in itertools.combinations(range(3, l), k):
        a = 3**l + sum(3**e for e in low) + 11; b = (a+1)//3
        mu = 4
        for p in factor(a):
            for t, st in zip(Tl, Ts):
                if t >= b or st >= mu: continue
                if (3*t-1) % p == 0: mu = st
        best = int(C[a]); m = a; j = 0
        while 3*m <= NT:
            m *= 3; j += 1; best = min(best, int(C[m]) - 3*j)
        D = int(C[a]) - best
        hist[mu] = hist.get(mu, 0) + 1
        if D > mu - 2: viol[(mu, D)] = viol.get((mu, D), 0) + 1
print(f"l={l}: mu histogram (4 means >= 4) {sorted(hist.items())}; certified violations of D <= mu-2, keyed (mu, D): {sorted(viol.items())}")

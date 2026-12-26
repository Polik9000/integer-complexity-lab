"""T0053 pre-registered test (PREREG.md): all fama members a = 3^l + sum_{e in S} 3^e + 11, S subset {3..l-1}, for given l;
certified drop D(a) = C(a) - min_j (C(3^j a) - 3j) over 3^j a <= table end (lower bound for Delta(a));
mu(a) >= 2 iff gcd(a, prod_{m<=l} (3^m - 1)) == 1 (T0039 Lemma 2b).
Exploration (no prediction): primes a = 2 (mod 3) in [lo, lo + span).
Usage: python3 newmembers.py <cost.bin> fama <l>
       python3 newmembers.py <cost.bin> primes <lo> <span>"""
import sys, math, itertools, numpy as np

C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); NT = len(C) - 1


def drop(a):
    ca = int(C[a]); best = ca; m = a; j = 0
    while 3 * m <= NT:
        m *= 3; j += 1; best = min(best, int(C[m]) - 3 * j)
    return ca - best, j


def fama(l):
    PI = 1
    for m in range(1, l + 1):
        PI *= 3**m - 1
    tot = [0, 0]; uns = [0, 0]; hist = {}; jmax = {}; either = 0
    for k in range(0, l - 2):
        for low in itertools.combinations(range(3, l), k):
            a = 3**l + sum(3**e for e in low) + 11
            cop = int(math.gcd(a, PI) == 1)
            d, j = drop(a)
            tot[cop] += 1; uns[cop] += d >= 1; hist[d] = hist.get(d, 0) + 1; jmax[j] = jmax.get(j, 0) + 1
            either += (cop == 1 or d >= 1)
    n = tot[0] + tot[1]
    print(f"l={l}: members {n}; available j: {sorted(jmax.items())}")
    print(f"  D histogram {sorted(hist.items())}")
    print(f"  P1 certified unstable share {100*(uns[0]+uns[1])/n:.2f} % (pred [1, 12]) -> {'ok' if 1 <= 100*(uns[0]+uns[1])/n <= 12 else 'FAIL'}")
    print(f"  P2 max D = {max(hist)} (pred <= 2) -> {'ok' if max(hist) <= 2 else 'FAIL'}")
    print(f"  P3 mu>=2 share {100*tot[1]/n:.2f} % (pred [21, 25]) -> {'ok' if 21 <= 100*tot[1]/n <= 25 else 'FAIL'}")
    s1 = uns[1] / tot[1]; s0 = uns[0] / tot[0]
    print(f"  P4 certified unstable: mu>=2 {uns[1]}/{tot[1]} = {100*s1:.2f} %, mu<2 {uns[0]}/{tot[0]} = {100*s0:.2f} % -> {'ok' if s1 > s0 else 'FAIL'}")
    print(f"  P5 (mu>=2 or D>=1) share {100*either/n:.2f} % (pred [25, 33]) -> {'ok' if 25 <= 100*either/n <= 33 else 'FAIL'}")


def primes(lo, span):
    hi = lo + span
    r = math.isqrt(hi) + 1
    small = np.ones(r + 1, dtype=bool); small[:2] = False
    for p in range(2, math.isqrt(r) + 1):
        if small[p]:
            small[p * p::p] = False
    seg = np.ones(span, dtype=bool)
    for p in np.nonzero(small)[0]:
        p = int(p); s = max(p * p, (lo + p - 1) // p * p)
        seg[s - lo::p] = False
    ps = [lo + int(i) for i in np.nonzero(seg)[0] if (lo + int(i)) % 3 == 2]
    hist = {}
    for a in ps:
        d, _ = drop(a); hist[d] = hist.get(d, 0) + 1
    n = len(ps); u = n - hist.get(0, 0)
    print(f"primes = 2 (mod 3) in [{lo}, {hi}): {n}; certified unstable {u} = {100*u/n:.2f} %; D histogram {sorted(hist.items())}")


if sys.argv[2] == 'fama':
    fama(int(sys.argv[3]))
else:
    primes(int(sys.argv[3]), int(sys.argv[4]))

# Independent construction of S_{k,alpha} following the proof of Altman 2015 Thm 4.10.
# Polynomials: (r, coeffs) with coeffs a tuple of length 2^r, coeffs[mask] = coefficient of prod_{i in mask} x_i.
import math, itertools, sys, time, pickle
from fractions import Fraction
from basics import cx, ALPHA, leaders_below, T_set, is_solid, NMAX

L3 = math.log(3)
A = float(ALPHA)

def tensor(f, g):
    r1, c1 = f; r2, c2 = g
    out = [0] * (1 << (r1 + r2))
    for m1, a in enumerate(c1):
        if a:
            for m2, b in enumerate(c2):
                if b:
                    out[m1 | (m2 << r1)] += a * b
    return (r1 + r2, tuple(out))

def addvar(f, b):
    """f (x) x_{r+1} + b"""
    r, c = f
    out = [0] * (1 << (r + 1))
    for m, a in enumerate(c):
        out[m | (1 << r)] = a
    out[0] += b
    return (r + 1, tuple(out))

def scale(v, f):
    r, c = f
    return (r, tuple(v * a for a in c))

PERMS = {r: list(itertools.permutations(range(r))) for r in range(0, 6)}
def canon(f):
    r, c = f
    best = None
    for p in PERMS[r]:
        out = [0] * (1 << r)
        for m, a in enumerate(c):
            nm = 0
            for i in range(r):
                if m >> i & 1:
                    nm |= 1 << p[i]
            out[nm] = a
        t = tuple(out)
        if best is None or t < best:
            best = t
    return (r, best)

def f_at_ones(f):
    return sum(f[1])

def d0(f, C):
    """minimal defect delta_{f,C}(0,...,0) = C - 3 log3 f(1,..,1)"""
    return C - 3 * math.log(f_at_ones(f)) / L3

def dsup(f, C):
    """delta(f,C) = C - 3 log3 (leading coeff)"""
    return C - 3 * math.log(f[1][-1]) / L3

def add(S, f, C):
    k = canon(f)
    if k not in S or S[k] > C:
        S[k] = C

def build(kmax, Bset, T, prune_recursive, keep_lit=None):
    """Return dict level -> {canon poly: C}.
    prune_recursive: drop pairs at level i with d0 >= i*alpha before using them (covering-preserving).
    keep_lit: if given (dict level->cut), keep at level i only pairs with d0 < cut[i] (exactness-preserving
    cut computed so that no pair of the final filtered literal set is lost)."""
    S = {}
    S[1] = {}
    for N in Bset:
        add(S[1], (0, (N,)), cx(N))
    for lev in range(2, kmax + 1):
        k = lev - 1
        new = {}
        def src(i):
            d = S[i]
            return [((kk[0], kk[1]), C) for kk, C in d.items()]
        # (1)
        if lev == 2:
            s1 = src(1)
            for (f1, C1) in s1:
                for (f2, C2) in s1:
                    add(new, tensor(f1, f2), C1 + C2)
                    for (f3, C3) in s1:
                        add(new, tensor(tensor(f1, f2), f3), C1 + C2 + C3)
        else:
            for i in range(2, k + 1):
                j = k + 2 - i
                if not (2 <= j <= k) or j < i:
                    continue  # (i,j) and (j,i) give the same pairs up to renaming
                si, sj = src(i), src(j)
                cut = keep_lit.get(lev) if keep_lit else None
                if cut is not None:
                    # d0 is additive under tensor; prune combos with d0 sum >= cut (d0 >= 0 always)
                    si2 = sorted(((d0(f, C), f, C) for f, C in si), key=lambda t: t[0])
                    sj2 = sorted(((d0(f, C), f, C) for f, C in sj), key=lambda t: t[0])
                    for da, f, C in si2:
                        if da >= cut + 1e-9: break
                        for db, g, D in sj2:
                            if da + db >= cut + 1e-9: break
                            add(new, tensor(f, g), C + D)
                else:
                    for f, C in si:
                        for g, D in sj:
                            add(new, tensor(f, g), C + D)
        # (2),(3)
        thr = lev * A + 3 * math.log(2) / L3
        bs = [b for b in range(1, 50) if cx(b) < thr and is_solid(b)]
        assert max(bs) < 49
        for f, C in src(k):
            for b in bs:
                g = addvar(f, b)
                add(new, g, C + cx(b))
                for v in Bset:
                    add(new, scale(v, g), C + cx(b) + cx(v))
        # (4),(5)
        for n in T:
            add(new, (0, (n,)), cx(n))
            for v in Bset:
                add(new, (0, (v * n,)), cx(v * n))
        S[lev] = new
        sys.stderr.write('level %d: %d pairs (deduped), bs=%s\n' % (lev, len(new), bs))
        if prune_recursive:
            S[lev] = {kk: C for kk, C in new.items() if d0(kk, C) < lev * A - 1e-12 or abs(d0(kk, C) - lev * A) < 1e-9}
            sys.stderr.write('   after pruning d0>=%.2f: %d\n' % (lev * A, len(S[lev])))
    return S

def filt(Sl, cut):
    out = {}
    for kk, C in Sl.items():
        v = d0(kk, C)
        if abs(v - cut) < 1e-9:
            raise RuntimeError('borderline d0 %r %r' % (kk, C))
        if v < cut:
            out[kk] = C
    return out

if __name__ == '__main__':
    Bset = [m for m, d in leaders_below(ALPHA, 10**6) if d < A]
    T, _ = T_set(ALPHA)
    print('|B|', len(Bset), '|T|', len(T))
    kmax = int(sys.argv[1])
    mode = sys.argv[2]
    t = time.time()
    if mode == 'rec':
        S = build(kmax, Bset, T, prune_recursive=True)
    elif mode == 'lit':
        # literal sets, deduped; at level 4 restrict to what can matter for d0 < 4 alpha
        S = build(kmax, Bset, T, prune_recursive=False)
    elif mode == 'litcut':
        # exact literal-then-filter: keep level i pairs with d0 < cut_i where cut_kmax = kmax*alpha
        # and cut_i = cut_{i+1} + (3log3 2 - 1) (max possible decrease of d0 through f(x)x+1 / v(f x + b))
        cut = {kmax: kmax * A}
        for i in range(kmax - 1, 0, -1):
            cut[i] = cut[i + 1] + (3 * math.log(2) / L3 - 1) + 1e-9
        S = build(kmax, Bset, T, prune_recursive=False, keep_lit=cut)
    print('time', time.time() - t)
    for lev in sorted(S):
        F = filt(S[lev], lev * A)
        print('level', lev, 'pairs', len(S[lev]), 'with d0 < %.2f:' % (lev * A), len(F),
              'by degree', {r: sum(1 for kk in F if kk[0] == r) for r in range(lev)})
        with open('S%d_%s.pkl' % (lev, mode), 'wb') as fh:
            pickle.dump(F, fh)

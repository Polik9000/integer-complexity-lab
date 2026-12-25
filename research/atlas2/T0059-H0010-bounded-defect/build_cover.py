"""T0059: Altman's covering S_{k,alpha}, built literally from the proof of Theorem 4.10 of
H. Altman, "Integer complexity and well-ordering", Michigan Math. J. 64 (2015); arXiv:1310.2894v2
(PDF SHA-256 fd855da5...1dfe), pp. 13-14.  Items of the construction of S_{k+1,alpha}:
  (1) k+1 = 2: f1 (x) f2 and f1 (x) f2 (x) f3 for f_l in S_{1,alpha};
      k+1 > 2: f (x) g for f in S_{i,alpha}, g in S_{j,alpha}, 2 <= i, j <= k, i + j = k + 2;
  (2) (f (x) x1 + b, C + ||b||) for (f, C) in S_{k,alpha} and every solid b with ||b|| < (k+1) alpha + 3 log_3 2;
  (3) (v (f (x) x1 + b), C + ||b|| + ||v||) for the same f, b and v in B_alpha;
  (4) (n, ||n||) for n in T_alpha;   (5) (v n, ||v n||) for n in T_alpha, v in B_alpha;
and S_{1,alpha} = {(N, ||N||) : N in B_alpha}.  B_alpha = leaders with delta < alpha (Def. 2.5); T_alpha (Def. 2.8) = 1
together with the m-irreducible n with 1/(n-1) > 3^((1-alpha)/3) - 1 that do not satisfy ||n|| = ||n-b|| + ||b|| for any
solid b with 1 < b <= n/2.  Every leader N with delta(N) < k alpha is efficiently 3-represented by a pair of S_{k,alpha}
(Def. 4.6: N = f(3^n1, ..., 3^nr) and ||N|| = C + 3 (n1 + ... + nr)).

Pairs are low-defect trees in the format of T0015 ldp.py: (K, ((sub, c), ...)) is K * prod (sub * x + c).  Duplicates
of the same polynomial up to renaming of variables keep the smallest C.  Justification (Prop. 4.5): if (f, C) and
(f, C') are both built and C' > C, then ||f(3^e)|| <= C + 3 sum e < C' + 3 sum e, so (f, C') efficiently represents
nothing; every later operation depends only on the polynomial and adds to C, so each descendant of (f, C') is dominated
by the same descendant of (f, C) in the same way.  The output keeps only pairs whose minimal defect delta_{f,C}(0,...,0)
is < k alpha (the defect function increases in every variable, so the others represent no number of defect < k alpha).

PRUNING (at every level).  delta_min(f, C) := delta_{f,C}(0, ..., 0) = C - 3 log_3 f(1, ..., 1) is the minimum of the
defect function.  A pair with f(1,...,1) >= 3 and delta_min >= k alpha is dropped: every pair built from it by items
(1)-(3) has delta_min at least as large, because delta_min(f (x) g) = delta_min(f) + delta_min(g), delta_min(v h) =
delta_min(h) + delta(v), and delta_min(f (x) x + b) - delta_min(f) = ||b|| - 3 log_3(1 + b/f(1)) > 0 for f(1) >= 3 and
solid b (b = 1: 1 - 3 log_3(4/3) > 0; b >= 2: ||b|| >= 3 log_3 b > 3 log_3(1 + b/3)), and descendants again have value
>= 3 at (1, ..., 1).  This uses delta_min(g) >= 0 for every built pair (Prop. 4.5 at e = 0 and ||m|| >= 3 log_3 m) and
delta(v) >= 0.  So the final set still covers every leader of defect < k alpha.  --no-prune switches this off.
The product loop (levels >= 3) additionally stops as soon as delta_min(f) + delta_min(g) >= k alpha (exact: delta_min is
additive under (x)); this cut is kept even with --no-prune.  It never drops a product with f(1,...,1) * g(1,...,1) < 3,
because the only pairs with value < 3 at (1,...,1) are (1, 1), (2, 2) and (x + 1, 2), with delta_min <= 1, and k alpha > 2
whenever the product loop runs (asserted below).

Comparisons delta(n) < alpha and the T_alpha size condition are done in exact integer arithmetic (alpha = p/q).
Usage: python3 build_cover.py K P Q OUT.txt [--cross COST.BIN] [--no-prune] [--count]
"""
import math, os, sys, itertools
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..'))
from algorithms.exact_table import complexity_table

L3 = math.log(3)


def delta_lt(C, n, p, q):
    """exact test of C - 3 log_3 n < p/q  <=>  3^(qC - p) < n^(3q)"""
    e = q * C - p
    return e < 0 or 3 ** e < n ** (3 * q)


def basic_sets(p, q):
    """exact table C, B_alpha, T_alpha and solids_for(level) for alpha = p/q (also used by tests/test_t0059_cover_sets.py)"""
    alpha = Fraction(p, q)
    assert 0 < alpha < 1
    # Lemma W1 (T0031): leaders with delta < alpha are <= 512 or of the form 3^j + 1 with 3^j < 3/((1-alpha) ln 3);
    # elements of T_alpha are < 1 + 3/((1-alpha) ln 3).
    tb = 1 + 3 / ((1 - float(alpha)) * L3)
    bmax = max(512, int(tb) + 2)
    tmax = int(tb) + 2
    NMAX = 4 * max(bmax, 512) * tmax + 10
    cx = complexity_table(NMAX)
    C = lambda n: cx[n]

    def leader(n):
        return n % 3 != 0 or C(n) < C(n // 3) + 3
    B = [n for n in range(2, bmax + 1) if leader(n) and delta_lt(C(n), n, p, q)]
    # check the W1 size bound: no leader with delta < alpha in (bmax, 3 bmax] either
    assert not any(leader(n) and delta_lt(C(n), n, p, q) for n in range(bmax + 1, 3 * bmax + 1))

    solid_cache = {}
    def solid(b):
        if b not in solid_cache:
            solid_cache[b] = all(C(a) + C(b - a) != C(b) for a in range(1, b // 2 + 1))
        return solid_cache[b]
    def m_irreducible(n):
        a = 2
        while a * a <= n:
            if n % a == 0 and C(a) + C(n // a) == C(n):
                return False
            a += 1
        return True
    def t_size(n):          # 1/(n-1) > 3^((1-alpha)/3) - 1  <=>  (n/(n-1))^(3q) > 3^(q-p)
        return n == 1 or n ** (3 * q) > 3 ** (q - p) * (n - 1) ** (3 * q)
    T = [1] + [n for n in range(2, tmax + 50) if t_size(n) and m_irreducible(n)
               and not any(solid(b) and C(n) == C(n - b) + C(b) for b in range(2, n // 2 + 1))]
    assert all(t_size(n) for n in T) and not t_size(tmax + 49)

    def solids_for(level):  # solid b with ||b|| < level*alpha + 3 log_3 2  (level = k+1 of the construction)
        lim = float(level * alpha) + 3 * math.log(2) / L3
        cmax = math.ceil(lim) - 1 if abs(lim - round(lim)) > 1e-9 else round(lim) - 1
        return [b for b in range(1, int(3 ** (cmax / 3)) + 2) if C(b) <= cmax and solid(b)]
    return dict(alpha=alpha, cx=cx, NMAX=NMAX, C=C, B=B, T=T, solids_for=solids_for)


def main():
    k, p, q, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    assert k >= 1
    bs = basic_sets(p, q)
    alpha, cx, NMAX, C, B, T, solids_for = (bs[x] for x in ('alpha', 'cx', 'NMAX', 'C', 'B', 'T', 'solids_for'))
    if '--cross' in sys.argv:                       # second implementation: the C table of EXP-0011
        import mmap
        fh = open(sys.argv[sys.argv.index('--cross') + 1], 'rb')
        mm = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
        bad = sum(1 for n in range(1, NMAX + 1) if mm[n] != cx[n])
        print('cross-check with cost.bin on [1, %d]: %d mismatches' % (NMAX, bad))
        assert bad == 0
    print('alpha = %s, k = %d, k alpha = %s' % (alpha, k, k * alpha))
    print('B_alpha (%d):' % len(B), B)
    print('T_alpha (%d):' % len(T), T)

    const = lambda n: (n, ())
    def mul(a, b):
        return (a[0] * b[0], tuple(sorted(a[1] + b[1])))
    def lin(t, c):
        return (1, ((t, c),))
    def scale(t, v):
        return (t[0] * v, t[1])
    def ev1(t):
        r = t[0]
        for sub, c in t[1]:
            r *= ev1(sub) + c
        return r
    def poly(t):
        """expand a tree to {variable bitmask: coefficient}, variables numbered in DFS order"""
        res, nv = _poly(t, 0)
        return res, nv
    def _poly(t, base):
        cur = {0: t[0]}; nv = 0
        for sub, c in t[1]:
            sp, snv = _poly(sub, base + nv)
            var = base + nv + snv
            lin_p = {m | (1 << var): co for m, co in sp.items()}
            lin_p[0] = lin_p.get(0, 0) + c
            new = {}
            for m1, c1 in cur.items():
                for m2, c2 in lin_p.items():
                    new[m1 | m2] = new.get(m1 | m2, 0) + c1 * c2
            cur = new; nv += snv + 1
        return cur, nv
    def key(t):
        """canonical form of the polynomial (up to renaming variables): sorted coefficient pattern over all
        variable permutations (degree <= 3 here)"""
        pl, d = poly(t)
        best = None
        for perm in itertools.permutations(range(d)):
            items = []
            for m, c in pl.items():
                mm = 0
                for i in range(d):
                    if (m >> i) & 1: mm |= 1 << perm[i]
                items.append((mm, c))
            items = tuple(sorted(items))
            if best is None or items < best: best = items
        return (d, best)
    def dmin(t, Cc):
        return Cc - 3 * math.log(ev1(t)) / L3

    COUNT_ONLY = '--count' in sys.argv
    PRUNE = '--no-prune' not in sys.argv
    nprod = [0]
    S = {1: {}}
    def add(level, t, Cc):
        if PRUNE and ev1(t) >= 3 and dmin(t, Cc) >= target + 1e-9:
            return          # neither it nor any descendant can represent a number of defect < k alpha (see PRUNING)
        kk = key(t)
        old = S[level].get(kk)
        if old is None or Cc < old[1]:
            S[level][kk] = (t, Cc)
    target = float(k * alpha)
    for N in B:
        add(1, const(N), C(N))
    for lev in range(2, k + 1):
        S[lev] = {}
        prev = list(S[lev - 1].values())
        if lev == 2:
            s1 = [t for t, _ in prev]
            for r in (2, 3):
                for combo in itertools.combinations_with_replacement(s1, r):
                    t = combo[0]
                    for u in combo[1:]: t = mul(t, u)
                    add(2, t, sum(C(u[0]) for u in combo))
        else:
            assert target > 2       # the product-loop cut below relies on it (see docstring)
            for i in range(2, lev):
                j = lev + 1 - i
                if not (2 <= j <= lev - 1) or i > j: continue
                A = sorted(S[i].values(), key=lambda x: dmin(*x))
                Bl = sorted(S[j].values(), key=lambda x: dmin(*x))
                dB = [dmin(*x) for x in Bl]
                for (f, Cf) in A:
                    df = dmin(f, Cf)
                    for idx, (g, Cg) in enumerate(Bl):
                        if df + dB[idx] >= target + 1e-9:
                            break       # sorted: the rest has even larger delta_min (product: exact sum)
                        if COUNT_ONLY and lev == k:
                            nprod[0] += 1
                            continue
                        add(lev, mul(f, g), Cf + Cg)
        sol = solids_for(lev)
        print('level %d: solid b with ||b|| < %d alpha + 3 log_3 2: %s' % (lev, lev, sol))
        for (f, Cf) in prev:
            for b in sol:
                t = lin(f, b)
                add(lev, t, Cf + C(b))
                for v in B:
                    add(lev, scale(t, v), Cf + C(b) + C(v))
        for n in T:
            add(lev, const(n), C(n))
            for v in B:
                add(lev, const(v * n), C(v * n))
        print('level %d: %d distinct pairs' % (lev, len(S[lev])), flush=True)
        if COUNT_ONLY and lev == k:
            print('level %d: %d products not materialized (count only)' % (lev, nprod[0]))
            return
    fin = [(t, Cc) for t, Cc in S[k].values() if dmin(t, Cc) < target + 1e-9]
    print('final S_{%d,%s}: %d pairs with delta_min < %s' % (k, alpha, len(fin), k * alpha))
    sys.path.insert(0, os.path.join(HERE, '..', 'T0015-alg8-certificate'))
    from ldp import fmt
    with open(out, 'w') as fo:
        for t, Cc in sorted(fin, key=lambda x: (dmin(*x), fmt(x[0]))):
            fo.write('%s : %d\n' % (fmt(t), Cc))


if __name__ == '__main__':
    main()

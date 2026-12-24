"""T0024: H-0008 (K(n) <= 2 delta_st(n) - 2 for unstable n != 1) for all n with delta_st(n) < K delta(2), via a covering S_K.
If n is unstable, m = 3^{K(n)} n is a leader with delta(m) = delta_st(n), efficiently represented as m = f(3^{e_1},...)
(no factor 3^i: a leader cannot carry it), and K(n) <= nu3(m).  For a region (variables L "large" with e_i > E, the
others fixed in [0, E]): f(3^e) = P_0(small) + sum_{S != 0} 3^{sum_{i in S} e_i} P_S(small) with P_0(small) > 0 (positive
constant terms); if v := nu3(P_0(small)) <= E then nu3(m) = v exactly; otherwise the region is refined (larger E) or, if
L is empty, v is exact anyway.  delta(m) >= delta_{f,C}(small, large = E+1) (TCS Prop. 2.14).  The check:
nu3 <= 2 delta_min - 2 whenever nu3 >= 1, in every region of every pair.  Reports violations (as candidate regions)."""
import math, os, sys, itertools, mmap
_f = open(os.environ.get('ICL_COST_BIN', 'cost.bin'), 'rb'); TAB = mmap.mmap(_f.fileno(), 0, access=mmap.ACCESS_READ); NT = len(TAB) - 1
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T0015-alg8-certificate'))
from ldp import parse_line, t_poly, fmt, t_degree, t_eval, t_cost
import ubsearch                                  # T0021: upper bounds by decompositions down to the table
def cost_ub(n):
    """an upper bound for C(n) (table, or 3-adic split + ubsearch, else None)"""
    if n <= NT: return TAB[n]
    w = v3(n); r = n // 3**w
    if r <= NT: return 3 * w + TAB[r]
    return None
def not_efficient_point(m, cost_pair):
    """True if m has a representation cheaper than cost_pair, or m/3 is cheap enough that m is not a leader."""
    ub = cost_ub(m)
    if ub is not None and ub < cost_pair: return True
    if m % 3 == 0:
        ub3 = cost_ub(m // 3)
        if ub3 is not None and ub3 + 3 <= cost_pair: return True
    # ubsearch for m/3 with budget cost_pair - 3 (non-leader certificate)
    if m % 3 == 0:
        ubsearch.fail.clear()
        if ubsearch.search(m // 3, cost_pair - 3): return True
    return False
L3 = math.log(3)
def v3(n):
    v = 0
    while n % 3 == 0: n //= 3; v += 1
    return v
def irrelevant_region(poly, Lmask, small, ev, nu, P0, C, E=None):
    """True if the region cannot contain an efficient representation of a leader (proved by a cheaper expression)."""
    if not Lmask:                                   # a single number m = P0
        m = P0; esum0 = sum(ev.values())
        if m == 3: return True                      # n = 1, the exception in H-0008
        if m <= NT:
            eff = TAB[m] == C + 3 * esum0
            leader = m % 3 != 0 or TAB[m] < TAB[m // 3] + 3
            return not (eff and leader)
        return not_efficient_point(m, C + 3 * esum0)
    if bin(Lmask).count('1') == 1:
        assert E is not None and nu <= E   # test 4 needs e_x >= E + 1 > nu (the caller skips nu > E)
        # one large variable x: m = P_0 + x P_x; if 3^nu | P_x, then m = 3^nu (c0 + c1 x),
        # C(m) <= 3 nu + C(c0) + C(c1) + 3 e_x, and C(m/3) + 3 <= the same bound
        Px = 0
        for mm, c in poly.items():
            if mm & Lmask:
                v = c
                for i in small:
                    if (mm >> i) & 1: v *= 3**ev[i]
                Px += v
        # in the region e_x > E >= nu, so m = 3^nu (c0 + P_x 3^(e_x - nu)) with c0 = P_0 / 3^nu:
        # C(m) <= C(c0) + C(P_x) + 3 e_x and C(m/3) + 3 <= 3(nu-1) + C(c0) + C(P_x) + 3(e_x - nu) + 3, the same bound;
        # if it is at most the pair cost C + 3(sum small + e_x), the point is not an efficient representation of a leader
        # with g = gcd(c0, P_x): m = 3^nu g (c0/g + (P_x/g) 3^(e_x - nu)), C(m) <= C(g) + C(c0/g) + C(P_x/g) + 3 e_x
        c0 = P0 // 3**nu
        for g in sorted({1, math.gcd(c0, Px)}):
            us = [cost_ub(g) if g > 1 else 0, cost_ub(c0 // g), cost_ub(Px // g)]
            if None not in us and sum(us) <= C + 3 * sum(ev.values()): return True
    return False
def factor_nonleader(t, C, Lmask, ev):
    """Root t = K * prod(children).  If some factor whose variables are all small has a value v divisible by 3, then
    m/3 = (v/3) * (other factors) and C(m/3) + 3 <= C'(v/3) + 3 + sum_{other} (t_cost(other) + 3 sum e_other), where
    C'(1) = 0.  If this is <= C + 3 sum e (the pair cost), an efficient representation would make m a non-leader."""
    K, ch = t
    cx = lambda n: (TAB[n] if n <= NT else None)
    factors = []                                    # (value or None, t_cost, var indices)
    idx = 0
    if K > 1: factors.append((K, cx(K), []))
    for sub, c in ch:
        nv = 1 + t_degree(sub)
        vars_ = list(range(idx, idx + nv)); idx += nv
        tc = t_cost((1, ((sub, c),)), cx)
        if all(not (Lmask >> i) & 1 for i in vars_):
            val = t_eval((1, ((sub, c),)), iter([3**ev[i] for i in vars_]))
        else:
            val = None
        factors.append((val, tc, vars_))
    if any(f[1] is None for f in factors): return False
    for a, (val, tc, vars_) in enumerate(factors):
        if val is None or val % 3: continue
        q = val // 3
        cq = 0 if q == 1 else cost_ub(q)
        if cq is None: continue
        others = sum(f[1] for b, f in enumerate(factors) if b != a)
        esum_f = sum(ev[i] for i in vars_)          # the chosen factor has only small variables
        if cq + 3 + others <= C + 3 * esum_f: return True
    return False
def pair_check(t, C, E):
    """returns (worst slack, region, unresolved) with slack = (2 delta_min - 2) - nu3 over relevant regions with nu3 >= 1."""
    poly, d = t_poly(t)
    worst = 1e9; arg = None; unresolved = 0
    for Lmask in range(1 << d):
        small = [i for i in range(d) if not (Lmask >> i) & 1]
        for vals in itertools.product(range(E + 1), repeat=len(small)):
            ev = dict(zip(small, vals))
            P0 = 0
            for m, c in poly.items():
                if m & Lmask: continue
                v = c
                for i in small:
                    if (m >> i) & 1: v *= 3**ev[i]
                P0 += v
            nu = v3(P0)
            if Lmask and nu > E:
                unresolved += 1; continue
            if nu == 0: continue
            x = [3**ev[i] if i in ev else 3**(E + 1) for i in range(d)]
            fx = 0
            for m, c in poly.items():
                v = c
                for i in range(d):
                    if (m >> i) & 1: v *= x[i]
                fx += v
            esum = sum(ev.values()) + (E + 1) * bin(Lmask).count('1')
            delta = C + 3 * esum - 3 * math.log(fx) / L3
            slack = (2 * delta - 2) - nu
            if slack < 0 and (irrelevant_region(poly, Lmask, small, ev, nu, P0, C, E) or factor_nonleader(t, C, Lmask, ev)): continue
            if slack < worst: worst, arg = slack, (Lmask, vals, nu, round(delta, 4))
    return worst, arg, unresolved
if __name__ == '__main__':
    pairs = [parse_line(l.strip()) for l in open(sys.argv[1]) if l.strip() and ' : ' in l]
    res = []
    for t, C in pairs:
        best = None
        d = t_poly(t)[1]
        for E in (2, 4, 8, 12, 16, 24):
            if d * math.log(E + 2) > 16: break
            w, arg, un = pair_check(t, C, E)
            best = (w, E, arg) if un == 0 else (w, E, arg, 'unresolved %d' % un)
            if un == 0 and w >= 0: break
        res.append((best[0], fmt(t), C) + best[1:])
    res.sort()
    bad = [r for r in res if r[0] < 0]; unres = [r for r in res if len(r) > 5]
    print('pairs', len(pairs), 'min slack', round(res[0][0], 4), 'violating pairs', len(bad), 'pairs with unresolved regions', len(unres))
    for r in res[:12]: print(r)
    sys.exit(1 if bad or unres else 0)

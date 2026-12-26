"""Independent solver for the system (Sigma) over a covering file.

    f(3^e) = 3^J (3^(p+q) + 3^p + 11),   C + 3 sum(e) <= 3(p+q) + 3J + 3 + extra,
    e in N^d, p >= 3, q >= 1, J = 0 (mode a) or J >= 1 (mode lead).

Method (written from scratch, does not use expsolve.py / stab_r2.py / check_alg7.py):

 (1) Ordering cases.  For d <= 3 every e in N^d is covered by: a permutation (a,b,c) sorting
     e_a <= e_b <= e_c and, for d = 3, case I (e_c >= e_a + e_b) or case II (e_c < e_a + e_b),
     with orthant parameters
        d=1: e_a = u
        d=2: e_a = u, e_b = u + v
        d=3 I : e_a = u, e_b = u+v, e_c = 2u+v+z
        d=3 II: e_a = w+1+y, e_b = w+1+y+v, e_c = 2w+1+y+v
     In each case the 2^d subset sums are a fixed weak chain whose consecutive differences are
     nonnegative integer combinations of the parameters (asserted at run time).
 (2) Scale split.  H = least integer with 3^H > f(1).  Every parameter is either small
     (a value in [0, H-1], enumerated) or big (H + t with a symbolic t >= 0).  Then every
     consecutive gap of the chain (restricted to supp f) is either a known constant < H or
     is >= H for all t >= 0 (a gap containing a big parameter has constant part >= H).
 (3) Cluster lemma.  If a gap between consecutive LHS exponents w_j < w_{j+1} is >= H, the part
     of f(3^e) below it is <= f(1) 3^{w_j} < 3^{w_{j+1}}, hence equals n mod 3^{w_{j+1}}, i.e. the
     sum of the atoms of n = 2*3^J + 3^{J+2} + 3^{J+p} + 3^{J+p+q} lying below w_{j+1}.  So the
     LHS clusters (maximal runs with gaps < H) carry the atoms in consecutive nonempty runs,
     cluster value = run sum.  Conversely, if every cluster value equals its run sum the
     equation holds.  Cluster values divided by 3^{base} are known integers in each case.
 (4) Matching a cluster to a run fixes J (cluster 1), internal gaps (p or q) from the digits,
     and alignment equations base_c + nu_3(V_c) = position of the run's first atom.  This gives
     p, q affine in t and possibly one linear equation on t; plus t >= 0, p >= 3, q >= 1, cost.
"""
import os, sys, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'T0015-alg8-certificate'))
from ldp import parse_line, t_poly


def nu3(n):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def tdigits(n):
    """nonzero ternary digits as list of (pos, digit), increasing pos"""
    out = []
    pos = 0
    while n:
        n, r = divmod(n, 3)
        if r:
            out.append((pos, r))
        pos += 1
    return out


ATOM_COEF = (2, 1, 1, 1)


def match_run(V, i0, i1):
    """V = cluster value / 3^base.  Run = atoms i0..i1.  Return (nu, {'p':..,'q':..}) or None."""
    nu = nu3(V)
    W = V // 3 ** nu
    dg = tdigits(W)
    if len(dg) != i1 - i0 + 1:
        return None
    det = {}
    for k, i in enumerate(range(i0, i1 + 1)):
        if dg[k][1] != ATOM_COEF[i]:
            return None
        if k > 0:
            diff = dg[k][0] - dg[k - 1][0]
            if i == 1:
                if diff != 2:
                    return None
            elif i == 2:
                det['p'] = diff + 2      # rel(A2) - rel(A1) = p - 2 >= 1  -> p >= 3
            elif i == 3:
                det['q'] = diff          # >= 1
    assert dg[0][0] == 0
    return nu, det


def compositions(n_atoms, k):
    """split atoms 0..n_atoms-1 into k consecutive nonempty runs"""
    for cuts in itertools.combinations(range(1, n_atoms), k - 1):
        b = (0,) + cuts + (n_atoms,)
        yield [(b[j], b[j + 1] - 1) for j in range(k)]


# affine forms: (const, (c_0, ..., c_{r-1}))
def aff_add(x, y):
    return (x[0] + y[0], tuple(a + b for a, b in zip(x[1], y[1])))


def aff_sub(x, y):
    return (x[0] - y[0], tuple(a - b for a, b in zip(x[1], y[1])))


def aff_scale(x, s):
    return (x[0] * s, tuple(a * s for a in x[1]))


def aff_const(c, r):
    return (c, (0,) * r)


def cases(d):
    """yield (name, nparams, func(params as affine)->list of e_rank affine, chain of rank-subsets)"""
    if d == 0:
        yield ('d0', 0, lambda P: [], [()])
    elif d == 1:
        yield ('d1', 1, lambda P: [P[0]], [(), (0,)])
    elif d == 2:
        yield ('d2', 2, lambda P: [P[0], aff_add(P[0], P[1])], [(), (0,), (1,), (0, 1)])
    elif d == 3:
        def fI(P):
            u, v, z = P
            ea = u
            eb = aff_add(u, v)
            ec = aff_add(aff_add(aff_scale(u, 2), v), z)
            return [ea, eb, ec]
        yield ('d3I', 3, fI, [(), (0,), (1,), (0, 1), (2,), (0, 2), (1, 2), (0, 1, 2)])

        def fII(P):
            w, y, v = P
            r = len(w[1])
            one = aff_const(1, r)
            ea = aff_add(aff_add(w, one), y)
            eb = aff_add(ea, v)
            ec = aff_add(eb, w)
            return [ea, eb, ec]
        yield ('d3II', 3, fII, [(), (0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)])
    else:
        raise ValueError(d)


def solve_pair(poly, d, C, mode, extra=0):
    """Return list of families.  Each family: dict with J, e (list of affine in t), p, q (affine),
    eqs (list of affine == 0), ineqs (list of affine >= 0, besides t >= 0), slack (affine), info."""
    f1 = sum(poly.values())
    H = 0
    while 3 ** H <= f1:
        H += 1
    fams = []
    for cname, npar, efun, chain in cases(d):
        for perm in itertools.permutations(range(d)):
            # perm[rank] = actual variable index
            for choice in itertools.product(range(H + 1), repeat=npar):
                # choice value H means big
                bigs = [j for j in range(npar) if choice[j] == H]
                r = len(bigs)
                P = []
                for j in range(npar):
                    if choice[j] < H:
                        P.append(aff_const(choice[j], r))
                    else:
                        co = [0] * r
                        co[bigs.index(j)] = 1
                        P.append((H, tuple(co)))
                erank = efun(P)
                e = [None] * d
                for rk in range(d):
                    e[perm[rk]] = erank[rk]
                if any(x[0] < 0 for x in e):
                    raise AssertionError
                # chain restricted to support
                seq = []
                for rs in chain:
                    mask = 0
                    for rk in rs:
                        mask |= 1 << perm[rk]
                    c = poly.get(mask, 0)
                    if c:
                        E = aff_const(0, r)
                        for rk in rs:
                            E = aff_add(E, erank[rk])
                        seq.append((mask, c, E))
                # clusters
                clusters = [[seq[0]]]
                for k in range(1, len(seq)):
                    diff = aff_sub(seq[k][2], seq[k - 1][2])
                    assert all(x >= 0 for x in diff[1]) and diff[0] >= 0, (cname, diff)
                    if diff[0] >= H:
                        clusters.append([seq[k]])
                    else:
                        assert all(x == 0 for x in diff[1])
                        clusters[-1].append(seq[k])
                kcl = len(clusters)
                if kcl > 4:
                    continue
                assert seq[0][0] == 0 and seq[0][2] == aff_const(0, r)
                bases = []
                vals = []
                for cl in clusters:
                    b = cl[0][2]
                    V = 0
                    for mask, c, E in cl:
                        o = aff_sub(E, b)
                        assert all(x == 0 for x in o[1])
                        V += c * 3 ** o[0]
                    bases.append(b)
                    vals.append(V)
                for runs in compositions(4, kcl):
                    ms = []
                    ok = True
                    for (i0, i1), V in zip(runs, vals):
                        m = match_run(V, i0, i1)
                        if m is None:
                            ok = False
                            break
                        ms.append(m)
                    if not ok:
                        continue
                    J = ms[0][0]
                    if mode == 'a' and J != 0:
                        continue
                    if mode == 'lead' and J < 1:
                        continue
                    pform = None
                    qform = None
                    eqs = []
                    for c, ((i0, i1), (nu, det)) in enumerate(zip(runs, ms)):
                        if 'p' in det:
                            pform = aff_const(det['p'], r)
                        if 'q' in det:
                            qform = aff_const(det['q'], r)
                    for c, ((i0, i1), (nu, det)) in enumerate(zip(runs, ms)):
                        if c == 0:
                            continue
                        pos = aff_add(bases[c], aff_const(nu, r))  # absolute position of first atom
                        if i0 == 1:
                            eqs.append(aff_sub(pos, aff_const(J + 2, r)))
                        elif i0 == 2:
                            assert pform is None
                            pform = aff_sub(pos, aff_const(J, r))
                        elif i0 == 3:
                            pass
                        else:
                            raise AssertionError
                    for c, ((i0, i1), (nu, det)) in enumerate(zip(runs, ms)):
                        if c > 0 and i0 == 3:
                            pos = aff_add(bases[c], aff_const(nu, r))
                            assert qform is None
                            qform = aff_sub(aff_sub(pos, aff_const(J, r)), pform)
                    assert pform is not None and qform is not None
                    sume = aff_const(0, r)
                    for x in e:
                        sume = aff_add(sume, x)
                    slack = aff_sub(aff_const(3 * J + 3 + extra - C, r),
                                    aff_sub(aff_scale(sume, 3), aff_scale(aff_add(pform, qform), 3)))
                    ineqs = [aff_sub(pform, aff_const(3, r)), aff_sub(qform, aff_const(1, r)), slack]
                    fams.append(dict(J=J, e=e, p=pform, q=qform, eqs=eqs, ineqs=ineqs, slack=slack,
                                     r=r, info=(cname, perm, choice, runs, H)))
    return fams


def feasible_points(fam, tmax):
    """all t in [0,tmax]^r satisfying eqs and ineqs"""
    r = fam['r']
    pts = []
    for t in itertools.product(range(tmax + 1), repeat=r):
        def ev(a):
            return a[0] + sum(x * y for x, y in zip(a[1], t))
        if all(ev(a) == 0 for a in fam['eqs']) and all(ev(a) >= 0 for a in fam['ineqs']):
            pts.append(t)
    return pts


def ev(a, t):
    return a[0] + sum(x * y for x, y in zip(a[1], t))


def analyse(fam):
    """Exact feasibility for t in N^r.  Equations must have coefficients of one sign (then the
    coordinates they involve are bounded and enumerated).  After substitution, an inequality
    a >= 0 with all coefficients on free coordinates >= 0 is satisfiable by increasing them; an
    inequality with some negative coefficient on a free coordinate is reported UNHANDLED unless
    all its free coefficients are <= 0 and it already fails at the minimum (then empty)."""
    r = fam['r']
    eqs, ineqs = fam['eqs'], fam['ineqs']
    neqs = []
    for a in eqs:
        if any(x < 0 for x in a[1]):
            if all(x <= 0 for x in a[1]):
                a = (-a[0], tuple(-x for x in a[1]))
            else:
                return ('UNHANDLED', 'mixed-sign equation %r' % (a,))
        neqs.append(a)
    bounded = set()
    for a in neqs:
        for i, x in enumerate(a[1]):
            if x > 0:
                bounded.add(i)
    bvars = sorted(bounded)
    lim = max([abs(a[0]) for a in neqs] + [0])
    free = [i for i in range(r) if i not in bounded]
    sols = []
    for vals in itertools.product(range(lim + 1), repeat=len(bvars)):
        t = [0] * r
        for i, v in zip(bvars, vals):
            t[i] = v
        if not all(ev(a, t) == 0 for a in neqs):
            continue
        ok = True
        for a in ineqs:
            fc = [a[1][i] for i in free]
            if all(x >= 0 for x in fc):
                if ev(a, t) >= 0 or any(x > 0 for x in fc):
                    continue
                ok = False
                break
            if all(x <= 0 for x in fc):
                if ev(a, t) < 0:
                    ok = False
                    break
            return ('UNHANDLED', 'negative free coefficient %r at %r' % (a, t))
        if ok:
            sols.append((tuple(t), free))
    if not sols:
        return ('empty', None)
    if not free:
        return ('finite', sols)
    return ('infinite', sols)


def load(path):
    out = []
    with open(path) as fh:
        for line in fh:
            line = line.rstrip('\n')
            if not line:
                continue
            t, C = parse_line(line)
            poly, nv = t_poly(t)
            out.append((line, poly, nv, C))
    return out

"""T0059: upper bound for log2 s(n) - delta(n) over all n with delta(n) < D0 that a covering efficiently 3-represents.

Input: a covering in the ldp format 'EXPR : C' (build_cover.py), D0 = P/Q.  For a pair (f, C) with d variables and a
cut E >= 0, the exponent space N^d splits into regions: a set L of "big" variables (e_i >= E+1) and exact values
0..E for the others.  In a region, every N = f(3^e) satisfies
  s(N) <= sum_S s(P_S)       (f = sum_{S subset L} x_L^S P_S(x_small); s(a+b) <= s(a)+s(b), s(3a) = s(a)),
  delta_{f,C}(e) >= delta_{f,C}(small values, big = E+1)   (delta_{f,C} increases in every variable: for multilinear f
      with nonnegative coefficients, x_i df/dx_i <= f, so d/de_i [3 e_i - 3 log_3 f(3^e)] >= 0).
If N is efficiently represented there, delta(N) = delta_{f,C}(e).  Regions with delta_{f,C}(small, E+1) >= D0 contain no
point of defect < D0 and are skipped.  For L empty the region is one point and both quantities are exact.  Every E gives
a valid bound; the program keeps the smallest over a schedule of E.  'att' is the largest exact point value
log2 s(f(3^e)) - delta_{f,C}(e) with delta_{f,C}(e) < D0 seen in the box [0,E]^d (a lower bound for the supremum over
the numbers of defect < D0, because delta(N) <= delta_{f,C}(e) by Altman 2015 Prop. 4.9(1)); a point counts for 'att'
only if delta_{f,C}(e) < D0 - 1e-9 (strict, safe direction), and the decimal stage re-checks it with the exact test.
D0 must not exceed k alpha of the covering (the covering file does not record k and alpha: the caller is responsible).
Usage: python3 bound.py COVER.txt P Q [STOP] [EMAX]
"""
import math, os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'T0015-alg8-certificate'))
from ldp import parse_line          # parser only.  expand() below re-implements the same algorithm as ldp.t_poly (not an
                                    # independent method); the T0059 red team checked it against direct tree evaluation

L3 = math.log(3)


def s3(n):
    s = 0
    while n:
        n, r = divmod(n, 3)
        s += r
    return s


def expand(t, base=0):
    """tree (K, ((sub, c), ...)) = K * prod (sub * x + c)  ->  ({bitmask: coeff}, number of variables)"""
    cur = {0: t[0]}
    nv = 0
    for sub, c in t[1]:
        sp, snv = expand(sub, base + nv)
        var = base + nv + snv
        lp = {m | (1 << var): co for m, co in sp.items()}
        lp[0] = lp.get(0, 0) + c
        new = {}
        for m1, c1 in cur.items():
            for m2, c2 in lp.items():
                new[m1 | m2] = new.get(m1 | m2, 0) + c1 * c2
        cur = new
        nv += snv + 1
    return cur, nv


def renumber(pl, nv):
    used = sorted({i for m in pl for i in range(nv) if (m >> i) & 1})
    pos = {v: j for j, v in enumerate(used)}
    out = {}
    for m, c in pl.items():
        mm = 0
        for i in used:
            if (m >> i) & 1:
                mm |= 1 << pos[i]
        out[mm] = c
    return out, len(used)


def pair_bound(pl, d, C, E, D0):
    best, arg, att, attarg = -1e18, None, -1e18, None
    for Lmask in range(1 << d):
        small = [i for i in range(d) if not (Lmask >> i) & 1]
        nbig = d - len(small)
        for vals in itertools.product(range(E + 1), repeat=len(small)):
            pw = [0] * d
            for i, v in zip(small, vals):
                pw[i] = v
            for i in range(d):
                if (Lmask >> i) & 1:
                    pw[i] = E + 1
            fx = 0
            P = {}
            for m, c in pl.items():
                v = c
                for i in range(d):
                    if (m >> i) & 1:
                        v *= 3 ** pw[i]
                fx += v
                S = m & Lmask
                w = c
                for i in small:
                    if (m >> i) & 1:
                        w *= 3 ** pw[i]
                P[S] = P.get(S, 0) + w
            esum = sum(pw)
            dl = C + 3 * esum - 3 * math.log(fx) / L3
            if dl >= D0 + 1e-9:          # margin in the safe direction (float rounding)
                continue
            sb = sum(s3(v) for v in P.values() if v)
            val = math.log2(sb) - dl
            if val > best:
                best, arg = val, (Lmask, tuple(pw))
            if nbig == 0 and dl < D0 - 1e-9 and val > att:
                att, attarg = val, tuple(pw)
    return best, arg, att, attarg


def pair_bound_dec(pl, d, C, E, D0):
    """the same region bound in 60-digit decimal arithmetic; returns (max over regions, set of points attaining it
    exactly when the region is a single point, list of (value, Lmask, powers))"""
    from decimal import Decimal, getcontext
    getcontext().prec = 60
    ln3, ln2 = Decimal(3).ln(), Decimal(2).ln()
    out = []
    for Lmask in range(1 << d):
        small = [i for i in range(d) if not (Lmask >> i) & 1]
        for vals in itertools.product(range(E + 1), repeat=len(small)):
            pw = [0] * d
            for i, v in zip(small, vals):
                pw[i] = v
            for i in range(d):
                if (Lmask >> i) & 1:
                    pw[i] = E + 1
            fx, P = 0, {}
            for m, c in pl.items():
                v = c
                for i in range(d):
                    if (m >> i) & 1:
                        v *= 3 ** pw[i]
                fx += v
                w = c
                for i in small:
                    if (m >> i) & 1:
                        w *= 3 ** pw[i]
                P[m & Lmask] = P.get(m & Lmask, 0) + w
            dl = C + 3 * sum(pw) - 3 * Decimal(fx).ln() / ln3
            if dl >= Decimal(D0[0]) / D0[1]:
                continue
            sb = sum(s3(v) for v in P.values() if v)
            out.append((Decimal(sb).ln() / ln2 - dl, Lmask, tuple(pw), fx))
    return out


def main():
    path, P, Q = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    stop = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
    emax = int(sys.argv[5]) if len(sys.argv) > 5 else 24
    D0 = P / Q
    sched = [e for e in (0, 1, 2, 3, 5, 8, 12, 16, 20, 24, 32, 40) if e <= emax]
    rows = []
    hist = {}
    npairs = 0
    for line in open(path):
        if ' : ' not in line:
            continue
        t, C = parse_line(line.strip())
        npairs += 1
        pl, nv = expand(t)
        pl, d = renumber(pl, nv)
        best = None
        attbest = (-1e18, None)
        for E in sched:
            if d >= 3 and (E + 2) ** d > 30000:
                break
            b, arg, att, attarg = pair_bound(pl, d, C, E, D0)
            if att > attbest[0]:
                attbest = (att, attarg)
            if best is None or b < best[0]:
                best = (b, E, arg)
            if best[0] <= stop:
                break
        rows.append((best[0], attbest[0], line.strip(), d, best[1], best[2], attbest[1], pl, C))
        h = math.floor(best[0] * 10) / 10 if best[0] > -1e17 else None
        hist[h] = hist.get(h, 0) + 1
    rows.sort(key=lambda r: -r[0])
    U = rows[0][0]
    A = max(r[1] for r in rows)
    print('pairs %d  D0 = %d/%d  stop %.3f  Emax %d' % (npairs, P, Q, stop, emax))
    print('max upper bound U = %.12f   max attained value A = %.12f   U - A = %.3e' % (U, A, U - A))
    top = rows[0]
    print('U comes from a single point (no big variable):', top[5] is not None and top[5][0] == 0)
    print('pairs with bound > 2.39:', sum(1 for r in rows if r[0] > 2.39), '  > 3:', sum(1 for r in rows if r[0] > 3))
    print('histogram of bounds (floor to 0.1; None = no region below D0):',
          sorted(hist.items(), key=lambda x: (x[0] is None, x[0] if x[0] is not None else 0)))
    # high-precision re-check of every pair whose float bound is within 1e-6 of A
    cand = [r for r in rows if r[0] >= A - 1e-6]
    from decimal import Decimal
    dmax, Ns, nonpoint = None, set(), 0
    for r in cand:
        regs = pair_bound_dec(r[7], r[3], r[8], r[4] + 4, (P, Q))     # a larger cut is still a valid bound
        top = max(regs, key=lambda x: x[0])
        if dmax is None or top[0] > dmax[0]:
            dmax = top
        for v in regs:
            if v[0] >= top[0] - Decimal(10) ** -40:
                if v[1] == 0:
                    Ns.add(v[3])
                else:
                    nonpoint += 1
    print('decimal re-check of %d pairs within 1e-6 of A (cut E+4): max bound %s' % (len(cand), format(dmax[0], '.40f')))
    print('  numbers N where per-pair maxima are attained at single points:', sorted(Ns), ' non-point maxima:', nonpoint)
    for r in rows[:25]:
        print('%.6f att %.6f | %s | d=%d E=%d region %s att-point %s' % (r[0], r[1], r[2], r[3], r[4], r[5], r[6]))


if __name__ == '__main__':
    main()

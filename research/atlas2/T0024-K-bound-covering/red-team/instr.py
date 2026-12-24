"""Instrumented re-run of cover_K.pair_check (read-only use of the original modules).
- counts which discard test fires per region
- exact (integer) re-check of every slack in a window around 0
- for every discarded region: enumerate its points with m <= NT (large vars from E+1 up) and
  check with the exact table that none is an efficient leader with nu3>=1, m != 3
- also recomputes P0 / nu3 / f via t_eval at sample points (index-order cross-check)
usage: ICL_COST_BIN=... python3 instr.py covering.txt
"""
import sys, os, math, itertools
from collections import Counter
sys.path.insert(0, 'research-loop/research/atlas2/T0015-alg8-certificate')
sys.path.insert(0, 'research-loop/research/atlas2/T0024-K-bound-covering')
import cover_K as ck
from ldp import parse_line, t_poly, fmt, t_degree, t_eval
TAB, NT, v3 = ck.TAB, ck.NT, ck.v3

stats = Counter()
near = []          # (pair, region, float slack, exact sign)
bad = []           # soundness failures found

def exact_slack_sign(Cp, fx, nu):
    # sign of 2(Cp - 3 log3 fx) - 2 - nu  <=>  3^(2Cp-2-nu) vs fx^6
    k = 2 * Cp - 2 - nu
    if k < 0: return -1
    a, b = 3 ** k, fx ** 6
    return (a > b) - (a < b)

def fval(poly, d, e):
    s = 0
    for mm, c in poly.items():
        v = c
        for i in range(d):
            if (mm >> i) & 1: v *= 3 ** e[i]
        s += v
    return s

def spot_region(t, C, poly, d, Lmask, small, ev, E, cap_pts=4000):
    """points of the region with m <= NT: large vars in E+1.. ; report efficient leaders"""
    large = [i for i in range(d) if (Lmask >> i) & 1]
    n = 0
    def rec(j, e):
        nonlocal n
        if n > cap_pts: return
        if j == len(large):
            m = fval(poly, d, e)
            if m > NT: return
            n += 1
            stats['spot_points'] += 1
            cp = C + 3 * sum(e)
            if TAB[m] > cp: stats['spot_TAB_gt_paircost'] += 1
            eff = TAB[m] == cp
            lead = m % 3 != 0 or TAB[m] < TAB[m // 3] + 3
            if eff and lead and v3(m) >= 1 and m != 3:
                bad.append(('discarded efficient leader', fmt(t), C, Lmask, dict(ev), list(e), m))
            return
        k = E + 1
        while True:
            e2 = list(e); e2[large[j]] = k
            # minimal value with remaining large at E+1
            e3 = list(e2)
            for jj in large[j + 1:]: e3[jj] = E + 1
            if fval(poly, d, e3) > NT: break
            rec(j + 1, e2)
            k += 1
            if n > cap_pts: break
    base = [0] * d
    for i in small: base[i] = ev[i]
    if not large:
        rec(0, base)
    else:
        rec(0, base)

def pair_check(t, C, E):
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
                    if (m >> i) & 1: v *= 3 ** ev[i]
                P0 += v
            nu = v3(P0)
            if Lmask and nu > E:
                unresolved += 1; continue
            if nu == 0: continue
            x = [3 ** ev[i] if i in ev else 3 ** (E + 1) for i in range(d)]
            fx = 0
            for m, c in poly.items():
                v = c
                for i in range(d):
                    if (m >> i) & 1: v *= x[i]
                fx += v
            # cross-check with t_eval (DFS order) and nu3 claim at corner and a farther point
            assert fx == t_eval(t, iter(x)), ('t_eval mismatch', fmt(t))
            assert v3(fx) == nu, ('nu mismatch at corner', fmt(t), Lmask, vals)
            if Lmask:
                x2 = [3 ** ev[i] if i in ev else 3 ** (E + 2 + i) for i in range(d)]
                assert v3(t_eval(t, iter(x2))) == nu
            esum = sum(ev.values()) + (E + 1) * bin(Lmask).count('1')
            delta = C + 3 * esum - 3 * math.log(fx) / ck.L3
            slack = (2 * delta - 2) - nu
            sg = exact_slack_sign(C + 3 * esum, fx, nu)
            if abs(slack) < 1e-6:
                near.append((fmt(t), C, Lmask, vals, slack, sg))
            if (slack < 0) != (sg < 0):
                bad.append(('float/exact sign mismatch', fmt(t), C, Lmask, vals, slack, sg))
            if slack < 0:
                r1 = ck.irrelevant_region(poly, Lmask, small, ev, nu, P0, C)
                r2 = ck.factor_nonleader(t, C, Lmask, ev)
                nl = bin(Lmask).count('1')
                if r1:
                    if nl == 0:
                        m = P0
                        tag = 'T1 m=3' if m == 3 else ('T2 table' if m <= NT else 'T3 >NT')
                    else:
                        tag = 'T4 one-large'
                    stats[tag] += 1
                if r2: stats['T5 factor' + ('' if not r1 else ' (also)')] += 1
                if r1 or r2:
                    stats['discarded_regions'] += 1
                    spot_region(t, C, poly, d, Lmask, small, ev, E)
                    continue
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
            stats['E=%d' % E] += 1
            best = (w, E, arg) if un == 0 else (w, E, arg, 'unresolved %d' % un)
            if un == 0 and w >= 0: break
        res.append((best[0], fmt(t), C) + best[1:])
    res.sort()
    print('pairs', len(pairs), 'min slack', res[0][0], 'neg', sum(r[0] < 0 for r in res), 'unres', sum(len(r) > 5 for r in res))
    print(dict(stats))
    print('near-zero slacks:', len(near), 'exact signs:', Counter(x[5] for x in near))
    print('bad:', len(bad))
    for b in bad[:20]: print(b)

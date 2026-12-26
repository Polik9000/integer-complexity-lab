"""List regions discarded ONLY by factor_nonleader (test 5) and re-verify them independently:
own root-factor split (each child evaluated as its own subtree with its own variable block, product == t_eval),
own cost bound for the other factors at sample points of the region (large vars E+1..E+4), check
C'(v/3) + 3 + sum(other bounds) <= pair cost at each sample point."""
import sys, os, math, itertools
sys.path.insert(0, 'research-loop/research/atlas2/T0015-alg8-certificate')
sys.path.insert(0, 'research-loop/research/atlas2/T0024-K-bound-covering')
import cover_K as ck
from ldp import parse_line, t_poly, fmt, t_eval, t_degree
TAB, NT, v3 = ck.TAB, ck.NT, ck.v3

def tcost_at(t, es):
    """own upper bound for C(value of tree t at x = 3^e), es iterator in DFS order"""
    K, ch = t
    tot = TAB[K] if (K > 1 or not ch) else 0
    for sub, c in ch:
        s = tcost_at(sub, es); e = next(es)
        tot += s + 3 * e + TAB[c]
    return tot

found = 0
pairs = [parse_line(l.strip()) for l in open(sys.argv[1]) if ' : ' in l]
for t, C in pairs:
    poly, d = t_poly(t)
    for E in (2, 4, 8, 12, 16, 24):
        if d * math.log(E + 2) > 16: break
        unclean = False
        for Lmask in range(1 << d):
            small = [i for i in range(d) if not (Lmask >> i) & 1]
            large = [i for i in range(d) if (Lmask >> i) & 1]
            for vals in itertools.product(range(E + 1), repeat=len(small)):
                ev = dict(zip(small, vals))
                e0 = [ev.get(i, 0) for i in range(d)]
                P0 = sum(c * math.prod(3 ** e0[i] for i in range(d) if (mm >> i) & 1) for mm, c in poly.items() if not mm & Lmask)
                nu = v3(P0)
                if Lmask and nu > E: unclean = True; continue
                if nu == 0: continue
                x = [3 ** ev[i] if i in ev else 3 ** (E + 1) for i in range(d)]
                fx = t_eval(t, iter(x)); Cp = C + 3 * (sum(vals) + (E + 1) * len(large))
                k = 2 * Cp - 2 - nu
                if k >= 0 and 3 ** k >= fx ** 6: continue
                r1 = ck.irrelevant_region(poly, Lmask, small, ev, nu, P0, C)
                r2 = ck.factor_nonleader(t, C, Lmask, ev)
                if not (r1 or r2): unclean = True; continue
                if r1 or not r2: continue
                found += 1
                # own verification
                K, ch = t
                blocks = []; idx = 0
                for sub, c in ch:
                    nv = 1 + t_degree(sub); blocks.append(((1, ((sub, c),)), list(range(idx, idx + nv)))); idx += nv
                ok_any = False
                for shift in range(4):
                    ee = list(e0)
                    for i in large: ee[i] = E + 1 + shift + i
                    vals_f = [t_eval(ft, iter([3 ** ee[i] for i in bl])) for ft, bl in blocks]
                    costs_f = [tcost_at(ft, iter([ee[i] for i in bl])) for ft, bl in blocks]
                    if K > 1: vals_f.append(K); costs_f.append(TAB[K]); blocks_k = blocks + [(None, [])]
                    else: blocks_k = blocks
                    m = math.prod(vals_f)
                    assert m == t_eval(t, iter([3 ** q for q in ee]))
                    cp = C + 3 * sum(ee)
                    ok = False
                    for a, v in enumerate(vals_f):
                        if any((Lmask >> i) & 1 for i in blocks_k[a][1]) or v % 3: continue
                        q = v // 3
                        cq = 0 if q == 1 else ck.cost_ub(q)
                        if cq is None: continue
                        if cq + 3 + sum(cc for b, cc in enumerate(costs_f) if b != a) <= cp: ok = True
                    if m <= NT:
                        assert not (TAB[m] == cp and TAB[m] < TAB[m // 3] + 3), 'efficient leader discarded'
                    if not ok: print('  own check FAILS at shift', shift)
                    ok_any = ok_any or ok
                print('T5-only', fmt(t), C, 'E', E, 'Lmask', Lmask, 'small', vals, 'nu', nu, 'own check', ok_any)
        if not unclean: break
print('T5-only regions', found)

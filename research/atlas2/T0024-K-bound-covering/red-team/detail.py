"""Independent re-verification of the regions discarded by tests 3 (single m > NT) and 4 (one large variable).
T3: re-derive the certificate (cost_ub or ubsearch expression) and check it with an own evaluator.
T4: recompute P0, Px, nu, g with own code; check m = 3^nu g (c0/g + (Px/g) 3^(e_x-nu)) for e_x = E+1..E+8 and the
cost inequality; also check with the table every point of the region with m <= NT."""
import sys, os, math, itertools, re
sys.path.insert(0, 'research-loop/research/atlas2/T0015-alg8-certificate')
sys.path.insert(0, 'research-loop/research/atlas2/T0024-K-bound-covering')
import cover_K as ck, ubsearch
from ldp import parse_line, t_poly, fmt, t_eval
TAB, NT, v3 = ck.TAB, ck.NT, ck.v3

def cub(n):  # own upper bound
    if n <= NT: return TAB[n]
    w = v3(n); r = n // 3 ** w
    return 3 * w + TAB[r] if r <= NT else None

def spec_cost(v):
    # own bound for v = a*3^y + b with small a, b
    for y in range(1, 80):
        for a in (1, 2, 4):
            b = v - a * 3 ** y
            if 1 <= b <= 4:
                return (0 if a == 1 else TAB[a]) + 3 * y + TAB[b]
    return None

def ev_expr(s):
    """returns (value, cost) of ubsearch output"""
    m = re.match(r'^(\d+)$', s)
    if m: n = int(s); return n, TAB[n]
    m = re.match(r'^3\*\((.*)\)$', s)
    if m: v, c = ev_expr(m.group(1)); return 3 * v, c + 3
    m = re.match(r'^\[(\d+)\]\*\((.*)\)$', s)
    if m: d = int(m.group(1)); v, c = ev_expr(m.group(2)); return d * v, c + spec_cost(d)
    m = re.match(r'^(\d+)\*\((.*)\)$', s)
    if m: d = int(m.group(1)); v, c = ev_expr(m.group(2)); return d * v, c + TAB[d]
    m = re.match(r'^(\d+)\+\((.*)\)$', s)
    if m: x = int(m.group(1)); v, c = ev_expr(m.group(2)); return x + v, c + TAB[x]
    raise ValueError(s)

n3 = n4 = 0; probs = []
pairs = [parse_line(l.strip()) for l in open(sys.argv[1]) if ' : ' in l]
for t, C in pairs:
    poly, d = t_poly(t)
    for E in (2, 4, 8, 12, 16, 24):
        if d * math.log(E + 2) > 16: break
        neg_or_un = False
        for Lmask in range(1 << d):
            small = [i for i in range(d) if not (Lmask >> i) & 1]
            nl = bin(Lmask).count('1')
            for vals in itertools.product(range(E + 1), repeat=len(small)):
                ev = dict(zip(small, vals))
                e0 = [ev.get(i, 0) for i in range(d)]
                P0 = sum(c * math.prod(3 ** e0[i] for i in range(d) if (mm >> i) & 1) for mm, c in poly.items() if not mm & Lmask)
                nu = v3(P0)
                if Lmask and nu > E: neg_or_un = True; continue
                if nu == 0: continue
                x = [3 ** ev[i] if i in ev else 3 ** (E + 1) for i in range(d)]
                fx = t_eval(t, iter(x))
                Cp = C + 3 * (sum(vals) + (E + 1) * nl)
                k = 2 * Cp - 2 - nu
                if k >= 0 and 3 ** k >= fx ** 6: continue       # slack >= 0 exactly
                r1 = ck.irrelevant_region(poly, Lmask, small, ev, nu, P0, C)
                r2 = ck.factor_nonleader(t, C, Lmask, ev)
                if not (r1 or r2): neg_or_un = True; continue
                if nl == 0 and P0 > NT and r1:
                    n3 += 1; m = P0; cp = Cp
                    ok = False
                    u = cub(m)
                    if u is not None and u < cp: ok = 'cheaper m (3-split+table)'
                    if not ok:
                        u3 = cub(m // 3)
                        if u3 is not None and u3 + 3 <= cp: ok = 'm/3 via 3-split+table'
                    if not ok:
                        ubsearch.fail.clear(); s = ubsearch.search(m // 3, cp - 3)
                        if s:
                            val, cc = ev_expr(s)
                            if val == m // 3 and cc <= cp - 3: ok = 'm/3 via ubsearch expr (own eval) cost %d <= %d' % (cc, cp - 3)
                            else: probs.append(('T3 bad expr', fmt(t), C, vals, s, val == m // 3, cc, cp - 3))
                    if not ok: probs.append(('T3 not reproduced', fmt(t), C, vals))
                    print('T3', fmt(t), C, 'e=', vals, 'm=', m, ok)
                if nl == 1 and r1:
                    n4 += 1
                    j = [i for i in range(d) if (Lmask >> i) & 1][0]
                    Px = sum(c * math.prod(3 ** e0[i] for i in range(d) if (mm >> i) & 1 and i != j) for mm, c in poly.items() if mm & Lmask)
                    c0 = P0 // 3 ** nu; g = math.gcd(c0, Px)
                    good = False
                    for gg in (1, g):
                        us = [0 if gg == 1 else cub(gg), cub(c0 // gg), cub(Px // gg)]
                        if None in us: continue
                        if sum(us) <= C + 3 * sum(vals): good = gg; break
                    if good is False: probs.append(('T4 not reproduced', fmt(t), C, Lmask, vals)); continue
                    for ex in range(E + 1, E + 9):
                        ee = list(e0); ee[j] = ex
                        m = t_eval(t, iter([3 ** q for q in ee]))
                        gg = good
                        rep = 3 ** nu * gg * (c0 // gg + (Px // gg) * 3 ** (ex - nu))
                        if rep != m: probs.append(('T4 identity fails', fmt(t), C, Lmask, vals, ex))
                        if m <= NT:
                            cp = C + 3 * sum(ee)
                            if TAB[m] == cp and TAB[m] < TAB[m // 3] + 3:
                                probs.append(('T4 discarded efficient leader', fmt(t), C, Lmask, vals, ex, m))
        if not neg_or_un: break
print('T3 regions', n3, 'T4 regions', n4, 'problems', len(probs))
for p in probs[:20]: print(p)

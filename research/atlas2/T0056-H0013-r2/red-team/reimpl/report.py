import sys, pickle, itertools
from clusolve import ev, load
mode = sys.argv[1]; extra = int(sys.argv[2])
res = pickle.load(open('res_%s_%d.pkl' % (mode, extra), 'rb'))
import os
path = os.environ.get('COVERING') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'T0015-alg8-certificate', 'covering_S34.txt')
by = {l: (poly, nv, C) for l, poly, nv, C in load(path)}
def polystr(poly, nv):
    names = 'xyz'
    terms = []
    for m in sorted(poly, key=lambda m: (bin(m).count('1'), m), reverse=True):
        mon = ''.join(names[i] for i in range(nv) if m >> i & 1)
        terms.append('%d%s' % (poly[m], mon))
    return '+'.join(terms)
seen = {}
for line, C, fam, st, note in res:
    for t0, free in note:
        # canonical description: substitute fixed coords, keep free ones as s0,s1..
        r = fam['r']
        def sub(a):
            c = a[0] + sum(a[1][i] * t0[i] for i in range(r))
            co = tuple(a[1][i] for i in free)
            return (c, co)
        e = tuple(sub(x) for x in fam['e']); p = sub(fam['p']); q = sub(fam['q'])
        ineqs = tuple(sub(a) for a in fam['ineqs'])
        # cost excess (C+3sum e - 3(p+q) - 3J - 3)
        poly, nv, _ = by[line]
        key = (line, fam['J'], e, p, q, ineqs)
        seen.setdefault(key, 0); seen[key] += 1
def fmt(a):
    c, co = a
    s = str(c)
    for i, x in enumerate(co):
        if x: s += '+%s*s%d' % (x if x != 1 else '', i) if x != 1 else '+s%d' % i
    return s
# collapse families whose point sets coincide (check on box)
groups = {}
for key in seen:
    line, J, e, p, q, ineqs = key
    nf = len(p[1])
    pts = set()
    for s in itertools.product(range(8), repeat=nf):
        val = lambda a: a[0] + sum(x * y for x, y in zip(a[1], s))
        if all(val(a) >= 0 for a in ineqs):
            pts.add((tuple(val(x) for x in e), val(p), val(q)))
    groups.setdefault((line, J), []).append((key, frozenset(pts)))
out = []
for (line, J), lst in groups.items():
    # remove families whose point set is contained in another's
    keep = []
    for i, (k, P) in enumerate(lst):
        if any((P < Q) or (P == Q and j < i) for j, (k2, Q) in enumerate(lst) if j != i):
            continue
        keep.append(k)
    poly, nv, C = by[line]
    for key in keep:
        _, J, e, p, q, ineqs = key
        sume = (sum(x[0] for x in e), tuple(sum(x[1][i] for x in e) for i in range(len(p[1]))))
        exc = (C + 3 * sume[0] - 3 * (p[0] + q[0]) - 3 * J - 3, tuple(3 * sume[1][i] - 3 * (p[1][i] + q[1][i]) for i in range(len(p[1]))))
        out.append((exc, line, polystr(poly, nv), J, e, p, q, ineqs))
out.sort(key=lambda x: (x[0], x[1]))
for exc, line, ps, J, e, p, q, ineqs in out:
    print('excess', fmt(exc), '|', line, '| f =', ps, '| J', J, '| e', [fmt(x) for x in e], '| l1=p', fmt(p), '| g=q', fmt(q), '| s>=0' if p[1] else '')
print('unique families:', len(out))

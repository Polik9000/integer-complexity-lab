import sys, pickle, itertools, time
from clusolve import load, ev
import os
path = os.environ.get('COVERING') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'T0015-alg8-certificate', 'covering_S34.txt')
mode = sys.argv[1]; extra = int(sys.argv[2]); tag = sys.argv[3]
BOUND = {0: 0, 1: int(sys.argv[4]), 2: int(sys.argv[5]), 3: int(sys.argv[6])}
res = pickle.load(open('res_%s_%d.pkl' % (mode, extra), 'rb')) if tag == 'pkl' else None

def pattern(n):
    """return (J,p,q) if n = 3^J(3^(p+q)+3^p+11), p>=3, q>=1, else None"""
    J = 0
    while n % 3 == 0:
        n //= 3; J += 1
    m = n - 11
    if m <= 0 or m % 3: 
        return None
    p = 0
    while m % 3 == 0:
        m //= 3; p += 1
    if p < 3: return None
    m -= 1
    if m <= 0: return None
    q = 0
    while m % 3 == 0:
        m //= 3; q += 1
    if m != 1 or q < 1: return None
    return J, p, q

def fval(poly, e):
    s = 0
    for mask, c in poly.items():
        x = sum(e[i] for i in range(len(e)) if mask >> i & 1)
        s += c * 3 ** x
    return s

pairs = load(path)
byline = {l: (poly, nv, C) for l, poly, nv, C in pairs}
# soundness of families
fampts = set()
nbad = 0
for line, C, fam, st, note in res:
    poly, nv, C2 = byline[line]
    r = fam['r']
    for t0, free in note:
        for k in range(0, 6):
            t = list(t0)
            for i in free: t[i] += k
            if any(ev(a, t) != 0 for a in fam['eqs']) or any(ev(a, t) < 0 for a in fam['ineqs']):
                # free coords may need to be large; only test points that satisfy constraints
                continue
            e = [ev(x, t) for x in fam['e']]
            J, p, q = fam['J'], ev(fam['p'], t), ev(fam['q'], t)
            n = fval(poly, e)
            ok = n == 3 ** J * (3 ** (p + q) + 3 ** p + 11) and C + 3 * sum(e) <= 3 * (p + q) + 3 * J + 3 + extra
            ok = ok and p >= 3 and q >= 1 and min(e + [0]) >= 0 and ((J == 0) if mode == 'a' else (J >= 1))
            if not ok:
                nbad += 1; print('BAD family point', line, e, J, p, q)
    # family points inside brute box
    B = BOUND[nv]
    for t in itertools.product(range(3 * B + 4), repeat=r):
        if any(ev(a, t) != 0 for a in fam['eqs']) or any(ev(a, t) < 0 for a in fam['ineqs']):
            continue
        e = tuple(ev(x, t) for x in fam['e'])
        if max(e + (0,)) <= B:
            fampts.add((line, e))
print('family soundness failures:', nbad)
# brute force
t0 = time.time()
brute = set()
for line, poly, nv, C in pairs:
    B = BOUND[nv]
    for e in itertools.product(range(B + 1), repeat=nv):
        n = fval(poly, e)
        pt = pattern(n)
        if pt is None: continue
        J, p, q = pt
        if (J == 0) != (mode == 'a'): continue
        if C + 3 * sum(e) <= 3 * (p + q + J) + 3 + extra:
            brute.add((line, e))
print('brute solutions', len(brute), 'family points in box', len(fampts), 'time %.1f' % (time.time() - t0))
print('brute not in families:', sorted(brute - fampts)[:20], len(brute - fampts))
print('family pts not brute:', sorted(fampts - brute)[:20], len(fampts - brute))

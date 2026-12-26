"""Check of the alignment claim: in cheap chains with spread levels, every D_t is clean
(digits only in windows [l(K) - tol, l(K) + w) for K subset of S_t).  Enumerates all chains of cost <= B.
Usage: python3 clean_check.py n q g B tol w
"""
import sys, itertools
sys.path.insert(0, '.')
import lowcost as L
def digs(x):
    d = []
    while x: x, r = divmod(x, 3); d.append(r)
    return d
def clean(P, D, S, tol, w):
    allowed = set()
    for k in range(len(S) + 1):
        for K in itertools.combinations(S, k):
            lv = sum(P['l'][j] for j in K)
            for pos in range(max(0, lv - tol), lv + w): allowed.add(pos)
    return all((d == 0) or (i in allowed) for i, d in enumerate(digs(D)))
def chains(P, op, rest, B):
    p = len(op); AR = [L.prodA(P, g) for g in op]; Ar = L.prodA(P, rest)
    pools = {}
    def pool(b, E):
        key = (b, L.trits(E - 1))
        if key not in pools: pools[key] = L.cheap(key[1], b)
        return pools[key]
    out = []
    def rec(t, E, used, Ds):
        for (X, sx) in pool(B - 1 - used, E):
            if X > E - 1: continue
            D = E - X
            if t - 1 == 1:
                X1 = AR[0] * D + 1
                if X1 % 3: continue
                tot = used + sx + L.s(X1)
                if tot <= B: out.append((tot, [D] + Ds))
            else:
                rec(t - 1, AR[t - 2] * D, used + sx, [D] + Ds)
    rec(p + 1, Ar * P['U'], 0, [])
    return out
if __name__ == '__main__':
    n = int(sys.argv[1]); qs = tuple(int(x) for x in sys.argv[2].split(',')); g = int(sys.argv[3]); B = int(sys.argv[4])
    tol = int(sys.argv[5]); w = int(sys.argv[6])
    P = L.setup(n, qs, g); r = P['r']
    res = []
    for op, rest in L.orders(r):
        if not op: continue
        S_sets = []; done = set()
        for grp in op:
            done |= set(grp); S_sets.append([k for k in range(r) if k not in done])
        ch = chains(P, op, rest, B)
        cl = [c for c, Ds in ch if all(clean(P, D, S_sets[t], tol, w) for t, D in enumerate(Ds))]
        nc = [c for c, Ds in ch if not all(clean(P, D, S_sets[t], tol, w) for t, D in enumerate(Ds))]
        res.append(f"{L.name(op, rest)}: need {L.need(P, op, rest)} chains<= {B}: clean {len(cl)} (min {min(cl) if cl else '-'}), nonclean {len(nc)} (min {min(nc) if nc else '-'})")
    print(f"n={n} q={qs} g={g} l={P['l']} B={B} tol={tol} w={w}"); print('  ' + '\n  '.join(res))

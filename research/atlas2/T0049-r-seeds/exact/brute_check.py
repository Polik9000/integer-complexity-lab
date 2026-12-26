"""Independent brute force over all D_1..D_p (toy seeds with tiny levels) vs lowcost.exact."""
import itertools, sys
sys.path.insert(0, '.')
import lowcost as L
def s(x):
    t = 0
    while x: x, d = divmod(x, 3); t += d
    return t
def brute(P, op, rest):
    a = P['a']; U = P['U']; p = len(op)
    AR = [1] * p
    for i, g in enumerate(op):
        for k in g: AR[i] *= a[k]
    Ar = 1
    for k in rest: Ar *= a[k]
    # S_t = complement of P_t; D_t <= A_{S_t} U
    allk = set(range(P['r'])); bounds = []
    done = set()
    for g in op:
        done |= set(g); x = U
        for k in allk - done: x *= a[k]
        bounds.append(x)
    best = None
    for Ds in itertools.product(*[range(1, b + 1) for b in bounds]):
        chain = [-1] + list(Ds) + [U]; ARs = AR + [Ar]; tot = 0; ok = True
        for t in range(1, p + 2):
            X = ARs[t - 1] * chain[t] - chain[t - 1]
            if X < 0 or X % 3: ok = False; break
            tot += s(X)
        if ok and (best is None or tot < best): best = tot
    return best
cases = [((2, 3, 6), (2, 1, 1), 1), ((1, 3, 7), (2, 1, 1), 1), ((2, 4, 5), (2, 4, 1), 1), ((2, 3, 5), (2, 1, 4), 1), ((1, 2), (2, 1), 4), ((2, 3), (2, 10), 4)]
for ls, c, U in cases:
    r = len(ls)
    P = dict(a=[3 ** ls[k] + c[k] for k in range(r)], U=U, r=r, n=1, sig=[s(x) for x in c], c=list(c), l=list(ls), h=0)
    for op, rest in L.orders(r):
        if not op: continue
        b = brute(P, op, rest)
        e = L.exact(P, op, rest, (b if b is not None else 12))
        print(ls, c, U, L.name(op, rest), 'brute', b, 'lowcost', e, 'OK' if b == e else 'MISMATCH', flush=True)

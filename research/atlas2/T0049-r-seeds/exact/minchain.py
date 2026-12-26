"""Print a minimal chain (X_t, D_t) for given order, to see its digit structure."""
import sys
sys.path.insert(0, '.')
import lowcost as L
def digstr(x):
    d = []
    while x: x, r = divmod(x, 3); d.append(str(r))
    return ''.join(reversed(d)) or '0'
def exact_chain(P, op, rest, B):
    p = len(op); AR = [L.prodA(P, g) for g in op]; Ar = L.prodA(P, rest)
    pools = {}
    def pool(b, E):
        key = (b, L.trits(E - 1))
        if key not in pools: pools[key] = L.cheap(key[1], b)
        return pools[key]
    best = [None, None]
    def rec(t, E, used, Xs, Ds):
        for (X, sx) in pool(B - 1 - used, E):
            if X > E - 1: continue
            D = E - X
            if t - 1 == 1:
                X1 = AR[0] * D + 1
                if X1 % 3: continue
                tot = used + sx + L.s(X1)
                if tot <= B and (best[0] is None or tot < best[0]):
                    best[0] = tot; best[1] = ([X1] + [X] + Xs, [D] + Ds)
            else:
                rec(t - 1, AR[t - 2] * D, used + sx, [X] + Xs, [D] + Ds)
    rec(p + 1, Ar * P['U'], 0, [], [])
    return best
if __name__ == '__main__':
    n = int(sys.argv[1]); qs = tuple(int(x) for x in sys.argv[2].split(',')); g = int(sys.argv[3]); B = int(sys.argv[4])
    names = sys.argv[5].split(',')
    P = L.setup(n, qs, g)
    for op, rest in L.orders(P['r']):
        if not op or L.name(op, rest) not in names: continue
        b = exact_chain(P, op, rest, B)
        print(L.name(op, rest), 'need', L.need(P, op, rest), 'min', b[0])
        if b[0] is not None:
            Xs, Ds = b[1]
            for t, X in enumerate(Xs, 1): print(f'  X_{t} s={L.s(X)}  {digstr(X)}')
            for t, D in enumerate(Ds, 1): print(f'  D_{t} s={L.s(D)}  {digstr(D)}')

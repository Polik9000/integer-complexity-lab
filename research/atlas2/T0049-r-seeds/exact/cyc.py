"""Cyclic (mod 3^m - 1) relaxation of the T0049 digit inequality (N).
If m | l_k for all k, then a_k = 3^{l_k} + c_k == 1 + c_k (mod M), M = 3^m - 1, and for every chain
  s(T_t) >= s((P_t D_t - D_{t-1}) mod M),  P_t = prod_{k in R_t} (1 + c_k).
So  sum_t s(T_t) >= min over residues d_1..d_p of sum_t s((P_t d_t - d_{t-1}) mod M),  d_0 = -1, d_{p+1} = U.
The min-plus convolution with x -> s(x mod M) is exact digit by digit (2m numpy rolls).
"""
import numpy as np, itertools, sys
INF = 100
def R(q, L): return sum(3 ** (j * L) for j in range(q))
def setup(n, q):
    r = len(q); c = []; Q = 1
    for k in range(r):
        c.append(2 * R(q[0], n) if k == 0 else R(q[k], n * Q)); Q *= q[k]
    U = (3 ** n - 1) // 2; h = n * Q
    assert U * np.prod([int(x) for x in c], dtype=object) + 1 == 3 ** h
    sig = [2 * q[0]] + list(q[1:])
    return c, U, h, sig
def conv_s(f, m, M):
    g = f.copy()
    for j in range(m):
        p = pow(3, j, M)
        a = np.roll(g, p) + 1; b = np.roll(g, (2 * p) % M) + 2
        np.minimum(g, a, out=g); np.minimum(g, b, out=g)
    return g
def orders(r):
    S = list(range(r))
    def ordered_partitions(items):
        if not items: yield []; return
        items = list(items)
        for k in range(1, len(items) + 1):
            for blk in itertools.combinations(items, k):
                rest = [x for x in items if x not in blk]
                for tail in ordered_partitions(rest):
                    yield [list(blk)] + tail
    for rk in range(0, r):
        for rest in itertools.combinations(S, rk):
            others = [x for x in S if x not in rest]
            for op in ordered_partitions(others):
                yield op, list(rest)
def name(op, rest):
    return '|'.join(''.join(str(k + 1) for k in g) for g in op) + ('/' + ''.join(str(k + 1) for k in rest) if rest else '')
def relax(n, q, m, op, rest):
    c, U, h, sig = setup(n, q); M = 3 ** m - 1
    f = np.full(M, INF, dtype=np.int16); f[M - 1] = 0          # d_0 = -1
    idx = np.arange(M, dtype=np.int64)
    for grp in op:
        P = 1
        for k in grp: P *= 1 + c[k]
        g = conv_s(f, m, M)
        f = g[(idx * P) % M]
    P = 1
    for k in rest: P *= 1 + c[k]
    g = conv_s(f, m, M)
    return int(g[(P * U) % M])
def need(n, q, op, rest):
    c, U, h, sig = setup(n, q)
    return n + 2 + sum(sum(sig[k] for k in g if k != min(g)) for g in op + ([rest] if rest else []))
if __name__ == '__main__':
    n = int(sys.argv[1]); q = tuple(int(x) for x in sys.argv[2].split(',')); ms = [int(x) for x in sys.argv[3].split(',')]
    r = len(q)
    print(f"n={n} q={q}  setup={setup(n,q)}")
    for op, rest in orders(r):
        if not op: continue
        vals = [relax(n, q, m, op, rest) for m in ms]
        nd = need(n, q, op, rest)
        topdown = all(sorted(sum(op[:t+1], []), reverse=True) == list(range(r - 1, r - 1 - len(sum(op[:t+1], [])), -1)) for t in range(len(op)))
        print(f"  {name(op, rest):10s} need {nd:3d}  relax(m={ms}) = {vals}  {'TOPDOWN' if topdown else ''} {'FAIL' if min(vals[-1:]) < nd else ''}")

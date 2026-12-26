"""T0049: exact test of the digit inequality (N) by enumerating all cheap chains (any r, any order, all D, borrows incl.).

Chain: D_{p+1} = U, X_t = A_{R_t} D_t - D_{t-1} (t = p+1..1), D_0 = -1, D_t >= 1 (1 <= t <= p), X_t >= 0, 3 | X_t
(X_t = 3^{i_{t-1}} T_t with i >= 1; requiring only 3 | X_t is a relaxation).  Cost = sum s(X_t).
Going top-down the D's are determined by X_{p+1}..X_2; X_1 = A_{R_1} D_1 + 1 is forced.
Since s(X_1) >= 1, a chain of cost <= B has s(X_2)+...+s(X_{p+1}) <= B-1: enumerate all multiples of 3 with that digit sum.
Usage: python3 lowcost.py n q1,q2,.. g [extra]    (budget B = need + extra, default extra 1)
"""
import sys, itertools
_B = 3 ** 10
_TAB = [0] * _B
for _i in range(1, _B): _TAB[_i] = _TAB[_i // 3] + _i % 3
def s(x):
    t = 0
    while x: x, d = divmod(x, _B); t += _TAB[d]
    return t
def trits(x):
    k = 0
    while x: x //= 3; k += 1
    return k
def R(q, L): return sum(3 ** (j * L) for j in range(q))
def setup(n, qs, g):
    r = len(qs); Q = [1]
    for q in qs: Q.append(Q[-1] * q)
    c = [2 * R(qs[0], n)] + [R(qs[k], n * Q[k]) for k in range(1, r)]
    sig = [s(x) for x in c]; h = n * Q[r]; U = (3 ** n - 1) // 2
    pr = 1
    for x in c: pr *= x
    assert U * pr + 1 == 3 ** h
    ls = []
    for k in range(r): ls.append(2 * sum(ls) + 2 * h + 2 * n + g)
    a = [3 ** ls[k] + c[k] for k in range(r)]
    return dict(c=c, sig=sig, h=h, U=U, l=ls, a=a, r=r, n=n)
def orders(r):
    S = list(range(r))
    def op_(items):
        if not items: yield []; return
        for k in range(1, len(items) + 1):
            for blk in itertools.combinations(items, k):
                rest = [x for x in items if x not in blk]
                for tail in op_(rest): yield [list(blk)] + tail
    for rk in range(r):
        for rest in itertools.combinations(S, rk):
            for op in op_([x for x in S if x not in rest]): yield op, list(rest)
def name(op, rest): return '|'.join(''.join(str(k + 1) for k in g) for g in op) + ('/' + ''.join(str(k + 1) for k in rest) if rest else '')
def need(P, op, rest):
    return P['n'] + 2 + sum(sum(P['sig'][k] for k in g if k != min(g)) for g in op + ([rest] if rest else []))
def cheap(maxpos, b):
    """all multiples of 3 (digits at positions 1..maxpos) with digit sum <= b, as (value, digitsum)"""
    out = [(0, 0)]
    def rec(start, val, used):
        for j in range(start, maxpos + 1):
            for d in (1, 2):
                if used + d > b: break
                v = val + d * 3 ** j; out.append((v, used + d)); rec(j + 1, v, used + d)
    rec(1, 0, 0); return out
def prodA(P, grp):
    x = 1
    for k in grp: x *= P['a'][k]
    return x
def exact(P, op, rest, B, last_pos=False):
    """min cost over chains with cost <= B (None if none); last_pos: require X_{p+1} > 0"""
    p = len(op); AR = [prodA(P, g) for g in op]; Ar = prodA(P, rest)
    pools = {}
    def pool(b, E):
        key = (b, trits(E - 1))
        if key not in pools: pools[key] = cheap(key[1], b)
        return pools[key]
    best = [None, None]
    # level t = p+1 .. 2 ; E_{p+1} = Ar*U
    def rec(t, E, used):
        # choose X_t <= E - 1 (so D_{t-1} >= 1), X_t multiple of 3, digit sum <= B - 1 - used
        for (X, sx) in pool(B - 1 - used, E):
            if X > E - 1: continue
            if t == p + 1 and last_pos and X == 0: continue
            D = E - X
            if t - 1 >= 1:
                if t - 1 == 1:
                    X1 = AR[0] * D + 1
                    if X1 % 3: continue
                    tot = used + sx + s(X1)
                    if tot <= B and (best[0] is None or tot < best[0]): best[0] = tot; best[1] = D
                else:
                    rec(t - 1, AR[t - 2] * D, used + sx)
    rec(p + 1, Ar * P['U'], 0)
    return best[0]
if __name__ == '__main__':
    n = int(sys.argv[1]); qs = tuple(int(x) for x in sys.argv[2].split(',')); g = int(sys.argv[3])
    extra = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    P = setup(n, qs, g)
    print(f"n={n} q={qs} g={g} c={P['c']} sigma={P['sig']} h={P['h']} U={P['U']} l={P['l']}", flush=True)
    for op, rest in orders(P['r']):
        if not op: continue
        nd = need(P, op, rest)
        m0 = exact(P, op, rest, nd + extra)
        m1 = exact(P, op, rest, nd + extra, last_pos=True)
        f = lambda m: f">{nd + extra}" if m is None else str(m)
        print(f"  {name(op, rest):10s} need {nd}: min cost {f(m0)} (T_last>0: {f(m1)})  {'VIOLATION' if (m0 is not None and m0 < nd) else ''}", flush=True)

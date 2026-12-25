"""Red team T0049: independent numerical check of Theorem C (Věta C) and of its proof steps.

Setup as in drec.setup (independent re-implementation): a_k = 3^l_k + c_k, l_k = 2*sum_{j<k} l_j + 2h + 2n + g, g = 6,
lambda = h + 2n + g - 1.  A number D is level-clean w.r.t. a family F of subsets K of [r] if D = sum_K 3^{l(K)} D^(K)
with 0 <= D^(K) < 3^lambda and K in F.  README uses F = all subsets of [r] ("broad"); the proof works for F = subsets
of S_t = [r] minus P_t ("restricted"), see phase2.md.

Parts
  A  per-step inequality s(A_R D) >= s(D) + sigma(R) N(D) for broad-clean D with two nodes K0, K0+{k}, k in R
     (collision of pieces (J={k},K=K0) and (J={},K=K0+{k}) at the same level).  Expect violations.
  B  random chains (all orders incl. inner runs) whose D_1..D_p are level-clean by construction (restricted family),
     exact check of the Theorem C bound, of the strong form and of (N).  Reports minimum slack per order.
  C  same with the broad family (nodes may contain already peeled seeds), plus targeted collision pieces.
  D  remark "short relative to R_t" at t = 1: c_{R_1} D_1 = 3^{l_min} - 1 makes the +1 carry (example with c_k = 1).
Usage: python3 my_vetaC.py [trials_per_order] [seed]
"""
import sys, random, itertools

TAB = [0] * (3 ** 10)
for v in range(1, 3 ** 10):
    TAB[v] = TAB[v // 3] + v % 3
P10 = 3 ** 10


def s(x):
    assert x >= 0
    if x < P10:
        return TAB[x]
    # split recursively by a power of 3 near the middle
    k = 10
    while 3 ** (2 * k) <= x:
        k *= 2
    hi, lo = divmod(x, 3 ** k)
    return s(hi) + s(lo)


def R(q, L):
    return sum(3 ** (j * L) for j in range(q))


def setup(n, qs, g=6):
    r = len(qs)
    Q = [1]
    for q in qs:
        Q.append(Q[-1] * q)
    c = [2 * R(qs[0], n)] + [R(qs[k], n * Q[k]) for k in range(1, r)]
    h = n * Q[r]
    U = (3 ** n - 1) // 2
    pr = 1
    for x in c:
        pr *= x
    assert U * pr + 1 == 3 ** h
    ls = []
    for k in range(r):
        ls.append(2 * sum(ls) + 2 * h + 2 * n + g)
    return dict(n=n, qs=qs, r=r, c=c, sig=[s(x) for x in c], h=h, U=U, ls=ls,
                a=[3 ** ls[k] + c[k] for k in range(r)], lam=h + 2 * n + g - 1)


def ell(P, K):
    return sum(P['ls'][k] for k in K)


def A(P, S):
    v = 1
    for k in S:
        v *= P['a'][k]
    return v


def cJ(P, S):
    v = 1
    for k in S:
        v *= P['c'][k]
    return v


def sig(P, S):
    return sum(P['sig'][k] for k in S)


def defi(P, S):
    return sig(P, S) - P['sig'][min(S)] if S else 0


def subsets(S):
    S = sorted(S)
    return [tuple(K) for m in range(len(S) + 1) for K in itertools.combinations(S, m)]


def decompose(P, D, F):
    """pieces of D over family F (windows [l(K), l(K)+lam)); None if D is not level-clean w.r.t. F"""
    lam = P['lam']
    pcs = {}
    rest = D
    for K in sorted(F, key=lambda K: ell(P, K), reverse=True):
        L = ell(P, K)
        v = (D // 3 ** L) % 3 ** lam
        if v:
            pcs[K] = v
            rest -= v * 3 ** L
    return pcs if rest == 0 else None


def chains(r):
    out = []

    def rec(rem, acc):
        out.append((tuple(acc), tuple(sorted(rem))))
        rem = sorted(rem)
        for m in range(1, len(rem) + 1):
            for G in itertools.combinations(rem, m):
                rec([x for x in rem if x not in G], acc + [G])
    rec(list(range(r)), [])
    return [ch for ch in out if ch[0]]


def label(ch):
    g, rest = ch
    return '|'.join(''.join(str(k + 1) for k in G) for G in g) + ('/' + ''.join(str(k + 1) for k in rest) if rest else '')


def topdown(ch, r):
    g, rest = ch
    Pset = set()
    for G in g:
        Pset |= set(G)
        if set(range(r)) - Pset and min(Pset) < max(set(range(r)) - Pset):
            return False
    return True


# ---------------------------------------------------------------- part A
def partA(P, rng, trials=3000):
    """broad-clean D with nodes K0 and K0+{k}, R = {k} (or R containing k): compare s(A_R D) with s(D)+sigma(R)N(D)"""
    r, lam = P['r'], P['lam']
    worst = None
    ex = None
    for _ in range(trials):
        k = rng.randrange(r)
        others = [j for j in range(r) if j != k]
        R_ = (k,) if rng.random() < 0.7 or not others else tuple(sorted({k} | set(rng.sample(others, 1))))
        cand = [K for K in subsets([j for j in range(r) if j not in R_])]
        K0 = rng.choice(cand)
        K1 = tuple(sorted(set(K0) | {k}))
        alpha = rng.randint(1, 3 ** rng.randint(0, 4))
        cRk = cJ(P, [j for j in R_ if j != k])
        cR = cJ(P, R_)
        # want cRk * D^(K0) + cR * alpha = 3^m (or close): choose D^(K0) = floor((3^m - cR*alpha)/cRk)
        m = rng.randint(1, lam - 1)
        top = 3 ** m - cR * alpha
        if top <= 0:
            continue
        d0 = top // cRk
        if not (0 < d0 < 3 ** lam):
            continue
        pcs = {K0: d0, K1: alpha}
        if rng.random() < 0.5 and K0 != ():
            pcs[()] = rng.randint(1, 3 ** rng.randint(1, lam - 1))
        D = sum(3 ** ell(P, K) * v for K, v in pcs.items())
        lhs = s(A(P, R_) * D)
        rhs = s(D) + sig(P, R_) * len(pcs)
        if worst is None or lhs - rhs < worst:
            worst = lhs - rhs
            ex = (R_, {label(((K,), ())) if K else '{}': v for K, v in pcs.items()}, lhs, rhs)
    return worst, ex


# ---------------------------------------------------------------- parts B, C
def gen_chain(P, ch, rng, broad=False, collide=False):
    groups, rest = ch
    p = len(groups)
    allg = list(groups) + [rest]
    r, lam, h = P['r'], P['lam'], P['h']
    # exponents i_0 <= ... <= i_p ; i_0 <= h
    i0 = rng.randint(1, h) if rng.random() < 0.6 else rng.randint(1, min(h, P['n']))
    ii = [i0]
    for t in range(1, p + 1):
        ii.append(min(lam - 1, ii[-1] + rng.choice([0, 0, 0, 1, 2])))
    D = [None] * (p + 2)
    T = [None] * (p + 2)
    D[p + 1] = P['U']
    S = set(rest)                       # S_t = unpeeled seeds after step t (t = p: rest)
    for t in range(p + 1, 1, -1):       # equation t: 3^{ii[t-1]} T_t = A_{R_t} D_t - D_{t-1}
        E = A(P, allg[t - 1]) * D[t]
        e = ii[t - 1]
        Sprev = sorted(S | set(allg[t - 1])) if t <= p else sorted(S)   # S_{t-1}
        if t == p + 1:
            Sprev = sorted(set(rest))
        # node family for D_{t-1}
        F = subsets(range(r)) if broad else subsets(Sprev)
        F = [K for K in F if 3 ** ell(P, K) <= E]
        pcs = {}
        for K in F:
            L = ell(P, K)
            w = (E // 3 ** L) % 3 ** lam
            m = rng.random()
            if m < 0.45:
                v = w
            elif m < 0.6:
                v = 0
            elif m < 0.7:
                v = max(0, w - rng.randint(0, 3 ** rng.randint(0, 5)))
            elif m < 0.78:
                v = rng.randrange(3 ** lam)
            elif m < 0.9:
                cut = rng.randint(0, lam)
                v = (w // 3 ** cut) * 3 ** cut
            else:
                v = 3 ** rng.randint(1, lam) - 1       # clean piece made of 2s
            pcs[K] = v
        if collide and t - 1 >= 1 and len(allg[t - 2]) == 1:
            k = allg[t - 2][0]
            c0 = [K for K in F if k not in K and tuple(sorted(set(K) | {k})) in F]
            if c0:
                K0 = rng.choice(c0)
                K1 = tuple(sorted(set(K0) | {k}))
                alpha = rng.randint(1, 3 ** rng.randint(0, 3))
                mm = rng.randint(1, lam - 1)
                d0 = 3 ** mm - P['c'][k] * alpha
                if 0 < d0 < 3 ** lam:
                    pcs[K0] = d0
                    pcs[K1] = alpha
        low = E % 3 ** e
        v0 = pcs.get((), 0)
        v0 = v0 - v0 % 3 ** e + low
        if v0 >= 3 ** lam:
            v0 = low
        pcs[()] = v0
        Dm = sum(3 ** ell(P, K) * v for K, v in pcs.items())
        if Dm < 1 or Dm > E:
            return None
        assert (E - Dm) % 3 ** e == 0
        T[t] = (E - Dm) // 3 ** e
        D[t - 1] = Dm
        S = set(Sprev)
    num = A(P, allg[0]) * D[1] + 1
    assert num % 3 ** ii[0] == 0, "T_1 not integral"
    T[1] = num // 3 ** ii[0]
    return D, T, ii


def evaluate(P, ch, D, T, broad):
    groups, rest = ch
    p = len(groups)
    allg = list(groups) + [rest]
    r = P['r']
    Fall = subsets(range(r))
    Nn = [None] * (p + 1)
    S = set(rest)
    Sts = [None] * (p + 1)
    for t in range(p, 0, -1):
        Sts[t] = sorted(S)
        S |= set(allg[t - 1])
    for t in range(1, p + 1):
        F = Fall if broad else subsets(Sts[t])
        pcs = decompose(P, D[t], F)
        if pcs is None:
            return None
        Nn[t] = len(pcs)
    lhs = sum(s(T[t]) for t in range(1, p + 2))
    prod = 1
    for k in rest:
        prod *= 1 + P['sig'][k]
    rhsC = 1 + P['n'] * prod + sum(sig(P, allg[t - 1]) * Nn[t] for t in range(2, p + 1)) \
        + sig(P, allg[0]) * (Nn[1] - 1) + (sig(P, allg[0]) if len(allg[0]) >= 2 else 0)
    strong = P['n'] + 1 + sum(sig(P, G) for G in allg) - (sig(P, allg[0]) if len(allg[0]) == 1 else 0)
    needN = P['n'] + 2 + sum(defi(P, G) for G in allg)
    return lhs - rhsC, lhs - strong, lhs - needN


def partBC(P, rng, trials, broad, collide):
    res = {}
    for ch in chains(P['r']):
        best = [None, None, None]
        ok = 0
        for _ in range(trials):
            g = gen_chain(P, ch, rng, broad=broad, collide=collide)
            if g is None:
                continue
            D, T, ii = g
            ev = evaluate(P, ch, D, T, broad)
            if ev is None:
                continue
            ok += 1
            for j in range(3):
                if best[j] is None or ev[j] < best[j]:
                    best[j] = ev[j]
        res[label(ch)] = (best, ok, topdown(ch, P['r']))
    return res


# ---------------------------------------------------------------- part D
def partD():
    # r = 3, q = (1,1,1), n = 1: c_2 = c_3 = 1.  R_1 = {2}, D_1 = 3^{l_2} - 1: c_2 D_1 < 3^{l_2} ("short") but +1 carries.
    P = setup(1, (1, 1, 1))
    l2 = P['ls'][1]
    D1 = 3 ** l2 - 1
    i0 = 1
    T1 = (P['a'][1] * D1 + 1) // 3 ** i0
    assert (P['a'][1] * D1 + 1) % 3 ** i0 == 0
    claimed = s(D1) + 1        # s(T_1) >= s(D_1) + s(c D_1 + 1) as in the short-block argument
    return dict(l2=l2, sT1=s(T1), claimed=claimed)


if __name__ == '__main__':
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 4949)
    cases = [(2, (1, 1)), (2, (1, 3)), (2, (2, 1)), (1, (1, 1, 1)), (2, (1, 3, 7)), (1, (1, 2, 2))]
    print("== part A: per-step inequality for broad-clean D (collision K0, K0+{k}) ==")
    for n, qs in cases:
        P = setup(n, qs)
        w, ex = partA(P, rng)
        print(f"n={n} qs={qs} lam={P['lam']}: min [s(A_R D) - s(D) - sigma(R)N(D)] = {w}   example R={ex[0]} nodes={ex[1]}"
              f" lhs={ex[2]} rhs={ex[3]}" if ex else f"n={n} qs={qs}: no sample")
    for broad, collide, name in [(False, False, "B (restricted family, nodes in S_t)"),
                                 (True, False, "C (broad family, any K)"),
                                 (True, True, "C' (broad family + targeted collisions)")]:
        print(f"== part {name}: min slack [Theorem C bound, strong form, (N)] per order ==")
        for n, qs in cases:
            P = setup(n, qs)
            tr = trials if P['r'] == 2 else max(1, trials // 3)
            res = partBC(P, rng, tr, broad, collide)
            allmin = [min((v[0][j] for v in res.values() if v[0][j] is not None), default=None) for j in range(3)]
            print(f"n={n} qs={qs} h={P['h']} lam={P['lam']} l={P['ls']}: overall min slack {allmin}")
            for lab, (b, ok, td) in sorted(res.items(), key=lambda kv: (kv[1][0][0] is None, kv[1][0][0] or 0))[:5]:
                print(f"   {lab:10s} {'top-down' if td else 'inner':8s} valid {ok:4d}  min slack C={b[0]} strong={b[1]} N={b[2]}")
            viol = [lab for lab, (b, ok, td) in res.items() if b[0] is not None and b[0] < 0]
            print(f"   Theorem C bound violations: {viol}")
    print("== part D: remark, t = 1 with c_{R_1} D_1 = 3^{l_min} - 1 ==")
    print("  ", partD())

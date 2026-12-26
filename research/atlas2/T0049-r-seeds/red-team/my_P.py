"""Red team T0049: random test of condition (P) from README "Co zbývá" and of its Lemma-O-weakened form (P').

(P)  s(A_{R_t} D_t) >= s_W(D_t) + sigma(R_t),                      W = supp(E_{t+1}), 2 <= t <= p
(P') s(A_{R_t} D_t) >= s_W(D_t) - #{g not in W : (D_t)_g = 1} + sigma(R_t)
t = 1 analogue: s(T_1) >= s_W(D_1) [- #1s outside W] + 1 + [|R_1| >= 2] sigma(R_1),  W = supp(E_2).
(P) for all t plus Lemma O implies the strong form and (N); (P') is what Lemma O actually allows.
Chains are built as in my_vetaC.gen_chain (restricted clean), then each D_{t-1} is perturbed by single digits in the gaps
(+d 3^g) and by borrows (-3^g, giving a block of 2s), keeping the congruence and 1 <= D_{t-1} <= E_t.
Reports the number of steps tested, violations of (P) and (P'), the minimum of LHS - RHS, and (N) slack of the chain.
Usage: python3 my_P.py [trials_per_order] [seed]
"""
import sys, random, importlib.util, os
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("mv", os.path.join(here, "my_vetaC.py"))
mv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mv)
s = mv.s


def digs(x):
    d = []
    while x:
        x, r = divmod(x, 3)
        d.append(r)
    return d


def gen(P, ch, rng):
    groups, rest = ch
    p = len(groups)
    allg = list(groups) + [rest]
    r, lam, h = P['r'], P['lam'], P['h']
    i0 = rng.randint(1, h) if rng.random() < 0.6 else rng.randint(1, min(h, P['n']))
    ii = [i0]
    for t in range(1, p + 1):
        ii.append(min(lam - 1, ii[-1] + rng.choice([0, 0, 0, 1, 2])))
    D = [None] * (p + 2)
    T = [None] * (p + 2)
    D[p + 1] = P['U']
    S = set(rest)
    for t in range(p + 1, 1, -1):
        E = mv.A(P, allg[t - 1]) * D[t]
        e = ii[t - 1]
        Sprev = sorted(set(rest)) if t == p + 1 else sorted(S | set(allg[t - 1]))
        F = [K for K in mv.subsets(Sprev) if 3 ** mv.ell(P, K) <= E]
        pcs = {}
        for K in F:
            L = mv.ell(P, K)
            w = (E // 3 ** L) % 3 ** lam
            m = rng.random()
            pcs[K] = w if m < 0.6 else (0 if m < 0.75 else (w // 3 ** (c := rng.randint(0, lam))) * 3 ** c)
        low = E % 3 ** e
        v0 = pcs.get((), 0)
        pcs[()] = v0 - v0 % 3 ** e + low
        Dm = sum(3 ** mv.ell(P, K) * v for K, v in pcs.items())
        # perturbations: gap digits and borrows
        top = len(digs(E))
        for _ in range(rng.choice([0, 1, 1, 2, 3])):
            g = rng.randint(e, max(e, top - 1))
            if rng.random() < 0.5:
                cand = Dm + rng.choice([1, 2]) * 3 ** g
            else:
                cand = Dm - 3 ** g
            if 1 <= cand <= E:
                Dm = cand
        if Dm < 1 or Dm > E:
            return None
        assert (E - Dm) % 3 ** e == 0
        T[t] = (E - Dm) // 3 ** e
        D[t - 1] = Dm
        S = set(Sprev)
    num = mv.A(P, allg[0]) * D[1] + 1
    assert num % 3 ** ii[0] == 0
    T[1] = num // 3 ** ii[0]
    return D, T, ii


def test(P, ch, D, T):
    groups, rest = ch
    p = len(groups)
    allg = list(groups) + [rest]
    out = []
    for t in range(1, p + 1):
        Enext = mv.A(P, allg[t]) * D[t + 1]
        Wd = digs(Enext)
        dd = digs(D[t])
        sW = sum(v for g, v in enumerate(dd) if g < len(Wd) and Wd[g])
        ones_out = sum(1 for g, v in enumerate(dd) if v == 1 and not (g < len(Wd) and Wd[g]))
        if t >= 2:
            lhs = s(mv.A(P, allg[t - 1]) * D[t])
            rhs = sW + mv.sig(P, allg[t - 1])
        else:
            lhs = s(T[1])
            rhs = sW + 1 + (mv.sig(P, allg[0]) if len(allg[0]) >= 2 else 0)
        out.append((t, lhs - rhs, lhs - rhs + ones_out))
    needN = P['n'] + 2 + sum(mv.defi(P, G) for G in allg)
    return out, sum(s(T[t]) for t in range(1, p + 2)) - needN


if __name__ == '__main__':
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 77)
    for n, qs in [(2, (1, 1)), (2, (1, 3)), (1, (1, 1, 1)), (1, (1, 2, 2)), (2, (1, 3, 7))]:
        P = mv.setup(n, qs)
        steps = vP = vPp = 0
        mP = mPp = None
        minN = None
        ex = None
        for ch in mv.chains(P['r']):
            for _ in range(trials if P['r'] == 2 else trials // 3):
                g = gen(P, ch, rng)
                if g is None:
                    continue
                D, T, ii = g
                res, slN = test(P, ch, D, T)
                minN = slN if minN is None else min(minN, slN)
                for t, a, b in res:
                    steps += 1
                    vP += a < 0
                    vPp += b < 0
                    if mP is None or a < mP:
                        mP = a
                        ex = (mv.label(ch), t, a, b, slN)
                    mPp = b if mPp is None else min(mPp, b)
        print(f"n={n} qs={qs}: steps {steps}, (P) violations {vP} (min {mP}), (P') violations {vPp} (min {mPp}),"
              f" min (N) slack of these chains {minN}; worst (P) example (order, t, P, P', N-slack) = {ex}", flush=True)

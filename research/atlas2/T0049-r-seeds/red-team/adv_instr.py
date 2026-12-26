"""Red team T0049: instrumented copy of adv.py (same search), reporting what kind of D_t the search visits.

For every accepted state (and for the final best state of each restart) each D_t (1 <= t <= p) is classified as
  clean_r : level-clean with nodes K in S_t = [r] minus P_t (restricted family, Theorem C as proved)
  clean_b : level-clean with nodes K anywhere in [r] but not clean_r (broad family of README)
  short   : not clean, but c_{R_t} D_t < 3^{l_min R_t}   (Theorem T / remark)
  other   : neither (outside all proved cases)
and for 'other' we record the number of nonzero digits outside all windows [l(K), l(K)+lambda) and the longest run of 2s
there (borrow blocks).  lambda = h + 2n + g - 1 with g = 6 as in drec.setup.
Usage: python3 adv_instr.py <dir with drec.py and adv.py> [restarts] [steps] [seed]
"""
import sys, random, itertools, collections
sys.path.insert(0, sys.argv[1])
import drec
import adv


def evaluate_full(P, chain, ii, Ts):
    groups, rest = chain
    p = len(groups)
    allg = list(groups) + [rest]
    D = [None] * (p + 2)
    D[p + 1] = P['U']
    for t in range(p + 1, 1, -1):
        X = drec.A(P, allg[t - 1]) * D[t]
        Dm = X - 3 ** ii[t - 1] * Ts[t]
        if Dm < 1:
            return None, None
        D[t - 1] = Dm
    if Ts[p + 1] <= 0:
        return None, None
    num = drec.A(P, allg[0]) * D[1] + 1
    if num % 3 ** ii[0]:
        return None, None
    T1 = num // 3 ** ii[0]
    cost = adv.s(T1) + sum(adv.s(Ts[t]) for t in range(2, p + 2))
    need = P['n'] + 2 + sum(drec.defi(P, g) for g in allg)
    return cost - need, D


def subsets(S):
    S = sorted(S)
    return [K for m in range(len(S) + 1) for K in itertools.combinations(S, m)]


def classify(P, chain, D):
    groups, rest = chain
    p = len(groups)
    allg = list(groups) + [rest]
    lam = P['h'] + 2 * P['n'] + 6 - 1
    r = P['r']
    lev = lambda K: sum(P['ls'][k] for k in K)
    S = set(rest)
    out = []
    Sts = {}
    for t in range(p, 0, -1):
        Sts[t] = set(S)
        S |= set(allg[t - 1])
    for t in range(1, p + 1):
        x = D[t]
        def clean(F):
            rest_ = x
            for K in F:
                L = lev(K)
                rest_ -= ((x // 3 ** L) % 3 ** lam) * 3 ** L
            return rest_ == 0
        Rt = allg[t - 1]
        if clean(subsets(Sts[t])):
            out.append(('clean_r', 0, 0))
            continue
        if clean(subsets(range(r))):
            out.append(('clean_b', 0, 0))
            continue
        cR = 1
        for k in Rt:
            cR *= P['c'][k]
        if cR * x < 3 ** P['ls'][min(Rt)]:
            out.append(('short', 0, 0))
            continue
        # digits outside all windows
        wins = sorted((lev(K), lev(K) + lam) for K in subsets(range(r)))
        digs = []
        y = x
        while y:
            y, d = divmod(y, 3)
            digs.append(d)
        inwin = [False] * len(digs)
        for a, b in wins:
            for g in range(a, min(b, len(digs))):
                inwin[g] = True
        nz = sum(1 for g, d in enumerate(digs) if d and not inwin[g])
        run = best = 0
        for g, d in enumerate(digs):
            if not inwin[g] and d == 2:
                run += 1
                best = max(best, run)
            else:
                run = 0
        out.append(('other', nz, best))
    return out


def run(P, chain, rng, restarts, steps, stats):
    best = None
    best_cls = None
    E = adv.edges(P)
    for _ in range(restarts):
        for _try in range(200):
            ii, Ts = adv.start(P, chain, rng)
            v, D = evaluate_full(P, chain, ii, Ts)
            if v is not None:
                break
        if v is None:
            continue
        p = len(chain[0])
        for _ in range(steps):
            t = rng.randint(2, p + 1)
            L = max(1, Ts[t].bit_length() * 2 // 3 + 2)
            mode = rng.random()
            if mode < 0.4:
                g = rng.randint(0, L)
            else:
                base = rng.choice(E) - ii[t - 1]
                g = max(0, base + rng.randint(-P['h'] - 3, P['h'] + 3))
            k = rng.choice([1, 1, 1, 2, 3, 5, 8])
            delta = rng.choice([1, 2]) * (3 ** k - 1) // 2 * 3 ** g if rng.random() < 0.5 else rng.choice([1, 2]) * 3 ** g
            delta *= rng.choice([1, -1])
            new = Ts[t] + delta
            if new < 0:
                continue
            old = Ts[t]
            Ts[t] = new
            w, Dw = evaluate_full(P, chain, ii, Ts)
            if w is not None and w <= v:
                v, D = w, Dw
                for c in classify(P, chain, D):
                    stats['accepted'][c[0]] += 1
                    if c[0] == 'other':
                        stats['other_nz'].append(c[1])
                        stats['other_run2'].append(c[2])
            else:
                Ts[t] = old
        cls = classify(P, chain, D)
        for c in cls:
            stats['final'][c[0]] += 1
        if best is None or v < best:
            best, best_cls = v, cls
    return best, best_cls


if __name__ == '__main__':
    restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    steps = int(sys.argv[3]) if len(sys.argv) > 3 else 3000
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 11
    rng = random.Random(seed)
    cases = [(2, (1, 1)), (2, (1, 3)), (1, (1, 1, 1)), (2, (2, 2, 2))]
    for n, qs in cases:
        P = drec.setup(n, qs)
        stats = dict(accepted=collections.Counter(), final=collections.Counter(), other_nz=[], other_run2=[])
        print(f"n={n} qs={qs} h={P['h']} l={P['ls']}", flush=True)
        for ch in drec.chains(P['r']):
            if not ch[0]:
                continue
            b, cls = run(P, ch, rng, restarts, steps, stats)
            if not drec.topdown(ch, P['r']):
                print(f"   {drec.label(ch):10s} inner  min slack {b}  D-classes at best: {[c[0] for c in cls] if cls else None}")
        nz, r2 = stats['other_nz'], stats['other_run2']
        print(f"   accepted-state D_t classes: {dict(stats['accepted'])}")
        print(f"   final-state D_t classes:    {dict(stats['final'])}")
        if nz:
            print(f"   'other' D_t: nonzero gap digits median {sorted(nz)[len(nz)//2]} max {max(nz)};"
                  f" longest gap run of 2s median {sorted(r2)[len(r2)//2]} max {max(r2)}")

"""T0049 adversarial search on the D-recurrence (exploratory).
Start from cheap chains of drec.sample, then perturb T_t (t = 2..p+1) by +-3^g (g random, biased to window edges and gaps)
and keep perturbations that lower the slack  sum_t s(T_t) - (n + 2 + sum_t def(R_t)).  Reports the minimum slack per chain.
Usage: python3 adv.py <drec dir> [restarts] [steps] [seed]"""
import sys, random, itertools
sys.path.insert(0, sys.argv[1])
import drec

TAB = [0]*(3**10)
for v in range(1, 3**10):
    TAB[v] = TAB[v//3] + v % 3
POW = [3**10]
while POW[-1].bit_length() < 200000:
    POW.append(POW[-1]**2)

def s(x):
    if x < 0: return None
    if x < 3**10: return TAB[x]
    j = 0
    while j + 1 < len(POW) and POW[j+1] <= x: j += 1
    hi, lo = divmod(x, POW[j])
    return s(hi) + s(lo)

def evaluate(P, chain, ii, Ts):
    """Ts[t] for t=2..p+1 given; compute D's and T_1; return slack or None if infeasible"""
    groups, rest = chain
    p = len(groups); allg = list(groups) + [rest]
    D = [None]*(p+2); D[p+1] = P['U']
    for t in range(p+1, 1, -1):
        X = drec.A(P, allg[t-1]) * D[t]
        Dm = X - 3**ii[t-1] * Ts[t]
        if Dm < 1: return None
        D[t-1] = Dm
    if Ts[p+1] <= 0: return None
    num = drec.A(P, allg[0]) * D[1] + 1
    if num % 3**ii[0]: return None
    T1 = num // 3**ii[0]
    cost = s(T1) + sum(s(Ts[t]) for t in range(2, p+2))
    need = P['n'] + 2 + sum(drec.defi(P, g) for g in allg)
    return cost - need

def start(P, chain, rng):
    """reuse drec.sample's construction but keep the internals: re-implement minimal version"""
    groups, rest = chain
    p = len(groups); allg = list(groups) + [rest]
    i0 = rng.randint(1, P['h']) if rng.random() < 0.5 else rng.randint(1, P['n'])
    ii = [i0]
    for t in range(1, p+1): ii.append(ii[-1] + rng.choice([0, 0, 0, 0, 1]))
    pos = drec.windows(P, 0); bounds = pos + [10**9]
    D = [None]*(p+2); D[p+1] = P['U']; Ts = [None]*(p+2)
    for t in range(p+1, 1, -1):
        X = drec.A(P, allg[t-1]) * D[t]; e = ii[t-1]
        low = X % 3**e; hi = X - low; keep = 0
        for k in range(len(pos)):
            lo_, up_ = bounds[k], bounds[k+1]
            part = (hi // 3**lo_) % (3**(up_-lo_)) * 3**lo_ if up_ < 10**8 else (hi // 3**lo_) * 3**lo_
            if rng.random() < 0.5: keep += part
        Dm = keep + low
        if Dm < 1: Dm = low + 3**e if low == 0 else low
        Ts[t] = (X - Dm) // 3**e
        D[t-1] = Dm
    return ii, Ts

def edges(P):
    pos = sorted(set(drec.windows(P, 0)))
    return pos

def run(P, chain, rng, restarts, steps):
    best = None
    E = edges(P)
    for _ in range(restarts):
        for _try in range(200):
            ii, Ts = start(P, chain, rng)
            v = evaluate(P, chain, ii, Ts)
            if v is not None: break
        if v is None: continue
        p = len(chain[0])
        for _ in range(steps):
            t = rng.randint(2, p+1)
            L = max(1, Ts[t].bit_length() * 2 // 3 + 2)
            mode = rng.random()
            if mode < 0.4:
                g = rng.randint(0, L)
            else:
                base = rng.choice(E) - ii[t-1]
                g = max(0, base + rng.randint(-P['h'] - 3, P['h'] + 3))
            k = rng.choice([1, 1, 1, 2, 3, 5, 8])     # run length: add/subtract a block
            delta = rng.choice([1, 2]) * (3**k - 1) // 2 * 3**g if rng.random() < 0.5 else rng.choice([1, 2]) * 3**g
            delta *= rng.choice([1, -1])
            new = Ts[t] + delta
            if new < 0: continue
            old = Ts[t]; Ts[t] = new
            w = evaluate(P, chain, ii, Ts)
            if w is not None and w <= v:
                v = w
            else:
                Ts[t] = old
        if best is None or v < best: best = v
    return best

if __name__ == '__main__':
    restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    steps = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    rng = random.Random(seed)
    import os
    import ast
    cases = ast.literal_eval(os.environ.get('CASES', '[(2, (1, 3)), (2, (1, 3, 7)), (3, (1, 2, 5)), (2, (2, 2, 2)), (1, (1, 1, 1)), (1, (1, 2, 2))]'))
    for n, qs in cases:
        P = drec.setup(n, qs)
        print(f"n={n} qs={qs} h={P['h']} sigma={P['sig']} l={P['ls']}", flush=True)
        res = []
        for ch in drec.chains(P['r']):
            if not ch[0]: continue
            b = run(P, ch, rng, restarts, steps)
            res.append((b, drec.label(ch), drec.topdown(ch, P['r'])))
        res.sort(key=lambda x: (x[0] is None, x[0] if x[0] is not None else 0))
        for b, lab, td in res[:6]:
            print(f"   {lab:12s} min slack {b}  {'top-down' if td else 'inner run'}", flush=True)
        print(f"   violations: {sum(1 for b, _, _ in res if b is not None and b < 0)}", flush=True)

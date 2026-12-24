"""Resume the T0020 construction (build.py, same loop body) from a pickled S_upto_K0 to Kmax (T0023)."""
import sys, time, pickle
from build import *
def build_resume(S, K0, Kmax, log=sys.stdout):
    T_alpha = compute_T_alpha()
    print('T_alpha =', T_alpha, file=log)
    # sanity: Algorithm 1 for alpha = delta(2) gives exactly {(3,3)}
    info = []
    for k in range(K0, Kmax):
        k1 = k + 1
        t0 = time.time()
        out = {}
        V = V_set(k1)
        # case (1): products
        nprod = 0
        if k1 == 2:
            S1p = [(f, C) for f, C in S[1].items() if f not in (leaf(1), leaf(3))]
            for a in range(len(S1p)):
                for b in range(a, len(S1p)):
                    f, C = S1p[a]; g, D = S1p[b]
                    truncate(product(f, g), C + D, k1, out)
                    for c in range(b, len(S1p)):
                        h, E = S1p[c]
                        truncate(product(product(f, g), h), C + D + E, k1, out)
        else:
            for i in range(2, k + 1):
                j = k + 2 - i
                if i > j:
                    break
                Si = [(f, C, ldp.delta0(f, C)) for f, C in S[i].items() if f not in (leaf(1), leaf(3))]
                Sj = [(f, C, ldp.delta0(f, C)) for f, C in S[j].items() if f not in (leaf(1), leaf(3))]
                Sj.sort(key=lambda t: t[2])
                s = k1 * ldp.ALPHA
                for f, C, d0 in Si:
                    for g, D, e0 in Sj:
                        if d0 + e0 > s + 1e-9:
                            break
                        if cmp_defect(C + D, val1(f) * val1(g), k1) >= 0:
                            continue
                        nprod += 1
                        truncate(product(f, g), C + D, k1, out)
        # case (2) (+ case (3) with S_1' -- empty for alpha = delta(2), kept for generality)
        S1p = [(f, C) for f, C in S[1].items() if f not in (leaf(1), leaf(3))]
        nplus = 0
        for f, C in S[k].items():
            f1 = val1(f)
            for b in V:
                cb = cost(b)
                if cmp_defect(cb + C, 2 * f1, k1) >= 0:
                    continue
                nplus += 1
                p = plus(f, b)
                truncate(p, C + cb, k1, out)
                for g, D in S1p:
                    truncate(product(g, p), C + cb + D, k1, out)
        # cases (4),(5)
        for n in T_alpha:
            truncate(leaf(n), cost(n), k1, out)
            for g, D in S1p:
                truncate(leaf(n * g[0]), cost(n * g[0]), k1, out)
        S[k1] = out
        dt = time.time() - t0
        degs = {}
        for f in out:
            d = ldp.deg(f)
            degs[d] = degs.get(d, 0) + 1
        rec = dict(k=k1, size=len(out), V=V, nprod=nprod, nplus=nplus, secs=round(dt, 2),
                   degs=dict(sorted(degs.items())))
        info.append(rec)
        print(rec, file=log, flush=True)
    return S, info
if __name__ == '__main__':
    K0, Kmax = int(sys.argv[1]), int(sys.argv[2])
    S = pickle.load(open('S_upto_%d.pkl' % K0, 'rb'))
    t = time.time(); S, info = build_resume(S, K0, Kmax); print('secs', round(time.time() - t, 1), flush=True)
    pickle.dump(S, open('S_upto_%d.pkl' % Kmax, 'wb'))

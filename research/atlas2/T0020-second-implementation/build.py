"""Build covering sets S_k of B_{k alpha}, alpha = delta(2), following the proof of
Theorem 4.10 of arXiv:1310.2894 (= Algorithm 2 of A45) + truncation (Algorithm 5).

Invariant maintained (by induction on k):
   every leader N with delta(N) < k*alpha is efficiently 3-represented by a pair in S_k.

Pruning steps used (each keeps the invariant):
 P1 (A45 proof of Alg. 2) (1,1) and (3,3) are never used as factors in products.
 P2 (TCS Thm 4.8 / A45 Alg. 5) each candidate pair is replaced by its truncation to
    k*alpha: every exponent tuple with delta_{f,C}(e) < k*alpha is kept, with the same
    represented number and the same complexity budget C + 3 sum e; a leader N in
    B_{k alpha} efficiently represented at e has delta_{f,C}(e) = delta(N) < k alpha.
 P3 dedup of identical trees (keep smallest C; a larger C represents nothing efficiently).
 P4 'useless' pairs dropped (ldp.useless): tree complexity < C (represents nothing
    efficiently), or root label w with 3|w and ||w|| = ||w/3||+3 (or w = 3 with
    children): then every efficiently represented N has ||N|| = ||N/3|| + 3, so N is
    not a leader.  Only leaders need to be covered: Thm 2.9 / AZ Thm 4.4 uses leaders
    u,v (AZ Prop 3.7) in case (1) and a leader a' (with a = 3^l a') in case (2).
    Both properties are inherited by truncations (Prop 4.1(4): same numbers, same budget),
    so they may be applied before truncating.
 P5 refined addend bound in case (2): AZ Thm 4.4(2) gives delta(a) + ||b|| <
    (k+1)alpha + 3log3 2 with a = 3^l a', a' efficiently 3-represented by (f,C) at e,
    delta(a) = delta(a') = delta_{f,C}(e) >= delta_{f,C}(0,..,0) (TCS Prop 2.14,
    delta_{f,C} increasing).  So only b with ||b|| + delta_{f,C}(0) < (k+1)alpha + 3log3 2.
 P6 products f (x) g are only formed when delta_f(0) + delta_g(0) < (k+1)alpha
    (delta_{f(x)g}(e,e') = delta_f(e) + delta_g(e'), otherwise the truncation is empty).
"""
import sys, time, math, pickle, os
from fractions import Fraction
import ldp
from ldp import cost, cmp_defect, leaf, plus, product, truncate, val1, lead, useless

OUT = os.path.dirname(os.path.abspath(__file__))


def solid(b):
    cb = cost(b)
    return all(cost(a) + cost(b - a) > cb for a in range(1, b // 2 + 1))


def compute_T_alpha():
    # n - 1 < 1/(3^((1-alpha)/3) - 1)
    bound = 1 / (3 ** ((1 - ldp.ALPHA) / 3) - 1) + 1
    T = [1]
    for n in range(2, int(bound) + 2):
        if not n - 1 < bound - 1:
            continue
        # m-irreducible
        if any(n % u == 0 and cost(u) + cost(n // u) == cost(n) for u in range(2, n)):
            continue
        if any(solid(b) and cost(n) == cost(n - b) + cost(b) for b in range(2, n // 2 + 1)):
            continue
        T.append(n)
    return T


def V_set(k1):
    """solid b with ||b|| < k1*alpha + 3 log3 2   (||b|| - 3log3 2 < k1 alpha)"""
    out = []
    for b in range(1, 200):
        if cmp_defect(cost(b), 2, k1) < 0 and solid(b):
            out.append(b)
    return out


def build(Kmax, log=sys.stdout):
    T_alpha = compute_T_alpha()
    print('T_alpha =', T_alpha, file=log)
    S = {1: {leaf(3): 3}}     # B_alpha = {3}  (AZ Prop 5.3)
    # sanity: Algorithm 1 for alpha = delta(2) gives exactly {(3,3)}
    info = []
    for k in range(1, Kmax):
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
    Kmax = int(sys.argv[1])
    t = time.time()
    S, info = build(Kmax)
    print('total secs', round(time.time() - t, 1))
    with open(os.path.join(OUT, 'S_upto_%d.pkl' % Kmax), 'wb') as fh:
        pickle.dump(S, fh)
    for k in (Kmax,):
        with open(os.path.join(OUT, 'S%d.txt' % k), 'w') as fh:
            for f, C in sorted(S[k].items(), key=lambda t: (ldp.deg(t[0]), t[1], t[0])):
                fh.write('%s : %d\n' % (ldp.to_str(f), C))

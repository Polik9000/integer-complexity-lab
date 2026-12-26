"""T0022, refined: rigorous bound on log2 s(n) - delta(n) over all n efficiently represented by a pair (f, C).
For a subset L of variables declared "large" (e_i > E) and values e_i in [0, E] for the others, every n = f(3^e) in that
region satisfies s(n) <= sum_S s(P_S(small)) (f = sum_S x_L^S P_S(x_small); subadditivity, s(3^k m) = s(m)) and
delta(n) >= delta_{f,C}(small, large = E+1) (TCS 2016 Prop. 2.14: delta_{f,C} increases in each variable).
The maximum over all regions bounds sup log2 s - delta over the pair.  Exponents: variable x = 3^{e}, e >= 0."""
import math, os, sys, itertools
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T0015-alg8-certificate'))
from ldp import parse_line, t_poly, t_eval1, fmt
L3 = math.log(3)
def s3(n):
    s = 0
    while n: s += n % 3; n //= 3
    return s
def pair_bound(t, C, E):
    poly, d = t_poly(t)                       # dict bitmask -> coeff
    best = -1e9; arg = None
    for Lmask in range(1 << d):
        small = [i for i in range(d) if not (Lmask >> i) & 1]
        for vals in itertools.product(range(E + 1), repeat=len(small)):
            ev = dict(zip(small, vals))
            # P_S(small) for S subset of L
            P = {}
            for m, c in poly.items():
                S = m & Lmask; v = c
                for i in small:
                    if (m >> i) & 1: v *= 3**ev[i]
                P[S] = P.get(S, 0) + v
            sb = sum(s3(v) for v in P.values() if v)
            # delta at the region's minimum point: small vals, large = E+1
            x = [3**ev[i] if i in ev else 3**(E + 1) for i in range(d)]
            fx = 0
            for m, c in poly.items():
                v = c
                for i in range(d):
                    if (m >> i) & 1: v *= x[i]
                fx += v
            esum = sum(ev.values()) + (E + 1) * bin(Lmask).count('1')
            delta = C + 3 * esum - 3 * math.log(fx) / L3
            b = math.log2(sb) - delta
            if b > best: best, arg = b, (Lmask, vals)
    return best, arg, d
if __name__ == '__main__':
    pairs = [parse_line(l.strip()) for l in open(sys.argv[1]) if l.strip() and ' : ' in l]
    target = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
    Es = [1, 2, 4, 6, 10]
    worst = []
    for t, C in pairs:
        best = None
        for E in Es:
            b, arg, d = pair_bound(t, C, E)      # every E gives a valid bound; keep the smallest
            if best is None or b < best[0]: best = (b, E, arg)
            if best[0] <= target or (d - 0) * math.log(E + 2) > 14: break
        worst.append((best[0], fmt(t), C, best[1], best[2]))
    worst.sort(reverse=True)
    print('pairs', len(pairs), 'target', target, 'max bound', round(worst[0][0], 5), 'pairs above target', sum(1 for w in worst if w[0] > target))
    for w in worst[:12]: print(round(w[0], 5), w[1], ':', w[2], 'E', w[3], 'region', w[4])

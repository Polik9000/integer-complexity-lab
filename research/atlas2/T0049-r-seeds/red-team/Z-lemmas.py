#!/usr/bin/env python3
"""Z-lemmas.py -- numerical sanity check of the qualitative content of Lemma A (Krok 4) and Lemma C (Krok 6) of
ZAROVNANI.md on ALL chains with cost <= B (exhaustive enumeration from Z-enum.py).
For each nonzero trit of X_1 we record the signed offset to the nearest level l(K), K any subset of [r];
for each nonzero trit of X_t (t>=2) the signed offset to the nearest level l(K) over ALL K, and we count trits whose
nearest level has K not subset of S_{t-1} ("misaligned", Lemma C says: none, for Gamma large).
Also checks the case split of Krok 8: z_{t,emptyset} = Z_t mod 3^(l_1 - d) must be >= 1 (d = 3 + max shift seen)."""
import sys, importlib.util, os, ast
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('zenum', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Z-enum.py'))
Z = importlib.util.module_from_spec(spec); spec.loader.exec_module(Z)

def nearest(g, levels):
    return min(levels, key=lambda lv: (abs(g - lv[0]), lv[0]))

def main(cases, extraB):
    for case in cases:
        n, q, G = case[:3]
        inst = Z.make_instance(n, q, G, levels=case[3] if len(case) > 3 else None)
        r = inst['r']; l = inst['l']
        alllev = [(sum(l[k] for k in K), set(K)) for K in Z.subsets(list(range(r)))]
        x1 = {}; xt = {}; mis = 0; zbad = 0; nch = 0
        for order in Z.all_orders(r):
            blocks, rest = order
            groups = [list(b) for b in blocks] + [list(rest)]
            p = len(blocks)
            B = Z.need(inst, order) + extraB
            chains, _ = Z.enum_chains(inst, order, B)
            P = [[]]
            for g_ in groups: P.append(P[-1] + g_)
            for X, D, c in chains:
                nch += 1
                for g, d in enumerate(Z.trits(X[0])):
                    if d:
                        lv, K = nearest(g, alllev); off = g - lv
                        lo, hi = x1.get(c, (0, 0)); x1[c] = (min(lo, off), max(hi, off))
                for t in range(2, p + 2):
                    St = set(range(r)) - set(P[t - 1])
                    for g, d in enumerate(Z.trits(X[t - 1])):
                        if d:
                            lv, K = nearest(g, alllev); off = g - lv
                            if not K <= St: mis += 1
                            lo, hi = xt.get(c, (0, 0)); xt[c] = (min(lo, off), max(hi, off))
                # Krok 8 case split: Z_t = A_{P_t} D_t + 1 mod 3^(l_1 - 8)
                for t in range(1, p + 1):
                    Zt = Z.A(inst, P[t]) * D[t] + 1
                    if Zt % 3 ** (l[0] - 8) == 0: zbad += 1
        print('=== n=%d q=%s l=%s h=%d  chains=%d  misaligned X_t trits=%d  z_empty==0 cases=%d' % (n, q, l, inst['h'], nch, mis, zbad))
        print('  X_1   cost:[min,max offset] ' + ' '.join('%d:[%d,%d]' % (c, *x1[c]) for c in sorted(x1)))
        print('  X_t>1 cost:[min,max offset] ' + ' '.join('%d:[%d,%d]' % (c, *xt[c]) for c in sorted(xt)))

if __name__ == '__main__':
    main(ast.literal_eval(sys.argv[1]), int(sys.argv[2]))

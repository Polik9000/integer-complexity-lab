#!/usr/bin/env python3
"""Z-q2fix.py -- numerical check of the one-line replacement for the case split in Krok 8 (proposed fix, Z-phase2.md):
piecewise identity in the window K = P_{t-1}:   z_{t-1,P_{t-1}} = 3^delta * (e_{t,0} - x_{t,0}) = 3^delta * d_{t-1,0},
where z_{t-1,P} is the piece of Z_{t-1} = A_{P_{t-1}} D_{t-1} + 1 in the window starting at l(P_{t-1}) - delta and
d_{t-1,0} is the piece of D_{t-1} in the window emptyset (= D_{t-1} mod 3^W).  Practical delta, W; all chains cost <= B.
No (Q2) is assumed: instances with q_k = 1 are included."""
import sys, importlib.util, os, ast
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('zenum', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Z-enum.py'))
Z = importlib.util.module_from_spec(spec); spec.loader.exec_module(Z)

def main(cases, extraB, delta):
    for case in cases:
        n, q, G = case[:3]
        inst = Z.make_instance(n, q, G, levels=case[3] if len(case) > 3 else None)
        r = inst['r']; l = inst['l']; h = inst['h']
        W = h + n + 2 * delta + 4          # piece width used for D and Z (needs W < l_1 - delta)
        assert W < l[0] - delta
        ok = bad = 0
        for order in Z.all_orders(r):
            blocks, rest = order
            groups = [list(b) for b in blocks] + [list(rest)]
            p = len(blocks)
            P = [[]]
            for g_ in groups: P.append(P[-1] + g_)
            for X, D, c in Z.enum_chains(inst, order, Z.need(inst, order) + extraB)[0]:
                for t in range(2, p + 2):
                    Pt1 = P[t - 1]
                    Zt1 = Z.A(inst, Pt1) * D[t - 1] + 1
                    base = sum(l[k] for k in Pt1) - delta
                    z = (Zt1 // 3 ** base) % 3 ** W
                    d0 = D[t - 1] % 3 ** W
                    if z == 3 ** delta * d0: ok += 1
                    else: bad += 1
        print('n=%d q=%s l=%s delta=%d W=%d: identity z_{t-1,P_{t-1}} = 3^delta d_{t-1,0} holds %d, fails %d' % (n, q, l, delta, W, ok, bad))

if __name__ == '__main__':
    main(ast.literal_eval(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))

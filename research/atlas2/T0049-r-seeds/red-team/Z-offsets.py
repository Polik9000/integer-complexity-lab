#!/usr/bin/env python3
"""Z-offsets.py -- where do the non-window trits of D_t sit?  For every chain with cost <= B (exhaustive, via
Z-enum.enum_chains) and every D_t, each nonzero trit at position g is assigned to the nearest level l(K), K subset S_t,
and we record the signed offset g - l(K).  Prints, per cost, the min and max offset over all chains
(offsets in [0, h+n) are 'inside the natural window').  Also flags offsets relative to K not subset of S_t."""
import sys, importlib.util, os, itertools, ast
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('zenum', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Z-enum.py'))
Z = importlib.util.module_from_spec(spec); spec.loader.exec_module(Z)

def main(cases, extraB):
    for case in cases:
        n, q, G = case[:3]
        inst = Z.make_instance(n, q, G, levels=case[3] if len(case) > 3 else None)
        r = inst['r']; l = inst['l']
        print('=== n=%d q=%s l=%s h=%d' % (n, q, l, inst['h']))
        bycost = {}
        for order in Z.all_orders(r):
            blocks, rest = order
            groups = [list(b) for b in blocks] + [list(rest)]
            p = len(blocks)
            B = Z.need(inst, order) + extraB
            chains, _ = Z.enum_chains(inst, order, B)
            for X, D, c in chains:
                P = []
                for t in range(1, p + 1):
                    P = P + groups[t - 1]
                    St = sorted(set(range(r)) - set(P))
                    levels = sorted(sum(l[k] for k in K) for K in Z.subsets(St))
                    for g, d in enumerate(Z.trits(D[t])):
                        if not d: continue
                        # nearest level at or below g+slack: choose level minimizing |g-lev| but prefer the window [lev, ...)
                        off = min((g - lev for lev in levels), key=abs)
                        lo, hi = bycost.get(c, (0, 0))
                        bycost[c] = (min(lo, off), max(hi, off))
        print('  cost: [min offset, max offset] of nonzero D_t trits relative to nearest level l(K), K in S_t')
        print('  ' + '  '.join('%d:[%d,%d]' % (c, *bycost[c]) for c in sorted(bycost)))

if __name__ == '__main__':
    main(ast.literal_eval(sys.argv[1]), int(sys.argv[2]))

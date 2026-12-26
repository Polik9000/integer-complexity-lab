#!/usr/bin/env python3
"""Z-selftest3.py -- generic brute-force cross-check of Z-enum.enum_chains for r=2,3 with tiny levels.
Brute force: recurse top-down over ALL integer D_p in [1, A_rest U], D_{t-1} in [1, A_{R_t} D_t] (and D_0=-1),
keep chains with 3 | X_t, X_t >= 0 and cost <= B. Compares the sets of (D_0..D_{p+1}, cost)."""
import sys, importlib.util, os
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('zenum', os.path.join(os.path.dirname(__file__), 'Z-enum.py'))
Z = importlib.util.module_from_spec(spec); spec.loader.exec_module(Z)

def brute(inst, order, B):
    blocks, rest = order
    groups = [list(b) for b in blocks] + [list(rest)]
    p = len(blocks)
    U = inst['U']
    res = []
    def rec(t, Dt, cost, Ds):  # Dt = D_t known; choose D_{t-1}
        At = Z.A(inst, groups[t-1])
        if t == 1:
            X = At * Dt + 1
            if X % 3 == 0:
                c = cost + Z.s3(X)
                if c <= B:
                    res.append((tuple([-1] + Ds), c))
            return
        for Dp in range(1, At * Dt + 1):
            X = At * Dt - Dp
            if X % 3:
                continue
            c = cost + Z.s3(X)
            if c > B:
                continue
            rec(t-1, Dp, c, [Dp] + Ds)
    rec(p+1, U, 0, [U])
    return sorted(res)

bad = 0; tot = 0
for (n, q, lv) in [(1,(1,2),(1,3)), (1,(1,1),(2,5)), (1,(1,2,2),(1,2,5)), (1,(1,1,1),(1,3,7)), (2,(1,2),(2,5)), (1,(2,2),(1,4))]:
    inst = Z.make_instance(n, q, 0, levels=lv)
    for order in Z.all_orders(len(q)):
        B = Z.need(inst, order) + 2
        # skip if brute force too large
        groups = [list(b) for b in order[0]] + [list(order[1])]
        size = 1
        for g in groups: size *= Z.A(inst, g)
        if size * inst['U'] > 3*10**6:
            continue
        got = sorted((tuple(D), c) for X, D, c in Z.enum_chains(inst, order, B)[0])
        bf = brute(inst, order, B)
        tot += 1
        if got != bf:
            bad += 1
            print('MISMATCH', n, q, lv, Z.order_name(order), len(got), len(bf))
        else:
            print('ok', n, q, lv, Z.order_name(order), 'B=%d chains=%d' % (B, len(got)))
print('compared %d (instance,order) pairs, mismatches %d' % (tot, bad))

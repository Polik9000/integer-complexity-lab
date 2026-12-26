#!/usr/bin/env python3
"""Z-enum.py -- red-team (phase 1, blind) exhaustive enumeration of cheap relaxed chains.

Own code, independent of the author's scripts.

Setting (README T0049): seeds a_k = 3^l_k + c_k, c_1 = 2R(q_1;n), c_k = R(q_k; n Q_{k-1}).
An order = R_1..R_p (p>=1, nonempty, disjoint) + rest R_{p+1} (may be empty).
Relaxed chain: D_0=-1, D_1..D_p >= 1, D_{p+1}=U, X_t = A_{R_t} D_t - D_{t-1} >= 0, 3 | X_t.
Cost = sum_t s(X_t)  (t = 1..p+1).

Method.  Telescoping gives  sum_{t=1}^{p+1} A_{P_{t-1}} X_t = A_{[r]} U + 1 =: Omega, and conversely every
tuple (X_1..X_{p+1}) of nonnegative multiples of 3 satisfying the identity defines integers D_t top-down
(D_{t-1} = A_{R_t} D_t - X_t) with D_0 = -1; it is a chain iff D_1..D_p >= 1.
So X_1 = Omega - sum_{t>=2} A_{P_{t-1}} X_t is determined by X_2..X_{p+1}.  We run a DFS over trit positions
g = 0,1,2,...: at position g we choose the trits of X_2..X_{p+1}; the trit of X_1 at g is then final
(it equals trit g of (Omega - S) mod 3^{g+1}, S = partial sum), so the running cost
sum_{t>=2} s(X_t mod 3^{g+1}) + s(X_1 mod 3^{g+1}) is a valid lower bound and we prune when it exceeds B.
Also prune when S > Omega (S only grows).  This enumerates ALL chains with cost <= B (exhaustive).
Cross-checked against brute force over all D_1 (r=2) by --selftest.

Cleanness check of each D_t (1<=t<=p): allowed windows [l(K)-tol, l(K)+w) for K subset of S_t, K=empty: [0,w).
We report the "excursion" = max distance of a nonzero trit of D_t from the allowed windows (0 = clean),
whether some nonzero trit lies only near a window l(K) with K not subset of S_t ("node outside S_t"),
and the longest run of trit 2 in D_t.
"""
import sys, itertools, time, json
from math import prod

sys.setrecursionlimit(10000)


def s3(x):
    s = 0
    while x:
        x, d = divmod(x, 3)
        s += d
    return s


def trits(x):
    out = []
    while x:
        x, d = divmod(x, 3)
        out.append(d)
    return out


def R(q, L):
    return sum(3 ** (j * L) for j in range(q))


def make_instance(n, q, G, levels=None):
    r = len(q)
    Q = [1]
    for x in q:
        Q.append(Q[-1] * x)
    c = [2 * R(q[0], n)] + [R(q[k], n * Q[k]) for k in range(1, r)]
    h = n * Q[r]
    U = (3 ** n - 1) // 2
    assert U * prod(c) + 1 == 3 ** h
    if levels is None:
        l = []
        for k in range(r):
            l.append(2 * sum(l) + G)
    else:
        l = list(levels)
    a = [3 ** l[k] + c[k] for k in range(r)]
    sig = [s3(x) for x in c]
    return dict(n=n, q=tuple(q), r=r, c=c, h=h, U=U, l=l, a=a, sig=sig, G=G)


def A(inst, S):
    return prod(inst['a'][k] for k in S) if S else 1


def ordered_partitions(T):
    """All ordered set partitions of list T into nonempty blocks."""
    T = list(T)
    if not T:
        yield []
        return
    first, rest = T[0], T[1:]
    for part in ordered_partitions(rest):
        # insert first into an existing block or as a new block at any position
        for i in range(len(part)):
            yield part[:i] + [sorted([first] + part[i])] + part[i + 1:]
        for i in range(len(part) + 1):
            yield part[:i] + [[first]] + part[i:]


def all_orders(r):
    res = []
    for m in range(1, r + 1):
        for T in itertools.combinations(range(r), m):
            for part in ordered_partitions(T):
                rest = sorted(set(range(r)) - set(T))
                res.append((tuple(tuple(b) for b in part), tuple(rest)))
    return res


def order_name(order):
    blocks, rest = order
    s = '|'.join(''.join(str(k + 1) for k in b) for b in blocks)
    return s + '/' + ''.join(str(k + 1) for k in rest)


def enum_chains(inst, order, B, node_limit=50_000_000):
    """Return list of chains (tuple of X_1..X_{p+1}, list D_0..D_{p+1}, cost) with cost <= B."""
    blocks, rest = order
    groups = [list(b) for b in blocks] + [list(rest)]
    p = len(blocks)
    U = inst['U']
    allidx = list(range(inst['r']))
    Omega = A(inst, allidx) * U + 1
    P = [[]]
    for b in groups:
        P.append(sorted(P[-1] + b))
    # multipliers for X_2..X_{p+1}: M_t = A_{P_{t-1}}
    M = [A(inst, P[t - 1]) for t in range(2, p + 2)]
    maxX = [Omega // m for m in M]
    maxX[-1] = min(maxX[-1], A(inst, rest) * U - 1)  # D_p >= 1
    top = [len(trits(x)) - 1 if x > 0 else -1 for x in maxX]
    Gmax = max(top) if top else -1
    nv = len(M)
    pw = [3 ** g for g in range(Gmax + 3)]
    # precompute combos per position: (sumx, deltaS, digits)
    combos = []
    for g in range(Gmax + 1):
        lst = []
        ranges = [range(3) if (g >= 1 and g <= top[i]) else range(1) for i in range(nv)]
        for dg in itertools.product(*ranges):
            sx = sum(dg)
            if sx > B:
                continue
            delta = pw[g] * sum(d * m for d, m in zip(dg, M))
            lst.append((sx, delta, dg))
        lst.sort(key=lambda z: z[0])
        combos.append(lst)
    out = []
    nodes = [0]

    def dfs(g, S, cost, xs):
        nodes[0] += 1
        if nodes[0] > node_limit:
            raise RuntimeError('node limit')
        if g > Gmax:
            X1 = Omega - S
            if X1 < 0:
                return
            c = cost + s3(X1 // pw[g])
            if c > B:
                return
            out.append(((X1,) + tuple(xs), c))
            return
        pg = pw[g]
        for sx, delta, dg in combos[g]:
            if cost + sx > B:
                break
            S2 = S + delta
            if S2 > Omega:
                continue
            d1 = ((Omega - S2) // pg) % 3
            if g == 0 and d1:
                continue
            c2 = cost + sx + d1
            if c2 > B:
                continue
            if sx:
                xs2 = [x + d * pg for x, d in zip(xs, dg)]
            else:
                xs2 = xs
            dfs(g + 1, S2, c2, xs2)

    dfs(0, 0, 0, [0] * nv)
    chains = []
    for X, c in out:
        # D top-down
        D = [None] * (p + 2)
        D[p + 1] = U
        ok = True
        for t in range(p + 1, 0, -1):
            D[t - 1] = A(inst, groups[t - 1]) * D[t] - X[t - 1]
        if D[0] != -1:
            raise AssertionError('identity broken')
        for t in range(1, p + 1):
            if D[t] < 1:
                ok = False
        for t in range(p + 1):
            assert X[t] >= 0 and X[t] % 3 == 0
            assert A(inst, groups[t]) * D[t + 1] - D[t] == X[t]
        assert sum(s3(x) for x in X) == c
        if ok:
            chains.append((X, D, c))
    return chains, nodes[0]


def subsets(lst):
    for m in range(len(lst) + 1):
        for T in itertools.combinations(lst, m):
            yield T


def clean_profile(inst, D, St, w, tol):
    """excursion, outside-node flag, longest 2-run, list of offending trit positions."""
    l = inst['l']
    allowed = []
    for K in subsets(St):
        b = sum(l[k] for k in K)
        lo = 0 if not K else b - tol
        allowed.append((lo, b + w))
    other = []
    for K in subsets(list(range(inst['r']))):
        if set(K) <= set(St):
            continue
        b = sum(l[k] for k in K)
        other.append((b - tol, b + w, K))
    tr = trits(D)
    exc = 0
    outside = False
    offending = []
    for g, d in enumerate(tr):
        if d == 0:
            continue
        dist = min(0 if lo <= g < hi else (lo - g if g < lo else g - hi + 1) for lo, hi in allowed)
        if dist > 0:
            offending.append(g)
            if any(lo <= g < hi for lo, hi, K in other):
                outside = True
        exc = max(exc, dist)
    run = best = 0
    for d in tr:
        run = run + 1 if d == 2 else 0
        best = max(best, run)
    return exc, outside, best, offending


def need(inst, order):
    blocks, rest = order
    sig = inst['sig']
    tot = inst['n'] + 2
    for b in list(blocks) + [rest]:
        if b:
            tot += sum(sig[k] for k in b if k != min(b))
    return tot


def selftest():
    """Brute force over all D_1 for r=2 orders with p=1 (X_2 = A_rest U - D_1) and p=2 small levels."""
    import random
    bad = 0
    for (n, q, G) in [(1, (1, 2), 3), (1, (1, 1), 3), (2, (1, 2), 3), (1, (2, 2), 2)]:
        inst = make_instance(n, q, G)
        for order in all_orders(2):
            blocks, rest = order
            B = need(inst, order) + 3
            chains, _ = enum_chains(inst, order, B)
            got = sorted((tuple(D), c) for X, D, c in chains)
            # brute force
            groups = [list(b) for b in blocks] + [list(rest)]
            p = len(blocks)
            U = inst['U']
            bf = []
            if p == 1:
                Ar = A(inst, rest)
                for D1 in range(1, Ar * U + 1):
                    X2 = Ar * U - D1
                    X1 = A(inst, groups[0]) * D1 + 1
                    if X1 % 3 or X2 % 3:
                        continue
                    c = s3(X1) + s3(X2)
                    if c <= B:
                        bf.append(((-1, D1, U), c))
            else:
                for D2 in range(1, U + 1):
                    X3 = U - D2
                    if X3 % 3:
                        continue
                    A2 = A(inst, groups[1])
                    for D1 in range(1, A2 * D2 + 1):
                        X2 = A2 * D2 - D1
                        X1 = A(inst, groups[0]) * D1 + 1
                        if X1 % 3 or X2 % 3:
                            continue
                        c = s3(X1) + s3(X2) + s3(X3)
                        if c <= B:
                            bf.append(((-1, D1, D2, U), c))
            bf.sort()
            if bf != got:
                bad += 1
                print('SELFTEST MISMATCH', n, q, G, order_name(order), len(bf), len(got))
            else:
                print('selftest ok', n, q, G, order_name(order), 'B=%d' % B, 'chains=%d' % len(got))
    return bad


def run(cases, extraB, w_extra, tol, node_limit, show):
    summary = []
    for case in cases:
        n, q, G = case[:3]
        inst = make_instance(n, q, G, levels=case[3] if len(case) > 3 else None)
        r = inst['r']
        w = inst['h'] + inst['n'] + w_extra
        q2 = all(x >= 2 for x in q[1:])
        print('=== n=%d q=%s G=%d l=%s c=%s h=%d sigma=%s (Q2 %s) window w=%d tol=%d' % (
            n, q, G, inst['l'], inst['c'], inst['h'], inst['sig'], 'holds' if q2 else 'FAILS', w, tol))
        t0 = time.time()
        for order in all_orders(r):
            blocks, rest = order
            groups = [list(b) for b in blocks] + [list(rest)]
            p = len(blocks)
            nd = need(inst, order)
            B = nd + extraB
            try:
                chains, nodes = enum_chains(inst, order, B, node_limit)
            except RuntimeError:
                print('  %-8s need=%d B=%d  NODE LIMIT HIT' % (order_name(order), nd, B))
                summary.append(dict(n=n, q=q, G=G, order=order_name(order), need=nd, B=B, status='limit'))
                continue
            minc = min((c for _, _, c in chains), default=None)
            nunclean = 0
            worst = None
            for X, D, c in chains:
                P = []
                maxexc = 0
                anyout = False
                maxrun = 0
                info = []
                for t in range(1, p + 1):
                    P = P + groups[t - 1]
                    St = sorted(set(range(r)) - set(P))
                    exc, out, run2, off = clean_profile(inst, D[t], St, w, tol)
                    maxexc = max(maxexc, exc)
                    anyout |= out
                    maxrun = max(maxrun, run2)
                    info.append((t, exc, out, run2, off[:6]))
                if maxexc > 0:
                    nunclean += 1
                    key = (c, -maxexc)
                    if worst is None or key < worst[0]:
                        worst = (key, X, D, c, info, maxexc, anyout, maxrun)
            mincu = worst[3] if worst else None
            # excursion profile by cost: cost -> (number of chains, max excursion, any outside-S_t node)
            prof = {}
            for X, D, c in chains:
                P2 = []
                mx = 0
                ou = False
                for t in range(1, p + 1):
                    P2 = P2 + groups[t - 1]
                    St = sorted(set(range(r)) - set(P2))
                    exc, out, run2, off = clean_profile(inst, D[t], St, w, tol)
                    mx = max(mx, exc)
                    ou |= out
                n0, m0, o0 = prof.get(c, (0, 0, False))
                prof[c] = (n0 + 1, max(m0, mx), o0 or ou)
            profs = ' '.join('%d:%d/%d%s' % (c, prof[c][0], prof[c][1], '*' if prof[c][2] else '')
                             for c in sorted(prof))
            print('  %-8s need=%d B=%d nodes=%d chains=%d mincost=%s unclean=%d min-cost-unclean=%s' % (
                order_name(order), nd, B, nodes, len(chains), minc, nunclean, mincu))
            print('      profile cost:#chains/maxexc(*=trit near a window K not in S_t): ' + profs)
            if worst and show:
                _, X, D, c, info, maxexc, anyout, maxrun = worst
                print('      cheapest unclean: cost=%d exc=%d outsideS=%s max2run=%d' % (c, maxexc, anyout, maxrun))
                print('      X trits:', [sorted((g, d) for g, d in enumerate(trits(x)) if d) for x in X])
                for t, exc, out, run2, off in info:
                    Dt = D[t]
                    print('      D_%d: exc=%d outside=%s 2run=%d nz-trits=%s' % (
                        t, exc, out, run2, [(g, d) for g, d in enumerate(trits(Dt)) if d][:40]))
            summary.append(dict(n=n, q=q, G=G, order=order_name(order), need=nd, B=B, chains=len(chains),
                                mincost=minc, unclean=nunclean, min_cost_unclean=mincu, nodes=nodes))
        print('  time %.1fs' % (time.time() - t0))
        sys.stdout.flush()
    return summary


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--cases', default='[(1,(1,2),6)]')
    ap.add_argument('--extraB', type=int, default=3)
    ap.add_argument('--wextra', type=int, default=1)
    ap.add_argument('--tol', type=int, default=2)
    ap.add_argument('--nodelimit', type=int, default=30_000_000)
    ap.add_argument('--show', action='store_true')
    ap.add_argument('--json', default=None)
    a = ap.parse_args()
    if a.selftest:
        sys.exit(1 if selftest() else 0)
    import ast
    cases = ast.literal_eval(a.cases)
    summ = run(cases, a.extraB, a.wextra, a.tol, a.nodelimit, a.show)
    if a.json:
        with open(a.json, 'w') as f:
            json.dump(summ, f, indent=1, default=str)

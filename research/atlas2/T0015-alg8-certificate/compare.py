"""Structural comparison of two sets of low-defect pairs: q is covered by p if
q's polynomial is obtained from p's by leaf 3-substitutions (truncations,
TCS Prop 4.1) and by scaling vertex labels by 3 (x -> 3x), with cost
C_q >= C_p + 3*(sum of exponents used).  Then every N efficiently
3-represented by q is efficiently 3-represented by p (Prop 4.5)."""
import sys
import time

from ldp import fmt, nf_of_tree, t_eval1, t_leaf_paths, t_subst_leaf


def specialisations(t, C, maxF1, scale=True):
    """All (NF, cost) reachable from (t, C) by leaf 3-substitutions and by
    scaling vertex labels by powers of 3 (x -> 3^m x), with F1 <= maxF1."""
    out = {}
    stack = [(t, C)]
    seen = {(t, C)}
    while stack:
        u, D = stack.pop()
        nf = nf_of_tree(u)
        if out.get(nf, 10 ** 9) > D:
            out[nf] = D
        nxt = []
        for p in (t_leaf_paths(u) if u[1] else []):
            m = 0
            while True:
                v = t_subst_leaf(u, p, m)
                if t_eval1(v) > maxF1:
                    break
                nxt.append((v, D + 3 * m))
                m += 1
        if scale:
            for v in scaled_once(u):
                if t_eval1(v) <= maxF1:
                    nxt.append((v, D + 3))
        for q in nxt:
            if q not in seen:
                seen.add(q)
                stack.append(q)
    return out


def scaled_once(t, top=True):
    """Trees obtained by multiplying one non-root vertex label by 3."""
    K_, ch = t
    res = []
    if not top:
        res.append((3 * K_, ch))
    for i, (sub, c) in enumerate(ch):
        for s2 in scaled_once(sub, False):
            res.append((K_, tuple(sorted(ch[:i] + ch[i + 1:] + ((s2, c),)))))
    return res


def coverage_map(P, Q):
    """For each q in Q: list of p in P with q a specialisation of p at no
    smaller cost (so p covers everything q covers)."""
    maxF1 = max(t_eval1(q[0]) for q in Q)
    qn = {}
    for q in Q:
        qn.setdefault(q[2], []).append(q)
    res = {id(q): [] for q in Q}
    for p in P:
        for nf, D in specialisations(p[0], p[1], maxF1).items():
            for q in qn.get(nf, []):
                if q[1] >= D:
                    res[id(q)].append(p)
    return res




if __name__ == '__main__':
    from build import Builder
    from ldp import Table, parse_layers
    K = int(sys.argv[1])
    b = Builder(Table(), verbose=False)
    b.run(K)
    S = b.S[K]
    layers, other = parse_layers(open(sys.argv[2]).read())
    A = [(t, C, nf_of_tree(t)) for k in range(1, K + 1) for (t, C) in layers.get(k, [])]
    t0 = time.time()
    cm = coverage_map(S, A)
    unc = [q for q in A if not cm[id(q)]]
    print('K=%d: Altman pairs structurally covered by ours: %d/%d (%.0fs)'
          % (K, len(A) - len(unc), len(A), time.time() - t0), flush=True)
    for q in unc[:15]:
        print('   ', fmt(q[0]), ':', q[1])
    t0 = time.time()
    cm2 = coverage_map(A, S)
    unc2 = [q for q in S if not cm2[id(q)]]
    print('K=%d: our pairs structurally covered by Altman\'s: %d/%d (%.0fs)'
          % (K, len(S) - len(unc2), len(S), time.time() - t0))
    for q in unc2[:15]:
        print('   ', fmt(q[0]), ':', q[1])

"""Compare two coverings A (targets) and B (coverers):
for each pair (g,D) in A decide whether it is covered by some (f,C) in B 'as polynomials up to
renaming/substitution':  there are a set of fixed variables of f with values 3^k_i and an
injective map of the variables y_j of g to the remaining variables x_i with shifts 3^k_i
(x_i = 3^k_i * y_j) such that f o sigma = g identically and C + 3 sum k_i <= D.
Then every N efficiently 3-represented by (g,D) is efficiently 3-represented by (f,C).
Identity of multilinear polynomials is tested on the grid y in {1,3}^deg(g) (sufficient).
Candidates are found by solving f(3^k) = g(1,...,1) with C + 3 sum k <= D.
usage: compare.py A.(pkl:K|txt) B.(pkl:K|txt) out.jsonl [nproc]"""
import sys, json, math, pickle, itertools, time
from fractions import Fraction
from multiprocessing import Pool
import ldp, solver, altfmt
from ldp import deg, val1, lead

def load(spec):
    if spec.endswith('.txt'):
        return altfmt.load(spec)
    p, K = spec.rsplit(':', 1)
    return pickle.load(open(p, 'rb'))[int(K)]

def edge_layout(node, base=0):
    """returns list per child: (edge index, sub layout)"""
    out = []
    idx = base
    for c, s in node[1]:
        out.append((idx, edge_layout(s, idx + 1)))
        idx += 1 + deg(s)
    return out

def solve_all(node, lay, T, maxsum):
    """all exponent dicts {edge idx: e} with node(3^e) = T and sum <= maxsum"""
    a, ch = node
    if T % a or maxsum < 0:
        return []
    T //= a
    if not ch:
        return [{}] if T == 1 else []
    res = []
    if len(ch) == 1:
        (c, s), (idx, sl) = ch[0], lay[0]
        G = T - c
        if G <= 0:
            return []
        x = 0
        while x <= maxsum:
            for sol in solve_all(s, sl, G, maxsum - x):
                d = dict(sol); d[idx] = x; res.append(d)
            if G % 3:
                break
            G //= 3; x += 1
        return res
    (c, s), (idx, sl) = ch[0], lay[0]
    rest = (1, ch[1:]); rlay = lay[1:]
    for sv in solve_enum(s, sl, T - c, maxsum):
        val, sub = sv
        x = 0; p = val
        ssum = sum(sub.values())
        while p + c <= T and ssum + x <= maxsum:
            F = p + c
            if T % F == 0:
                for sol in solve_all(rest, rlay, T // F, maxsum - ssum - x):
                    d = dict(sol); d.update(sub); d[idx] = x; res.append(d)
            p *= 3; x += 1
    return res

def solve_enum(node, lay, bound, maxsum):
    """all (value, exps) with value <= bound and sum <= maxsum"""
    a, ch = node
    if a > bound or maxsum < 0:
        return []
    B = bound // a
    res = [(1, {})]
    for (c, s), (idx, sl) in zip(ch, lay):
        fac = []
        for sv, se in solve_enum(s, sl, B - c, maxsum):
            p, x = sv, 0
            ss = sum(se.values())
            while p + c <= B and ss + x <= maxsum:
                d = dict(se); d[idx] = x
                fac.append((p + c, d))
                p *= 3; x += 1
        new = []
        for v, e in res:
            es = sum(e.values())
            for F, fe in fac:
                if v * F <= B and es + sum(fe.values()) <= maxsum:
                    d = dict(e); d.update(fe); new.append((v * F, d))
        res = new
        if not res:
            return []
    return [(a * v, e) for v, e in res]

def eval_dict(node, lay, ex):
    a, ch = node
    v = a
    for (c, s), (idx, sl) in zip(ch, lay):
        v *= eval_dict(s, sl, ex) * 3 ** ex[idx] + c
    return v

B = None; BROWS = None
def init(spec):
    global B, BROWS
    B = load(spec)
    rows = []
    for f, C in B.items():
        rows.append((C - 3 * math.log(val1(f), 3), f, C, edge_layout(f), deg(f)))
    rows.sort(key=lambda r: r[0])
    BROWS = rows

def check(item):
    g, D = item
    dg = deg(g)
    glay = edge_layout(g)
    N0 = val1(g)
    thr = D - 3 * math.log(N0, 3)      # need delta_f(0) <= delta_g(0)
    grid = list(itertools.product((0, 1), repeat=dg))
    gvals = [eval_dict(g, glay, dict(enumerate(y))) for y in grid]
    found = []
    for d0, f, C, flay, df in BROWS:
        if d0 > thr + 1e-9:
            break
        if df < dg or C > D:
            continue
        for sol in solve_all(f, flay, N0, (D - C) // 3):
            cst = C + 3 * sum(sol.values())
            if cst > D:
                continue
            idxs = sorted(sol)
            for perm in itertools.permutations(idxs, dg):
                ok = True
                for y, gv in zip(grid, gvals):
                    ex = dict(sol)
                    for j, i in enumerate(perm):
                        ex[i] = sol[i] + y[j]
                    if eval_dict(f, flay, ex) != gv:
                        ok = False; break
                if ok:
                    kind = 'identical' if (f == g and cst == D) else ('same-poly' if df == dg and not any(sol.values()) else 'substitution')
                    found.append((kind, ldp.to_str(f), C, cst))
                    break
            if found and found[-1][0] == 'identical':
                break
        if found and found[-1][0] == 'identical':
            break
    if not found:
        return (ldp.to_str(g), D, None)
    found.sort(key=lambda t: ({'identical': 0, 'same-poly': 1, 'substitution': 2}[t[0]], t[3]))
    return (ldp.to_str(g), D, found[0], len(found))

if __name__ == '__main__':
    A = load(sys.argv[1]); spec = sys.argv[2]; out = sys.argv[3]
    nproc = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    t = time.time()
    items = sorted(A.items(), key=lambda t: (deg(t[0]), t[1], t[0]))
    from collections import Counter
    cnt = Counter()
    with Pool(nproc, initializer=init, initargs=(spec,)) as p, open(out, 'w') as fh:
        for r in p.imap(check, items, chunksize=20):
            fh.write(json.dumps(r) + '\n')
            cnt[r[2][0] if r[2] else 'NOT COVERED'] += 1
    print(dict(cnt), 'secs', round(time.time() - t, 1))

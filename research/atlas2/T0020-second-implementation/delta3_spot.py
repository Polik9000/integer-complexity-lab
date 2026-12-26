"""Spot-check of the least-Delta=3 summary (n < 166571): categories reconstructed as
 trivial:  v = C(n)-2 <= ceil(3 log3 n)  (Selfridge bound alone)
 derived:  3 | n (Delta(3m) <= Delta(m)), not trivial
 need:     otherwise; certificate C_*(n) >= C(n)-2 with K = kmin(n, v) <= 40
Sample 'need' (and some 'derived') items, run the checker with v = C(n)-2 (expect ACCEPT),
and a negative control v' = u + 1 with u = min_j C(3^j n) - 3j over the table (expect REJECT)."""
import sys, random, time, json, pickle
from multiprocessing import Pool
import ldp, solver
from ldp import cost, LIMIT
X = 166571
S = pickle.load(open('S_upto_40.pkl', 'rb'))
COV = {}
def cov(K):
    if K not in COV:
        COV[K] = solver.Covering(S[K], K)
    return COV[K]
def ustar(n):
    best = None; j = 0; m = n
    while m <= LIMIT:
        c = cost(m) - 3 * j
        best = c if best is None else min(best, c)
        m *= 3; j += 1
    return best
def cat(n):
    v = cost(n) - 2
    if 3 ** (v - 1) < n ** 3: return 'trivial'
    if n % 3 == 0: return 'derived'
    K = solver.kmin(n, v, 60)
    return 'need' if K <= 40 else 'infeasible'
def job(item):
    n, kind = item
    t = time.time()
    v = cost(n) - 2
    K = solver.kmin(n, v, 60)
    r = {'n': n, 'cat': kind, 'v': v, 'K': K}
    if K <= 40:
        verdict, info = cov(K).certify(n, v)
        r['verdict'] = verdict; r['info'] = info
    else:
        r['verdict'] = 'kmin>40'
    if kind == 'neg':
        u = ustar(n); v2 = u + 1; K2 = solver.kmin(n, v2, 60)
        r.update(u=u, v2=v2, K2=K2)
        if K2 <= 40:
            vd, info = cov(K2).certify(n, v2)
            r['neg_verdict'] = vd; r['neg_witness'] = info
        else:
            r['neg_verdict'] = 'kmin>40'
    r['secs'] = round(time.time() - t, 3)
    return r
if __name__ == '__main__':
    random.seed(int(sys.argv[2]))
    nneed, nder, nneg = map(int, sys.argv[3].split(','))
    cats = {}
    for n in range(1, X):
        cats.setdefault(cat(n), []).append(n)
    print({k: len(v) for k, v in cats.items()}, file=sys.stderr)
    items = [(n, 'need') for n in random.sample(cats['need'], nneed)]
    items += [(n, 'derived') for n in random.sample(cats['derived'], nder)]
    items += [(n, 'neg') for n in random.sample(cats['need'] + cats['derived'], nneg)]
    items += [(n, 'infeasible') for n in cats.get('infeasible', [])]
    for K in range(1, 41):
        cov(K)
    with Pool(4) as p, open(sys.argv[1], 'w') as fh:
        for r in p.imap_unordered(job, items, chunksize=8):
            fh.write(json.dumps(r) + '\n')

"""Run the certificate check on the 8 T0015 certificates and the 31 T0018 batch items."""
import pickle, sys, time, json, glob, os, math
from multiprocessing import Pool
import ldp, solver
from ldp import cost, LIMIT

CERTS = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'T0015-alg8-certificate/certs/*.json')
T2 = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'T0018-certified-minima/logs/t2_fixed.log')

S = pickle.load(open("S_upto_40.pkl", "rb")) if __name__ == "__main__" else None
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

def job(item):
    src, n, v, K = item
    t = time.time()
    km = solver.kmin(n, v, 60)
    res = {'src': src, 'n': n, 'v': v, 'K_given': K, 'kmin': km, 'C(n)': cost(n) if n <= LIMIT else None,
           'u_table': ustar(n)}
    out = []
    for KK in sorted(set(k for k in (K, km) if k is not None and k <= 40)):
        st = {}
        verdict, info = cov(KK).certify(n, v, st)
        out.append({'K': KK, 'verdict': verdict, 'info': info, 'solved_pairs': st.get('solved'),
                    'pairs': len(S[KK])})
    if km is None or km > 40:
        out.append({'K': km, 'verdict': 'NOT-RUN (kmin > 40)'})
    res['runs'] = out
    res['secs'] = round(time.time() - t, 1)
    return res

if __name__ == '__main__':
    items = []
    for fn in sorted(glob.glob(CERTS)):
        d = json.load(open(fn))
        items.append(('T0015:' + os.path.basename(fn), d['n'], d['v'], d['K_covering']))
    import re
    for line in open(T2):
        m = re.match(r'^n=(\d+) v=(\d+) .* K=(\d+) -> (\S+)', line)
        if m:
            items.append(('T0018:t2(%s)' % m.group(4), int(m.group(1)), int(m.group(2)), int(m.group(3))))
    for K in (34, 40):
        cov(K)
    with Pool(4) as p:
        for r in p.imap(job, items):
            print(json.dumps(r), flush=True)

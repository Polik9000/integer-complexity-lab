"""Negative controls for the 39 items: v' = u+1 with u = min_j C(3^j n)-3j (table);
the checker must REJECT (witness value <= u) whenever kmin(n, v') <= Kavail."""
import json, sys, pickle
import solver, ldp
from run_items import ustar
S = pickle.load(open(sys.argv[1], 'rb')); KA = max(S)
cov = {}
for l in open('items.jsonl'):
    r = json.loads(l)
    n = r['n']; u = ustar(n); v2 = u + 1
    K = solver.kmin(n, v2, 80)
    if K <= KA:
        if K not in cov: cov[K] = solver.Covering(S[K], K)
        vd, info = cov[K].certify(n, v2)
    else:
        vd, info = 'kmin>%d' % KA, None
    print(r['src'][:26], n, 'u=%d v\'=%d K=%d' % (u, v2, K), vd, info if info else '')

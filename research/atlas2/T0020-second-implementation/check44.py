"""T0023 item 4: second implementation on its own S_44: certify C_*(n) >= C(n) - 3 for 590399 (level 44) and 907199 (43),
plus negative controls (false claims) at levels 43-44 where feasible."""
import pickle, json, time
import solver, ldp
from run_items import ustar
S = pickle.load(open('S_upto_44.pkl', 'rb'))
COV = {}
def cov(K):
    if K not in COV: COV[K] = solver.Covering(S[K], K)
    return COV[K]
items = [(590399, ldp.cost(590399) - 3), (907199, ldp.cost(907199) - 3)]
for n, v in list(items):
    items.append((n, ustar(n) + 1))           # false claim: C_* <= u (table) < u + 1
for n, v in items:
    K = solver.kmin(n, v, 80); t = time.time()
    if K <= 44: vd, info = cov(K).certify(n, v, {})
    else: vd, info = 'kmin>44', None
    print(json.dumps(dict(n=n, v=v, C=ldp.cost(n), u_table=ustar(n), K=K, verdict=vd, info=info, secs=round(time.time() - t, 1))), flush=True)

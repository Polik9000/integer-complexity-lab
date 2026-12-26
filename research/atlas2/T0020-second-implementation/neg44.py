import pickle, json, time
import solver, ldp
from run_items import ustar
found = []
for n in range(90000, 400000):
    if n % 3 == 0: continue
    u = ustar(n)
    if solver.kmin(n, u + 1, 80) == 44: found.append(n)
    if len(found) == 3: break
S = pickle.load(open('S_upto_44.pkl', 'rb')); cov = solver.Covering(S[44], 44)
for n in found:
    u = ustar(n); t = time.time(); vd, info = cov.certify(n, u + 1, {})
    print(json.dumps(dict(n=n, claim=u + 1, u_table=u, K=44, verdict=vd, info=info, secs=round(time.time() - t, 1))), flush=True)

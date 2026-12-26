"""Items needing K in 41..43 (infeasible for K<=40), the stronger claim C_*(217697) >= 39,
and negative controls with kmin <= 43."""
import pickle, json, sys, time
from multiprocessing import Pool
import solver, ldp
from run_items import ustar
S = pickle.load(open('S_upto_43.pkl', 'rb'))
COV = {}
def cov(K):
    if K not in COV:
        COV[K] = solver.Covering(S[K], K)
    return COV[K]
items = [('t2', 54208439, 54), ('t2', 36727331, 53), ('t2', 2671367, 46), ('t2', 1902899, 45),
         ('delta3', 98999, None), ('delta3', 103319, None), ('T0015 stronger', 217697, 39),
         ('neg', 670739, 'u+1'), ('neg', 11553779, 'u+1'), ('neg', 229553, 'u+1'), ('neg', 153071, 'u+1'),
         ('neg', 1377359, 'u+1'), ('neg', 54208439, 'u+1'), ('neg', 98999, 'u+1'), ('neg', 103319, 'u+1')]
def job(it):
    src, n, v = it
    u = ustar(n)
    if v is None: v = ldp.cost(n) - 2
    if v == 'u+1': v = u + 1
    K = solver.kmin(n, v, 80)
    t = time.time()
    if K <= 43:
        st = {}
        vd, info = cov(K).certify(n, v, st)
    else:
        vd, info, st = 'kmin>43', None, {}
    return dict(src=src, n=n, v=v, u_table=u, K=K, verdict=vd, info=info, solved=st.get('solved'), secs=round(time.time()-t, 1))
if __name__ == '__main__':
    for K in (41, 42, 43): cov(K)
    with Pool(4) as p:
        for r in p.imap(job, items):
            print(json.dumps(r), flush=True)

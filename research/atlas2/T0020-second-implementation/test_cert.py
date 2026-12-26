"""End-to-end test of the certificate rule against the exact table.
For random n, u = min_j C(3^j n) - 3j over 3^j n <= 4e9 (an upper bound on C_*(n)).
certify(n, u+1) must REJECT (soundness); certify(n, u) should ACCEPT unless n
stabilizes beyond the table (then the witness must have value < u)."""
import pickle, random, sys, time, math
import ldp, solver
from ldp import cost, LIMIT
S = pickle.load(open(sys.argv[1], 'rb'))
KMAX = max(S)
cov = {}
def getcov(K):
    if K not in cov:
        cov[K] = solver.Covering(S[K], K)
    return cov[K]
def ustar(n):
    best = None; j = 0; m = n
    while m <= LIMIT:
        c = cost(m) - 3 * j
        best = c if best is None else min(best, c)
        m *= 3; j += 1
    return best
random.seed(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
N = int(sys.argv[2])
cnt = {'acc_u': 0, 'rej_u': 0, 'cond_u': 0, 'rej_u1': 0, 'acc_u1_BAD': 0, 'cond_u1': 0}
t = time.time()
for it in range(N):
    n = random.choice([random.randint(1, 10**4), random.randint(1, 10**6), random.randint(1, 10**8)])
    u = ustar(n)
    for v, tag in ((u, 'u'), (u + 1, 'u1')):
        K = solver.kmin(n, v, KMAX)
        if K is None:
            cnt['cond_' + tag] += 1; continue
        verdict, info = getcov(K).certify(n, v)
        if tag == 'u':
            if verdict == 'ACCEPT': cnt['acc_u'] += 1
            else:
                cnt['rej_u'] += 1; print('n=%d u=%d REJECT at v=u: %s' % (n, u, info))
        else:
            if verdict == 'ACCEPT':
                cnt['acc_u1_BAD'] += 1; print('UNSOUND? n=%d v=%d' % (n, v))
            else:
                cnt['rej_u1'] += 1
                if info[0] != u and info[0] < u:
                    print('n=%d witness %d < table u=%d' % (n, info[0], u))
print(cnt, 'secs', round(time.time() - t, 1))

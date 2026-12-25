# Second pass: fixed threshold tau = A - margin (no running update). Every box with float bound > tau is split
# until it is a point or its bound is <= tau. Collect all points with value > tau and re-evaluate them in
# 60-digit Decimal arithmetic. Leaves pruned with float bound <= tau have true bound <= tau + 1e-13 < A.
import math, pickle, sys, time
from decimal import Decimal, getcontext
getcontext().prec = 60
from bnb import s3, evalf, delta_at, sigma_box, L2, L3

D3 = Decimal(3).ln(); D2 = Decimal(2).ln()
def hp_value(r, c, C, e):
    N = evalf(r, c, e)
    S = sum(e)
    d = Decimal(C) + 3 * Decimal(S) - 3 * Decimal(N).ln() / D3
    return Decimal(s3(N)).ln() / D2 - d, d, N

def verify(pairs, K, tau, maxpops=10**6):
    pts = []
    leaves_max = -1e9
    nb = 0
    for (r, c), C in pairs.items():
        stack = [(tuple([0] * r), tuple([None] * r))]
        pops = 0
        while stack:
            lo, hi = stack.pop(); pops += 1
            if pops > maxpops:
                raise RuntimeError('cap hit')
            dlo = delta_at(r, c, C, lo)
            if dlo >= K + 1e-9:
                continue
            N = evalf(r, c, lo)
            v = math.log(s3(N)) / L2 - dlo
            if v > tau:
                pts.append((r, c, C, lo))
            fixed = [hi[i] is not None and hi[i] == lo[i] for i in range(r)]
            if all(fixed):
                continue
            ub = math.log(sigma_box(r, c, lo, fixed)) / L2 - dlo
            if ub <= tau:
                leaves_max = max(leaves_max, ub)
                continue
            free = [i for i in range(r) if not fixed[i]]
            i = min(free, key=lambda j: (lo[j], j))
            lo2 = list(lo); lo2[i] += 1
            stack.append((tuple(lo2), hi))
            hi1 = list(hi); hi1[i] = lo[i]
            stack.append((lo, tuple(hi1)))
        nb += pops
    return pts, leaves_max, nb

if __name__ == '__main__':
    k = int(sys.argv[1]); mode = sys.argv[2]; margin = float(sys.argv[3])
    K = k * 0.99
    pairs = pickle.load(open('S%d_%s.pkl' % (k, mode), 'rb'))
    A = pickle.load(open('res%d_%s.pkl' % (k, mode), 'rb'))['best'][0][0]
    tau = A - margin
    t = time.time()
    pts, lm, nb = verify(pairs, K, tau)
    print('k=%d tau=A-%.0e: boxes=%d, time %.1fs, max pruned-leaf float bound %.15f, points above tau: %d' % (k, margin, nb, time.time() - t, lm, len(pts)))
    seen = {}
    for (r, c, C, e) in pts:
        val, d, N = hp_value(r, c, C, e)
        if d >= Decimal(K):
            continue
        key = N
        if key not in seen or seen[key][0] < val:
            seen[key] = (val, d, C + 3 * sum(e), (r, c, C, e))
    for N, (val, d, cc, src) in sorted(seen.items(), key=lambda t: -t[1][0])[:10]:
        print('  value %s  delta_fC %s  N=%d  C+3|e|=%d s=%d  from %s' % (str(val)[:25], str(d)[:20], N, cc, s3(N), src))

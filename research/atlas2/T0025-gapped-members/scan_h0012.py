"""H-0012 test T1: search for C(a3^k+b) <= 3k + C(a) + 2 (violation of the one-point margin) with k >= l + 6."""
import sys, json, time, itertools, random, multiprocessing as mp
import ubsearch as u
C = u.C; NT = u.NT
def member(args):
    R, l, low = args
    c = 11 + sum(3**e for e in low); a = 3**l + c; b = (a + 1) // 3
    viol = {}; t0 = time.time()
    for k in range(l + 6, 41):
        N = a * 3**k + b; B = 3 * k + C[a] + 2
        if N <= NT:
            if C[N] <= B: viol[k] = 'table %d' % C[N]
            continue
        u.fail.clear()
        r = u.search(N, B)
        if r: viol[k] = r
    return dict(R=R, l=l, low=list(low), a=a, Ca=C[a], viol=viol, secs=round(time.time() - t0, 1))
def members(rmax, lmax, per_r, seed):
    rng = random.Random(seed); out = []
    for R in range(1, rmax + 1):
        allm = [(R, l, low) for l in range(R + 2, lmax + 1) for low in itertools.combinations(range(3, l), R - 1)]
        out += allm if len(allm) <= per_r else rng.sample(allm, per_r)
    return out
if __name__ == '__main__':
    rmax, lmax, per_r, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    jobs = members(rmax, lmax, per_r, 12)
    print('members', len(jobs), flush=True)
    with open(out, 'w') as fh, mp.Pool(4) as P:
        for res in P.imap_unordered(member, jobs, chunksize=2):
            fh.write(json.dumps(res) + '\n'); fh.flush()

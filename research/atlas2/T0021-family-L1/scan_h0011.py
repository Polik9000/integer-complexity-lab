"""H-0011 test T1: dips of N_k = a3^k + b in the T0007 family, k <= 40, exact table or ubsearch upper bounds."""
import sys, json, time, itertools, multiprocessing as mp
import ubsearch as u
C = u.C; NT = u.NT
def cs(x):
    b, p, j = 10**9, 1, 0
    while x * p <= NT: b = min(b, C[x * p] - 3 * j); p *= 3; j += 1
    return b
def member(args):
    R, l, low = args
    c = 11 + sum(3**e for e in low); a = 3**l + c; b = (a + 1) // 3; t = cs(a) + 2 + R
    dips = []; t0 = time.time(); exprs = {}
    for k in range(1, 41):
        N = a * 3**k + b
        if N <= NT:
            if C[N] - 3 * k < t: dips.append(k)
            continue
        u.fail.clear()
        r = u.search(N, 3 * k + t - 1)
        if r: dips.append(k); exprs[k] = r
    thr = 2 * l + 2 * R + 2
    persistent = all(k in dips for k in range(thr, 41))
    late = [k for k in dips if k >= thr]
    return dict(R=R, l=l, low=list(low), a=a, Ca=C[a], Cs=cs(a), target=t, dips=dips, thr=thr,
                persistent=persistent, late=late, exprs={k: exprs[k] for k in late[:3]}, secs=round(time.time() - t0, 1))
if __name__ == '__main__':
    jobs = []
    for R, lmax in ((1, 18), (2, 14), (3, 14), (4, 14)):
        for l in range(R + 2, lmax + 1):
            for low in itertools.combinations(range(3, l), R - 1):
                jobs.append((R, l, low))
    print('members', len(jobs), flush=True)
    out = open(sys.argv[1], 'w')
    with mp.Pool(4) as P:
        for res in P.imap_unordered(member, jobs, chunksize=2):
            out.write(json.dumps(res) + '\n'); out.flush()

"""H-0013 test T2: members with l in {17,18,19}; search for C(a3^k+b) <= 3k + C(a) + 2 with l + l_(r-1) <= k <= l + l_(r-1) + 8 (<= 45)."""
import sys, json, time, itertools, random, multiprocessing as mp
import ubsearch as u
C = u.C; NT = u.NT
def member(args):
    R, l, low = args
    c = 11 + sum(3**e for e in low); a = 3**l + c; b = (a + 1) // 3
    g = low[-1] if low else 2
    viol = {}; t0 = time.time(); ks = list(range(l + g, min(l + g + 8, 45) + 1))
    for k in ks:
        N = a * 3**k + b; B = 3 * k + C[a] + 2
        if N <= NT:
            if C[N] <= B: viol[k] = 'table %d' % C[N]
            continue
        u.fail.clear()
        r = u.search(N, B)
        if r: viol[k] = r
    return dict(R=R, l=l, low=list(low), a=a, Ca=C[a], ks=[ks[0], ks[-1]] if ks else [], viol=viol, secs=round(time.time() - t0, 1))
def members(per_r, seed):
    rng = random.Random(seed); out = []
    for R in range(1, 7):
        allm = [(R, l, low) for l in (17, 18, 19) for low in itertools.combinations(range(3, l), R - 1)]
        out += allm if len(allm) <= per_r else rng.sample(allm, per_r)
    return out
if __name__ == '__main__':
    per_r, out = int(sys.argv[1]), sys.argv[2]
    jobs = members(per_r, 34)
    print('members', len(jobs), flush=True)
    with open(out, 'w') as fh, mp.Pool(4) as P:
        for res in P.imap_unordered(member, jobs, chunksize=1):
            fh.write(json.dumps(res) + '\n'); fh.flush()

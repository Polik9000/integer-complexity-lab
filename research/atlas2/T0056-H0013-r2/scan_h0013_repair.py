"""Pre-registered test T1 of the repaired H-0013 (H-0013 restricted to l >= 7; see hypotheses/, registered before the run).

Regions (all members of the stated shape, no sampling):
  R1  l in [7, 16], members with l_(r-1) <= 5 (r = 1 uses l_0 = 2), k in [l + l_(r-1), l + 5]:
      never scanned before (EXP-0017 started at k = l + 6, EXP-0018 had l in {17, 18, 19});
  R2  l in {20, 21}, all members with r <= 2, k in [l + l_(r-1), l + l_(r-1) + 4] (k <= 45): new sizes.
Power check P (same sizes as R2, below the threshold, where violations are expected from the crossing mechanism of
EXP-0017/EXP-0018): r = 2, l in {20, 21}, l_1 in {l - 3, l - 2}, k in [l + l_1 - 4, l + l_1 - 1].
For each (member, k): exact table if N <= 4e8, else ubsearch.py (T0021) with budget 3k + C(a) + 2.
A found violation is rigorous (expression, converted by ub2expr.py and checked by the strict parser); absence is not.

Usage:  ICL_COST_BIN=/path/cost.bin python3 scan_h0013_repair.py OUT.jsonl
"""
import itertools, json, os, sys, time, multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'T0025-gapped-members'))
import ubsearch as u  # noqa: E402
C = u.C; NT = u.NT


def jobs():
    out = []
    for l in range(7, 17):
        for r in range(1, 5):
            for low in itertools.combinations(range(3, 6), r - 1):
                if low and low[-1] >= l:
                    continue
                top = low[-1] if low else 2
                ks = list(range(l + top, l + 6))
                if ks:
                    out.append(('R1', l, low, ks))
    for l in (20, 21):
        out.append(('R2', l, (), list(range(l + 2, l + 7))))
        for l1 in range(3, l):
            out.append(('R2', l, (l1,), [k for k in range(l + l1, l + l1 + 5) if k <= 45]))
        for l1 in (l - 3, l - 2):
            out.append(('P', l, (l1,), [k for k in range(l + l1 - 4, l + l1) if k <= 45]))
    return [j for j in out if j[3]]


def run(job):
    reg, l, low, ks = job
    a = 3**l + sum(3**e for e in low) + 11; b = (a + 1) // 3
    t0 = time.time(); viol = {}
    for k in ks:
        N = a * 3**k + b; B = 3 * k + C[a] + 2
        if N <= NT:
            if C[N] <= B:
                viol[k] = 'table %d' % C[N]
            continue
        u.fail.clear()
        s = u.search(N, B)
        if s:
            viol[k] = s
    return dict(region=reg, l=l, low=list(low), a=a, Ca=C[a], ks=ks, viol=viol, secs=round(time.time() - t0, 2))


if __name__ == '__main__':
    J = jobs()
    print('jobs', len(J), 'pairs', sum(len(j[3]) for j in J), flush=True)
    with open(sys.argv[1], 'w') as fh, mp.Pool(4) as P:
        for res in P.imap_unordered(run, J, chunksize=1):
            fh.write(json.dumps(res) + '\n'); fh.flush()

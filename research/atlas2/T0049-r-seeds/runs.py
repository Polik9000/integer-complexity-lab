"""T0049: which peel orders are covered by the proven lemmas (Věta T, Věta P), for heads made of r seeds.

A chain is an ordered partition (R_1, ..., R_p; rest) of the seeds {1..r} (rest may be empty).  Its runs are the maximal
segments between cuts after t where P_t = R_1 ∪ ... ∪ R_t is a top segment {r-|P_t|+1, ..., r}; the rest closes the last run.
- Věta T: every run consisting of one group satisfies the run lemma (RL), for all q_k >= 1.  A chain whose runs are all single
  groups ("top-down") therefore satisfies the digit condition (*).
- Věta P (merge): a multi-group run that is the LAST run (its output multiplier is U, or D_p < U in the unit case, hence short)
  satisfies (RL) if the merged inequality holds for every short d; checked here exactly for d = 1..U (only s(d), s(2d) matter).
- Not covered: a multi-group run followed by lower seeds (its output multiplier is long).
Usage: python3 runs.py
"""
import itertools
from math import prod, ceil

def s(x):
    t = 0
    while x:
        x, d = divmod(x, 3); t += d
    return t

def chains(r):
    out = []
    def rec(rem, acc):
        out.append((tuple(acc), tuple(sorted(rem))))
        for m in range(1, len(rem) + 1):
            for G in itertools.combinations(sorted(rem), m):
                rec([x for x in rem if x not in G], acc + [G])
    rec(list(range(1, r + 1)), [])
    return out

def runs_of(chain, r):
    groups, rest = chain
    allg = list(groups) + ([rest] if rest else [])
    runs, cur, P = [], [], set()
    for idx, G in enumerate(allg):
        cur.append(G)
        P |= set(G)
        top = set(range(r - len(P) + 1, r + 1))
        if P == top or idx == len(allg) - 1:
            runs.append(cur); cur = []
    return runs, allg

def label(chain):
    g, rest = chain
    return '|'.join(''.join(map(str, G)) for G in g) + ('/' + ''.join(map(str, rest)) if rest else '')

def sig(k, qs):
    return 2 * qs[0] if k == 1 else qs[k - 1]

def defi(G, qs):
    return sum(sig(k, qs) for k in G if k != min(G))

def w(I, d, qs):
    N = prod(qs[k - 1] for k in I) if I else 1
    return N * (s(2 * d) if 1 in I else s(d))

def merge_ok(run, qs, n, first, stopcase):
    """merged inequality for a last multi-group run; returns (ok, worst margin)"""
    rho = sorted(set().union(*map(set, run)))
    Gm = run[-1]
    Pi = prod(1 + sig(k, qs) for k in rho if k not in Gm)
    D = sum(defi(G, qs) for G in run)
    U = (3 ** n - 1) // 2
    ds = [U] if stopcase else range(1, U)
    worst = None
    for d in ds:
        subsets = [I for m in range(len(rho) + 1) for I in itertools.combinations(rho, m)]
        if first:
            tot = sum(w(I, d, qs) for I in subsets if len(I) < len(rho)) + 1
            lhs = ceil(tot / Pi)
            need = s(d) + 2 + D if not stopcase else n + 2 + D
        else:
            tot = sum(w(I, d, qs) for I in subsets)
            lhs = tot / Pi
            need = s(d) + 1 + D
        mg = lhs - need
        worst = mg if worst is None else min(worst, mg)
    return worst >= 0, worst

def classify(r, qs, n):
    res = {}
    for ch in chains(r):
        if not ch[0] and not ch[1]:
            continue
        runs, allg = runs_of(ch, r)
        stop = bool(ch[1])
        kinds = []
        status = 'T'
        for j, run in enumerate(runs):
            if len(run) == 1:
                continue
            last = (j == len(runs) - 1)
            if not last:
                status = 'OPEN-inner'
                break
            ok, mg = merge_ok(run, qs, n, first=(j == 0), stopcase=stop)
            status = 'P' if ok else f'OPEN-merge({mg:.2f})'
        res[label(ch)] = status
    return res

if __name__ == '__main__':
    for r, qs, n in [(2, (1, 5), 2), (2, (1, 3), 2), (3, (1, 5, 5), 3), (3, (1, 5, 25), 3), (3, (3, 3, 3), 3),
                     (4, (1, 5, 5, 5), 3), (4, (1, 5, 25, 125), 3)]:
        res = classify(r, qs, n)
        cnt = {}
        for k, v in res.items():
            key = v.split('(')[0]
            cnt[key] = cnt.get(key, 0) + 1
        print(f"r={r} qs={qs} n={n}: {len(res)} chains; " + ', '.join(f"{k}: {v}" for k, v in sorted(cnt.items())))
        bad = [k for k, v in res.items() if v != 'T' and v != 'P']
        print("   not covered:", ' '.join(sorted(bad, key=len)[:40]) + (' ...' if len(bad) > 40 else ''))

"""Least n with Delta(n) := C(n) - C_*(n) = d, by certificates.

    python3 least_delta.py d [--x X] [--kmax 40] [--kper 31] [--workers 4] [--out PREFIX]

X defaults to the least n whose table levels give Delta_obs(n) >= d.  Then:
  * for every n < X: certify  C_*(n) >= C(n) - (d - 1)  (i.e. Delta(n) <= d - 1):
      - trivial   if 3^(C(n)-d) < n^3  (||m|| >= 3 log3 m gives C_*(n) >= ceil(3 log3 n));
      - derived   if 3 | n and n/3 is resolved: Delta(3m) <= Delta(m), because
                  C_*(3m) = 3 + min_{i>=1} L_i(m) >= 3 + C_*(m) and C(3m) <= C(m) + 3;
      - otherwise covering level K = least k with (v-1) - 3log3 n < k delta(2) (exact test):
          K <= kper: batch_cert.check_item (alg7.solve and alg7.solve_brute per pair, per n);
          K >  kper: shared_brute.brute_many (solve_brute's enumeration shared by all n of
                     the level) + alg7.solve per n and per pair, solution sets compared;
      - infeasible if K > kmax: reported, not resolved.
  * for X itself: certify C_*(X) >= v_obs(X) (exact value, Delta(X) = C(X) - v_obs(X)).
Any REJECT (Algorithm-7 value below v, a disagreement, or a table inconsistency) is
reported; an Algorithm-7 value w < v would itself prove C_*(n) <= w (the pair's
expression evaluated at 3^e has cost C + 3 sum e).
"""
import argparse
import collections
import json
import multiprocessing as mp
import os
import random
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T0015-alg8-certificate'))  # T0015 modules
import batch_cert as bc
from alg7 import Solver, divisors_from, factorize, solve, solve_brute, split3
from certlib import sha256_file, HERE
from ldp import Table, defect_lt_kalpha, t_degree, t_eval
from shared_brute import brute_many, brute_many_parallel

RES = {}      # shared-brute results, set before forking per-n structural workers
LEVEL = {}


def kmin(n, v):
    return next(k for k in range(2, 10 ** 4) if defect_lt_kalpha(v - 1, n, k))


def classify(d, X, kmax, tab):
    st = {}
    for n in range(1, X):
        v = tab(n) - (d - 1)
        if 3 ** (v - 1) < n ** 3:
            st[n] = ('trivial', 0)
        elif n % 3 == 0 and st[n // 3][0] in ('trivial', 'derived', 'need'):
            st[n] = ('derived', 0)
        else:
            k = kmin(n, v)
            st[n] = ('need', k) if k <= kmax else ('infeasible', k)
    return st


def first_candidate(d, tab, X=10 ** 7):
    D = np.load(os.path.join(HERE, 'delta_obs_10000000.npy'))
    w = np.nonzero(D[:X] >= d)[0]
    return int(w[0])


def _per_n(args):
    n, v, K = args
    r = bc.check_item((n, v), K=K)
    return {'n': n, 'v': v, 'K': r['K'], 'verdict': r['verdict'], 'min': r.get('alg7_min'),
            'hits': r.get('hits'), 'dis': r.get('disagree'), 'mode': 'per-n', 't': r['time'],
            'note': r.get('note')}


def _structural(n):
    """alg7.solve per pair of LEVEL['pairs'] vs the shared brute force sets."""
    t0 = time.time()
    pairs, k, v = LEVEL['pairs'], LEVEL['k'], LEVEL['v'][n]
    a, nf = split3(n)
    divs = divisors_from(factorize(nf))
    br = RES.get(n, {})
    best, hits, dis = None, 0, 0
    for i, (t, C) in enumerate(pairs):
        s = {(x['e'], x['j']) for x in solve(t, C, n, Solver(), divs)}
        b = br.get(i, set())
        if s != b:
            dis += 1
        u = s | b
        if u:
            hits += 1
            m = min(C + 3 * sum(e) - 3 * j for e, j in u)
            best = m if best is None else min(best, m)
    L = bc.table_levels(n, bc.TAB)
    ok = dis == 0 and (best is None or best >= v) and min(L) >= v
    return {'n': n, 'v': v, 'K': k, 'verdict': 'ACCEPT' if ok else 'REJECT', 'min': best,
            'hits': hits, 'dis': dis, 'mode': 'shared-brute', 't': round(time.time() - t0, 3)}


def validate_shared(cov, groups, levels, sample, log):
    """Compare brute_many against per-n alg7.solve_brute, pair by pair."""
    rng = random.Random(2026)
    for k in levels:
        tg = [n for n in groups.get(k, []) if n % 3]
        if not tg:
            continue
        tg = rng.sample(tg, min(sample, len(tg)))
        # plus targets that certainly have solutions: 3-free parts of f(3^e)
        gen = set()
        for t, C in rng.sample(cov[k], min(400, len(cov[k]))):
            e = [rng.randint(0, 3) for _ in range(t_degree(t))]
            m = split3(t_eval(t, iter([3 ** x for x in e])))[1]
            if m <= 10 ** 6:
                gen.add(m)
        tg = sorted(set(tg) | set(list(gen)[:sample]))
        t0 = time.time()
        res, cnt = brute_many(cov[k], tg)
        t1 = time.time()
        bad = nsol = 0
        for n in tg:
            for i, (t, C) in enumerate(cov[k]):
                s = {(x['e'], x['j']) for x in solve_brute(t, C, n)}
                nsol += len(s)
                if s != res.get(n, {}).get(i, set()):
                    bad += 1
        print('  validate shared brute at level %d: %d targets x %d pairs, %d solutions, '
              '%d mismatches with per-n solve_brute (shared %.1fs, per-n %.1fs)'
              % (k, len(tg), len(cov[k]), nsol, bad, t1 - t0, time.time() - t1), file=log, flush=True)
        if bad:
            raise SystemExit('shared brute force disagrees with solve_brute')


def main():
    global RES, LEVEL
    ap = argparse.ArgumentParser()
    ap.add_argument('d', type=int)
    ap.add_argument('--x', type=int)
    ap.add_argument('--kmax', type=int, default=40)
    ap.add_argument('--kper', type=int, default=31)
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--out', default=None)
    ap.add_argument('--spot3', type=int, default=500, help='multiples of 3 also checked directly')
    ap.add_argument('--validate', default='20,24,28', help='levels for shared-brute validation')
    args = ap.parse_args()
    d = args.d
    out = args.out or os.path.join(HERE, 'logs', 'delta%d' % d)
    log = sys.stdout
    T0 = time.time()
    bc.TAB = tab = Table()
    X = args.x or first_candidate(d, tab)
    LX = bc.table_levels(X, tab)
    print('d = %d; first table candidate X = %d: C(X) = %d, v_obs = %d, Delta_obs = %d, L = %s'
          % (d, X, LX[0], min(LX), LX[0] - min(LX), LX))
    print(bc.ASSUMPTIONS.format(bsha=sha256_file(os.path.join(HERE, 'build.py'))[:16],
                                lsha=sha256_file(os.path.join(HERE, 'ldp.py'))[:16]))
    print('Per-n statement: for n: C_*(n) >= C(n) - %d, i.e. Delta(n) <= %d' % (d - 1, d - 1))
    st = classify(d, X, args.kmax, tab)
    cnt = collections.Counter(s[0] for s in st.values())
    groups = collections.defaultdict(list)
    for n, (kind, k) in st.items():
        if kind == 'need':
            groups[k].append(n)
    infeas = sorted((n, k) for n, (kind, k) in st.items() if kind == 'infeasible')
    print('classification of n < %d: %s' % (X, dict(cnt)))
    print('need by level: %s' % sorted((k, len(v)) for k, v in groups.items()))
    print('infeasible (K > %d): %s' % (args.kmax, infeas))
    kx = kmin(X, min(LX))
    ktop = max([k for k in groups] + ([kx] if kx <= args.kmax else []))
    t0 = time.time()
    bc.COV, sha = bc.build_coverings(ktop, log=log)
    tbuild = time.time() - t0
    for k in sorted(groups):
        print('  level %d: %d pairs, canonical sha256 %s' % (k, len(bc.COV[k]), sha[k]))
    validate_shared(bc.COV, groups, [int(x) for x in args.validate.split(',') if x], 60, log)

    recs = {}
    fh = open(out + '.jsonl', 'w')

    def emit(r):
        recs[r['n']] = r
        fh.write(json.dumps(r) + '\n')

    # ---- per-n batch mode (both implementations per n)
    t0 = time.time()
    jobs = [(n, tab(n) - (d - 1), k) for k in sorted(groups) if k <= args.kper for n in groups[k]]
    jobs.sort(key=lambda j: -j[2])          # expensive first for load balance
    with mp.get_context('fork').Pool(args.workers) as pool:
        for r in pool.imap_unordered(_per_n, jobs, chunksize=64):
            emit(r)
    tper = time.time() - t0
    print('per-n batch mode: %d items in %.1fs wall' % (len(jobs), tper), flush=True)
    cpu_per = sum(recs[j[0]]['t'] for j in jobs)

    # ---- shared brute force + per-n structural for high levels
    t0 = time.time()
    cpu_sh = 0.0
    for k in sorted(groups):
        if k <= args.kper:
            continue
        tg = groups[k]
        direct = [n for n in tg if n % 3 == 0]
        tg3 = [n for n in tg if n % 3]
        t1 = time.time()
        RES, nenum = brute_many_parallel(bc.COV[k], tg3, args.workers)
        tb = time.time() - t1
        LEVEL = {'pairs': bc.COV[k], 'k': k, 'v': {n: tab(n) - (d - 1) for n in tg3}}
        t2 = time.time()
        with mp.get_context('fork').Pool(args.workers) as pool:
            rs = pool.map(_structural, tg3, chunksize=1)
        for r in rs:
            emit(r)
        for n in direct:
            emit(_per_n((n, tab(n) - (d - 1), k)))
        cpu_sh += tb * args.workers + sum(r['t'] for r in rs)
        print('  level %d: %d n (shared brute %d tuples, %.1fs; structural %.1fs wall), %d direct'
              % (k, len(tg3), nenum, tb, time.time() - t2, len(direct)), flush=True)
    tsh = time.time() - t0

    # ---- spot check: multiples of 3 directly
    rng = random.Random(3)
    der = [n for n, s in st.items() if s[0] == 'derived']
    spot = []
    for n in rng.sample(der, min(args.spot3 * 4, len(der))):
        k = kmin(n, tab(n) - (d - 1))
        if k <= 25:
            spot.append((n, tab(n) - (d - 1), k))
        if len(spot) >= args.spot3:
            break
    with mp.get_context('fork').Pool(args.workers) as pool:
        sp = pool.map(_per_n, spot, chunksize=16)
    spot_bad = [r for r in sp if not r['verdict'].startswith('ACCEPT')]
    print('spot check of %d derived multiples of 3 (direct certificates): %d not ACCEPT'
          % (len(sp), len(spot_bad)))

    # ---- the candidate X: exact certificate
    rX = bc.check_item((X, None), policy='min', kmax=ktop)
    print(bc.fmt_result(rX))
    rT = bc.check_item((X, min(LX) + 1), policy='min', kmax=ktop)
    print('  negative control: claim C_*(X) >= v_obs + 1 = %d -> %s (alg7 min %s; %s)'
          % (min(LX) + 1, rT['verdict'], rT.get('alg7_min'), rT.get('note')))
    rX2 = None
    if kx <= 34 and ktop >= 34:
        rX2 = bc.check_item((X, None), K=34)
        print('  same at K = 34: %s (alg7 min %s)' % (rX2['verdict'], rX2.get('alg7_min')))

    # ---- post checks
    acc = {n for n, r in recs.items() if r['verdict'] == 'ACCEPT'}
    rej = sorted(n for n, r in recs.items() if r['verdict'] != 'ACCEPT')
    resolved = set()
    unres_der = []
    for n in range(1, X):
        kind = st[n][0]
        if kind == 'trivial' or (kind == 'need' and n in acc):
            resolved.add(n)
        elif kind == 'derived':
            if n // 3 in resolved:
                resolved.add(n)
            else:
                unres_der.append(n)
    unresolved = sorted(set(range(1, X)) - resolved)
    nd = sum(1 for r in recs.values() if r['dis'])
    print('=' * 78)
    print('SUMMARY d=%d X=%d: n<X: %d trivial, %d derived, %d certified ACCEPT (per-n %d, shared %d), '
          '%d REJECT %s, %d infeasible %s, %d derived-unresolved; disagreements %d'
          % (d, X, cnt['trivial'], cnt['derived'], len(acc),
             sum(1 for n in acc if recs[n]['mode'] == 'per-n'),
             sum(1 for n in acc if recs[n]['mode'] == 'shared-brute'),
             len(rej), rej[:20], len(infeas), [n for n, _ in infeas][:20], len(unres_der), nd))
    print('unresolved n < X: %d, least: %s' % (len(unresolved), unresolved[:10]))
    print('X = %d: %s, Delta(X) = %s' % (X, rX['verdict'],
                                         (rX['C'] - rX['v']) if rX.get('exact') else '?'))
    print('times: build %.1fs; per-n %.1fs wall (%.0f CPU-s); shared %.1fs wall (~%.0f CPU-s); '
          'total %.1fs wall' % (tbuild, tper, cpu_per, tsh, cpu_sh, time.time() - T0))
    fh.close()
    with open(out + '.summary.json', 'w') as f:
        json.dump({'d': d, 'X': X, 'counts': dict(cnt), 'accept': len(acc), 'reject': rej,
                   'infeasible': infeas, 'unresolved': unresolved, 'X_result': rX,
                   'X_result_K34': rX2, 'X_negative_control': rT, 'spot3': [len(sp), len(spot_bad)],
                   'times': {'build': tbuild, 'per_n_wall': tper, 'per_n_cpu': cpu_per,
                             'shared_wall': tsh, 'total_wall': time.time() - T0}}, f, indent=1)


if __name__ == '__main__':
    main()

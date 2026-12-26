"""Batch checker for lower bounds  C_*(n) >= v  (C_*(n) = min_j ||3^j n|| - 3j).

    python3 batch_cert.py [--kmax 40] [--policy fixed|min] [--workers 4]
                          [--jsonl OUT] ITEM [ITEM ...]          ITEM = n  or  n:v
    python3 batch_cert.py ... --file ITEMS.txt                     (one ITEM per line)

Same argument as check_cert.py (see its docstring), but the coverings are
built ONCE, in-process, with build.Builder (the code `python3 build.py K`
runs), and every level S_2..S_kmax of that single run is kept: build.py K
prints exactly Builder.run(K).S[K], and level k of the run does not depend on
kmax, so S_k here is byte-for-byte the output of `build.py k` (checked by the
canonical SHA-256 against T0015's values for k = 34, 40, and via a
parse round trip of the canonical text).

For each item (n, v), v defaulting to v_obs = min_j L_j(n) from the table:
  (b) choose the covering level K:
        policy fixed: K = 34 if (v-1) - 3log3 n < 34 delta(2), else 40, else INFEASIBLE;
        policy min:   K = least k in [2, kmax] with (v-1) - 3log3 n < k delta(2);
      the test is exact: 3^(v-1) 2^(3K) < n^3 3^(2K)  (ldp.defect_lt_kalpha).
      If already 3^(v-1) < n^3, the claim follows from ||m|| >= 3 log3 m
      (Selfridge) for every m = 3^j n, and the item is reported
      ACCEPT(trivial) without Algorithm 7.
  (c) Algorithm 7 over every pair of S_K, both alg7.solve (structural) and
      alg7.solve_brute (literal Lemma-6.1 enumeration); the solution sets
      must be identical for every pair; minimum value >= v.
  table consistency: min_j L_j(n) >= v, else REJECT (the claim would be false).
Verdict ACCEPT iff (b), (c) and consistency hold.  If v = v_obs the output
also gives C_*(n) = v, K(n) and the full drop string d_1..d_K(n).

Coverings are built before the worker pool is forked, so workers share them.
"""
import argparse
import contextlib
import json
import multiprocessing as mp
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T0015-alg8-certificate'))  # T0015 modules
from alg7 import Solver, divisors_from, factorize, solve, solve_brute, split3
from build import Builder
from certlib import canonical_text, covering_sha256, parse_pairs, sha256_file, table_levels, HERE
from ldp import Table, defect_lt_kalpha, fmt

STATEMENT = ('For n = {n}: C_*(n) := min_{{j >= 0}} (||3^j n|| - 3j) >= {v}, where ||m|| is '
             'the integer complexity of m (OEIS A005245).')
ASSUMPTIONS = (
    'Relies on: (A1) level k of build.Builder (build.py sha256 {bsha}, ldp.py sha256 {lsha}) is a '
    'covering of B_{{k delta(2)}} (Altman arXiv:1310.2894 Thm 4.10 + pruning rules of build.py; '
    'validated on the table below 4e9, not formally proven); (A2) the exact table cost.bin; '
    '(A3) Lemma 6.1 of arXiv:1606.03635, re-proved in alg7.py; trivial items use only '
    '||m|| >= 3 log3 m.')
KNOWN_SHA = {34: 'ea030a66cdfc1b921d1a39f57849178d6f15dd7605198b95a93449bfda8ed2cd',
             40: 'bc26e1f5839d07ad695e1738604a4ce9b94aa3eeba99b71b78b81e5e7db12e16'}

COV = {}        # k -> list of (tree, C); filled before forking
TAB = None


# ---------------------------------------------------------------- coverings
def build_coverings(kmax, log=sys.stderr, roundtrip_levels=()):
    """One Builder run to kmax; returns {k: pairs} for k = 2..kmax and
    {k: canonical sha256}."""
    t0 = time.time()
    b = Builder(Table())
    with contextlib.redirect_stdout(log):
        b.run(kmax)
    cov = {k: [(t, C) for t, C, _ in b.S[k]] for k in range(2, kmax + 1)}
    sha = {k: covering_sha256(p) for k, p in cov.items()}
    print('built S_2..S_%d in one Builder run: %.1fs; |S_%d| = %d'
          % (kmax, time.time() - t0, kmax, len(cov[kmax])), file=log, flush=True)
    for k, h in KNOWN_SHA.items():
        if k in sha:
            st = 'matches T0015' if sha[k] == h else 'MISMATCH with T0015 %s' % h
            print('  canonical sha256(S_%d) = %s  %s' % (k, sha[k], st), file=log, flush=True)
            if sha[k] != h:
                raise SystemExit('covering mismatch at level %d' % k)
    for k in roundtrip_levels:
        if k in cov:
            back = parse_pairs(canonical_text(cov[k]), allow_progress=False)
            assert sorted(back) == sorted(cov[k]), k
            print('  S_%d: canonical text parses back to the same %d pairs' % (k, len(back)),
                  file=log, flush=True)
    return cov, sha


def choose_level(n, v, policy, kmax):
    """Return ('trivial', 0) | ('ok', K) | ('infeasible', k_needed)."""
    if 3 ** (v - 1) < n ** 3:
        return 'trivial', 0
    if policy == 'fixed':
        ks = [k for k in (34, 40) if k <= kmax]
    else:
        ks = range(2, kmax + 1)
    for k in ks:
        if defect_lt_kalpha(v - 1, n, k):
            return 'ok', k
    need = next(k for k in range(2, 10 ** 4) if defect_lt_kalpha(v - 1, n, k))
    return 'infeasible', need


# ---------------------------------------------------------------- Algorithm 7
def alg7_all(pairs, n):
    """Both implementations over all pairs.  Returns (min value or None,
    minimisers [(expr, C, e, j, value)], #pairs with solutions,
    #disagreements, #solutions)."""
    a, nf = split3(n)
    divs = divisors_from(factorize(nf))
    best, arg, hits, disagree, nsol = None, [], 0, 0, 0
    for t, C in pairs:
        s = solve(t, C, n, Solver(), divs)
        b = solve_brute(t, C, n)
        if s != b:
            disagree += 1
            s = s + [x for x in b if x not in s]
            s.sort(key=lambda x: x['value'])
        if not s:
            continue
        hits += 1
        nsol += len(s)
        m = s[0]['value']
        if best is None or m < best:
            best, arg = m, []
        if m == best:
            arg.extend((fmt(t), C, x['e'], x['j'], x['value']) for x in s if x['value'] == m)
    return best, arg, hits, disagree, nsol


def check_item(item, policy='fixed', kmax=40, K=None):
    """item = (n, v or None).  Returns a result dict."""
    n, v = item
    t0 = time.time()
    L = table_levels(n, TAB)
    vobs = min(L)
    if v is None:
        v = vobs
    r = {'n': n, 'v': v, 'C': L[0], 'v_obs': vobs, 'L': L,
         'statement': STATEMENT.format(n=n, v=v)}
    if K is None:
        kind, k = choose_level(n, v, policy, kmax)
    else:
        kind, k = ('trivial', 0) if 3 ** (v - 1) < n ** 3 else \
                  (('ok', K) if defect_lt_kalpha(v - 1, n, K) else ('infeasible', K))
    r['K'] = k
    consistent = vobs >= v
    if kind == 'infeasible':
        r['verdict'] = 'INFEASIBLE'
        r['note'] = 'needs K >= %d' % k if K is None else 'not feasible at K = %d' % K
    elif kind == 'trivial':
        r['verdict'] = 'ACCEPT(trivial)' if consistent else 'REJECT'
        r['note'] = '3^(v-1) < n^3: C_*(n) >= ceil(3 log3 n) >= v'
    else:
        best, arg, hits, dis, nsol = alg7_all(COV[k], n)
        r.update({'alg7_min': best, 'hits': hits, 'pairs': len(COV[k]), 'disagree': dis,
                  'solutions': nsol, 'minimisers': [list(x) for x in arg[:4]]})
        ok = dis == 0 and (best is None or best >= v) and consistent
        r['verdict'] = 'ACCEPT' if ok else 'REJECT'
    if not consistent:
        r['note'] = '; '.join(x for x in (r.get('note'), 'INCONSISTENT: table gives C_*(n) <= %d < v' % vobs) if x)
    if r['verdict'].startswith('ACCEPT') and vobs == v:
        Kn = L.index(v)
        r['exact'] = True
        r['K_n'] = Kn
        r['drops'] = ''.join(str(L[j - 1] - L[j]) for j in range(1, Kn + 1))
    r['time'] = round(time.time() - t0, 3)
    return r


def _work(args):
    return check_item(*args)


def fmt_result(r):
    s = ['STATEMENT: ' + r['statement']]
    line = 'n=%d v=%d C(n)=%d v_obs=%d K=%s -> %s' % (r['n'], r['v'], r['C'], r['v_obs'], r['K'],
                                                    r['verdict'])
    if 'alg7_min' in r:
        line += ' [alg7 min %s over %d pairs, %d with solutions, %d disagreements, %.1fs]' % (
            r['alg7_min'] if r['alg7_min'] is not None else '+inf', r['pairs'], r['hits'],
            r['disagree'], r['time'])
    if r.get('note'):
        line += ' (' + r['note'] + ')'
    s.append(line)
    for m in r.get('minimisers', [])[:2]:
        s.append('    attained by %s : %d at e=%s, j=%d, value %d' % tuple(m))
    if r.get('exact'):
        s.append('RESULT: C_*(%d) = %d; K(n) = %d; drops d_1..d_K = %s; L = %s'
                 % (r['n'], r['v'], r['K_n'], r['drops'] or '-', r['L']))
    return '\n'.join(s)


def run_batch(items, policy='fixed', kmax=40, workers=1, out=None, Ks=None, log=sys.stdout):
    """items: list of (n, v|None); Ks: optional list of forced levels.
    COV and TAB must be set.  Yields results in input order."""
    args = [(it, policy, kmax, (Ks[i] if Ks else None)) for i, it in enumerate(items)]
    if workers > 1:
        ctx = mp.get_context('fork')
        with ctx.Pool(workers) as pool:
            for r in pool.imap(_work, args, chunksize=1):
                yield r
    else:
        for a in args:
            yield _work(a)


def parse_item(s):
    n, _, v = s.strip().partition(':')
    return int(n), (int(v) if v else None)


def main(argv=None):
    global COV, TAB
    ap = argparse.ArgumentParser()
    ap.add_argument('items', nargs='*')
    ap.add_argument('--file')
    ap.add_argument('--kmax', type=int, default=None)
    ap.add_argument('--policy', choices=['fixed', 'min'], default='fixed')
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--jsonl')
    args = ap.parse_args(argv)
    items = [parse_item(s) for s in args.items]
    if args.file:
        with open(args.file) as fh:
            items += [parse_item(l) for l in fh if l.strip() and not l.startswith('#')]
    TAB = Table()
    # levels needed
    need = set()
    pre = []
    for n, v in items:
        vv = v if v is not None else min(table_levels(n, TAB))
        kind, k = choose_level(n, vv, args.policy, args.kmax or 40)
        pre.append((kind, k))
        if kind == 'ok':
            need.add(k)
    kmax = args.kmax or (max(need) if need else 2)
    print(ASSUMPTIONS.format(bsha=sha256_file(os.path.join(HERE, 'build.py'))[:16],
                             lsha=sha256_file(os.path.join(HERE, 'ldp.py'))[:16]))
    print('items: %d; levels used: %s; policy %s; kmax %d' % (len(items), sorted(need), args.policy,
                                                             kmax), flush=True)
    t0 = time.time()
    if need:
        COV, sha = build_coverings(kmax, log=sys.stdout, roundtrip_levels=sorted(need))
        for k in sorted(need):
            print('  level %d: %d pairs, canonical sha256 %s' % (k, len(COV[k]), sha[k]))
    tb = time.time() - t0
    out = open(args.jsonl, 'w') if args.jsonl else None
    nacc = nrej = ninf = 0
    t1 = time.time()
    for r in run_batch(items, args.policy, kmax, args.workers):
        print('=' * 78)
        print(fmt_result(r), flush=True)
        if out:
            out.write(json.dumps(r) + '\n')
            out.flush()
        if r['verdict'].startswith('ACCEPT'):
            nacc += 1
        elif r['verdict'] == 'INFEASIBLE':
            ninf += 1
        else:
            nrej += 1
    print('=' * 78)
    print('SUMMARY: %d ACCEPT, %d REJECT, %d INFEASIBLE; build %.1fs, checks %.1fs wall (%d workers)'
          % (nacc, nrej, ninf, tb, time.time() - t1, args.workers))
    return 0 if nrej == 0 else 1


if __name__ == '__main__':
    sys.exit(main())

"""Checker for stable-complexity lower-bound certificates.

    python3 check_cert.py CERT.json [CERT2.json ...] [--covering FILE]

Certificate (JSON, exactly these keys):
    {"n": n, "v": v, "K_covering": K, "covering_sha256": h, "claim": "C_*(n) >= v"}

Pinned statement:  C_*(n) := min_{j>=0} (||3^j n|| - 3j)  >=  v.

Argument (contrapositive of the covering property).  Let S = S_K be a
covering of B_{K delta(2)} (every leader m with ||m|| - 3 log3 m < K delta(2)
is efficiently 3-represented by some (f, C) in S: m = f(3^e), ||m|| =
C + 3 sum e).  Suppose C_*(n) <= v - 1, and let J = K(n), so
||3^J n|| - 3J = C_*(n).  Then delta(3^J n) = C_*(n) - 3 log3 n <=
(v-1) - 3 log3 n < K delta(2)  (check b).  Write 3^J n = 3^i m with m a
leader and ||3^J n|| = ||m|| + 3i (take i maximal with this property).
delta(m) = delta(3^J n), so m = f(3^e) with ||m|| = C + 3 sum e for some
(f, C) in S, i.e. 3^J n = 3^i f(3^e) and C + 3 sum e + 3i - 3J = C_*(n)
<= v - 1.  Check (c) shows that EVERY solution of 3^k n = 3^i f(3^e) for
every pair has C + 3 sum e + 3i - 3k >= v: contradiction.

Checks:
 (0) strict certificate syntax, claim text pinned;
 (a) S_K is rebuilt with `python3 build.py K`; the SHA-256 of its canonical
     sorted pair list must equal covering_sha256; with --covering FILE the
     file's pairs must equal the rebuilt pairs exactly;
 (b) (v-1) - 3 log3 n < K delta(2), exactly: 3^(v-1) 2^(3K) < n^3 3^(2K);
 (c) Algorithm 7 (alg7.solve, structural) for every pair of the REBUILT
     S_K: minimum value >= v; the literal Lemma-6.1 brute force
     (alg7.solve_brute) must return identical solution sets for every pair.
Then (not part of the claim) the exact table gives the upper bound
C_*(n) <= min_j L_j(n), L_j = ||3^j n|| - 3j; if it equals v the result is
C_*(n) = v, K(n) = first j with L_j = v, and the drop pattern.  A table
value below v contradicts the claim and forces REJECT (consistency check).
"""
import argparse
import sys
import time

from alg7 import Solver, divisors_from, factorize, solve, solve_brute, split3
from certlib import (CLAIM_TEXT, covering_sha256, drop_pattern, load_cert, parse_pairs,
                     rebuild, sha256_file, table_levels, HERE)
from ldp import ALPHA, Table, defect_lt_kalpha, fmt
import os

STATEMENT = ('For n = {n}: C_*(n) := min_{{j >= 0}} (||3^j n|| - 3j) >= {v}, where ||m|| is '
             'the integer complexity of m (OEIS A005245).')
ASSUMPTIONS = (
    'Relies on: (A1) the output of build.py for K = {K} (build.py sha256 {bsha}, ldp.py sha256 '
    '{lsha}) is a covering of B_{{K delta(2)}} -- construction of Altman arXiv:1310.2894 '
    'Thm 4.10 with the pruning rules documented in build.py; validated against the exact table '
    'below 4e9, not formally proven; (A2) the exact table cost.bin used by build.py for labels; '
    '(A3) Lemma 6.1 of arXiv:1606.03635 (bound on v3), re-proved in alg7.py.')


def run_alg7(pairs, n):
    """Structural + brute Algorithm 7 over all pairs.  Returns
    (min value or None, minimisers, #pairs with solutions, #disagreements)."""
    a, nf = split3(n)
    divs = divisors_from(factorize(nf))
    best, arg, hits, disagree = None, [], 0, 0
    for t, C in pairs:
        s = solve(t, C, n, Solver(), divs)
        b = solve_brute(t, C, n)
        if s != b:
            disagree += 1
            print('    DISAGREEMENT structural vs brute for %s : %d' % (fmt(t), C))
            s = s + [x for x in b if x not in s]
            s.sort(key=lambda x: x['value'])
        if not s:
            continue
        hits += 1
        m = s[0]['value']
        if best is None or m < best:
            best, arg = m, []
        if m == best:
            arg.extend((t, C, x) for x in s if x['value'] == m)
    return best, arg, hits, disagree


def check(cert_path, coverings, cov_file_pairs, tab):
    print('=' * 78)
    print('certificate %s' % cert_path)
    ok = True
    try:
        c = load_cert(cert_path)
    except Exception as e:                      # noqa: BLE001
        print('  (0) FAIL: %s' % e)
        print('VERDICT: REJECT')
        return False
    n, v, K = c['n'], c['v'], c['K_covering']
    print('  STATEMENT: ' + STATEMENT.format(n=n, v=v))
    print('  claim field: %r (pinned %r) -- ok' % (c['claim'], CLAIM_TEXT))
    print('  ' + ASSUMPTIONS.format(K=K, bsha=sha256_file(os.path.join(HERE, 'build.py'))[:16],
                                    lsha=sha256_file(os.path.join(HERE, 'ldp.py'))[:16]))
    # (a)
    if K not in coverings:
        coverings[K] = rebuild(K)
    pairs = coverings[K]
    h = covering_sha256(pairs)
    if h == c['covering_sha256']:
        print('  (a) ok: sha256(rebuilt S_%d) = %s matches certificate' % (K, h))
    else:
        ok = False
        print('  (a) FAIL: sha256(rebuilt S_%d) = %s != certificate %s' % (K, h, c['covering_sha256']))
    if cov_file_pairs is not None:
        fs, rs = set(cov_file_pairs), set(pairs)
        if fs == rs and len(cov_file_pairs) == len(fs):
            print('  (a) ok: --covering file equals the rebuilt S_%d (%d pairs)' % (K, len(rs)))
        else:
            ok = False
            print('  (a) FAIL: --covering file differs from rebuilt S_%d: %d pairs only in file, '
                  '%d only in rebuild, %d duplicates; file sha256 %s'
                  % (K, len(fs - rs), len(rs - fs), len(cov_file_pairs) - len(fs),
                     covering_sha256(cov_file_pairs)))
            for t, C in sorted(fs - rs)[:3]:
                print('        only in file:    %s : %d' % (fmt(t), C))
            for t, C in sorted(rs - fs)[:3]:
                print('        only in rebuild: %s : %d' % (fmt(t), C))
    # (b)
    if defect_lt_kalpha(v - 1, n, K):
        print('  (b) ok: 3^(v-1) 2^(3K) < n^3 3^(2K), i.e. (v-1) - 3log3(n) < %d delta(2)' % K)
    else:
        ok = False
        print('  (b) FAIL: (v-1) - 3log3(n) >= %d delta(2)' % K)
    # (c)
    t0 = time.time()
    best, arg, hits, disagree = run_alg7(pairs, n)
    dt = time.time() - t0
    if disagree:
        ok = False
        print('  (c) FAIL: structural and brute-force Algorithm 7 disagree on %d pairs' % disagree)
    if best is None or best >= v:
        print('  (c) ok: min over all pairs/solutions of C + 3 sum(e) + 3i - 3k = %s >= %d '
              '(%d of %d pairs have solutions; both implementations agree; %.1fs)'
              % (best if best is not None else '+inf (no solutions)', v, hits, len(pairs), dt))
    else:
        ok = False
        print('  (c) FAIL: minimum value %d < v = %d (%.1fs)' % (best, v, dt))
    for t, C, x in arg[:6]:
        j = x['j']
        k, i = (j, 0) if j >= 0 else (0, -j)
        print('        attained by %s : %d at e = %s with 3^%d n = 3^%d f(3^e), value %d'
              % (fmt(t), C, x['e'], k, i, x['value']))
    # table upper bound
    L = table_levels(n, tab)
    m = min(L)
    print('  table: L_j(n) = ||3^j n|| - 3j for j = 0..%d: %s' % (len(L) - 1, L))
    if m < v:
        ok = False
        print('  INCONSISTENT: table gives C_*(n) <= %d < v -- claim false, checker or covering broken' % m)
    verdict = 'ACCEPT' if ok else 'REJECT'
    print('VERDICT: %s  [%s]' % (verdict, STATEMENT.format(n=n, v=v)))
    if ok:
        if m == v:
            Kn = L.index(v)
            print('RESULT: C_*(%d) = %d (lower bound certified, upper bound from table at j = %d); '
                  'K(%d) = %d; ||n|| = %d; drop pattern %s'
                  % (n, v, Kn, n, Kn, L[0], drop_pattern(L[:Kn + 1])))
        else:
            print('RESULT: C_*(%d) >= %d certified; table only gives C_*(n) <= %d (equality not '
                  'established)' % (n, v, m))
    return ok


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('certs', nargs='+')
    ap.add_argument('--covering', help='covering file to verify against the rebuilt S_K')
    args = ap.parse_args(argv)
    tab = Table()
    cov_pairs = None
    if args.covering:
        with open(args.covering) as fh:
            cov_pairs = parse_pairs(fh.read())
        print('--covering %s: %d pairs, canonical sha256 %s'
              % (args.covering, len(cov_pairs), covering_sha256(cov_pairs)))
    coverings = {}
    results = [check(p, coverings, cov_pairs, tab) for p in args.certs]
    print('=' * 78)
    print('SUMMARY: %d ACCEPT, %d REJECT' % (sum(results), len(results) - sum(results)))
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())

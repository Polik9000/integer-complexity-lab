"""T0056 red team, finding F1: H-0013 fails at its own threshold.

H-0013 (hypotheses/H-0013-family-margin-gap.md): for a = 3^l + sum_{i<r} 3^{l_i} + 11 with 3 <= l_1 < ... < l_{r-1} < l
(l_0 := 2 when r = 1) and b = (a+1)/3:  C(a 3^k + b) >= 3k + C(a) + 3 for every k >= l + l_{r-1}.

This script
  1. scans every member with r <= 7 (and l >= 3 when r = 1) and every k >= 0 with N = a 3^k + b inside the exact table
     (cost.bin, n <= 4e8, EXP-0011) and lists all (member, k) with C(N) <= 3k + C(a) + 2, marking those with
     k >= l + l_{r-1}.  Members with r >= 8 have l >= 10 and threshold >= l + 9, so their N at the threshold exceeds 4e8;
     the totals and the histogram below threshold - 13 therefore cover r <= 7 only;
  2. re-derives C(a) for each violating member at/above the threshold with a separate plain DP over [1, max a] (= [1, 767])
     (independent of the table);
  3. for each violation at or above the threshold writes an upper-bound certificate (expression built from the table,
     checked with the strict parser algorithms/expression.py) to certificates/atlas2/ATLAS2-T0056-H0013-*.json.

Usage:  ICL_COST_BIN=/path/cost.bin python3 h0013_refute.py [--write-certs]
"""
import itertools, json, mmap, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from algorithms.expression import evaluate  # noqa: E402

_f = open(os.environ['ICL_COST_BIN'], 'rb')
T = mmap.mmap(_f.fileno(), 0, access=mmap.ACCESS_READ)
NT = len(T) - 1


def plain_dp(m):
    """C(1..m) by the textbook recurrence (sums and products), no table."""
    c = [0, 1] + [0] * (m - 1)
    for n in range(2, m + 1):
        best = min(c[x] + c[n - x] for x in range(1, n // 2 + 1))
        d = 2
        while d * d <= n:
            if n % d == 0:
                best = min(best, c[d] + c[n // d])
            d += 1
        c[n] = best
    return c


def expr(n, memo):
    """An expression for n with exactly T[n] ones, from table-optimal splits (no eval anywhere)."""
    if n in memo:
        return memo[n]
    if n == 1:
        return '1'
    cn = T[n]
    for x in range(1, min(n // 2, 60) + 1):
        if T[x] + T[n - x] == cn:
            s = '(%s)+(%s)' % (expr(x, memo), expr(n - x, memo)); memo[n] = s; return s
    d = 2
    while d * d <= n:
        if n % d == 0 and T[d] + T[n // d] == cn:
            s = '(%s)*(%s)' % (expr(d, memo), expr(n // d, memo)); memo[n] = s; return s
        d += 1
    for x in range(61, n // 2 + 1):
        if T[x] + T[n - x] == cn:
            s = '(%s)+(%s)' % (expr(x, memo), expr(n - x, memo)); memo[n] = s; return s
    raise RuntimeError('no optimal split for %d' % n)


def main():
    write = '--write-certs' in sys.argv
    sys.setrecursionlimit(20000)
    rows = []
    for r in range(1, 8):
        for l in range(3, 20):
            for low in itertools.combinations(range(3, l), r - 1):
                a = 3**l + sum(3**e for e in low) + 11
                if a > NT:
                    continue
                b = (a + 1) // 3
                thr = l + (low[-1] if low else 2)
                k = 0
                while a * 3**k + b <= NT:
                    N = a * 3**k + b
                    if T[N] <= 3 * k + T[a] + 2:
                        rows.append(dict(r=r, l=l, low=list(low), a=a, Ca=T[a], k=k, thr=thr, N=N, CN=T[N]))
                    k += 1
    above = [x for x in rows if x['k'] >= x['thr']]
    print('members/k scanned: all r <= 7, N <= %d; violations C(N) <= 3k+C(a)+2: %d, of which at k >= threshold: %d'
          % (NT, len(rows), len(above)))
    hist = {}
    for x in rows:
        hist[x['k'] - x['thr']] = hist.get(x['k'] - x['thr'], 0) + 1
    print('histogram of k - threshold over all violations:', sorted(hist.items()))
    print('violations with k >= threshold - 3:')
    for x in rows:
        if x['k'] < x['thr'] - 3:
            continue
        print('  r=%d l=%d low=%s a=%d C(a)=%d k=%d thr=%d N=%d C(N)=%d %s' % (
            x['r'], x['l'], x['low'], x['a'], x['Ca'], x['k'], x['thr'], x['N'], x['CN'],
            '<-- AT/ABOVE THRESHOLD' if x['k'] >= x['thr'] else ''))
    amax = max(x['a'] for x in above)
    dp = plain_dp(amax)
    for x in above:
        assert dp[x['a']] == x['Ca'], ('table/DP mismatch for C(a)', x['a'])
    print('C(a) re-derived by a plain DP for all violating members at/above threshold: agree')
    memo = {}
    for x in above:
        e = expr(x['N'], memo)
        ev = evaluate(e)
        assert ev.value == x['N'] and ev.ones == x['CN'] <= 3 * x['k'] + x['Ca'] + 2
        tag = 'l%d-%s-k%d' % (x['l'], ('l1-' + '-'.join(map(str, x['low']))) if x['low'] else 'r1', x['k'])
        cert = {
            'id': 'ATLAS2-T0056-H0013-' + tag,
            'n': str(x['N']),
            'n_form': 'a*3^%d + (a+1)/3, a = 3^%d%s + 11 = %d' % (
                x['k'], x['l'], ''.join(' + 3^%d' % e for e in x['low']), x['a']),
            'claim': '||n|| <= %d = 3k + C(a) + 2 with k = %d, C(a) = %d; k >= l + l_(r-1) = %d' % (
                ev.ones, x['k'], x['Ca'], x['thr']),
            'ones': ev.ones,
            'evidence_status': 'COMPUTATIONALLY VERIFIED (upper bound only); with the exact value C(a) it refutes H-0013 '
                               '(requires >= 3k + C(a) + 3 for k >= l + l_(r-1))',
            'provenance': {'source': 'T0056 red team (finding F1), research/atlas2/T0056-H0013-r2/h0013_refute.py',
                           'repository': 'Polik9000/integer-complexity-lab, branch research/loop',
                           'date': '2026-12-25'},
            'method': 'expression assembled from table-optimal splits of the exact table (EXP-0011); C(n) of the table '
                      'equals the ones count',
            'notes': 'C(a) = C(%d) = %d from the exact table and from a separate plain DP over [1, %d].' % (
                x['a'], x['Ca'], amax),
            'expression': e,
        }
        print('  cert %s: n=%d ones=%d (budget %d)' % (cert['id'], x['N'], ev.ones, 3 * x['k'] + x['Ca'] + 2))
        if write:
            p = ROOT / 'certificates' / 'atlas2' / (cert['id'] + '.json')
            p.write_text(json.dumps(cert, indent=1, ensure_ascii=False) + '\n')


if __name__ == '__main__':
    main()

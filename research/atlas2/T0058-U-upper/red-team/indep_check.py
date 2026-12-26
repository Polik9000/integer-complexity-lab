"""Red team T0058: independent re-check of EXP-0021 numbers directly from the table (numpy, not stats.c).
Usage: python3 -I indep_check.py /path/to/cost.bin /path/to/stats.jsonl
(1) sanity values and an own DP for C(n), n <= 20000, against the table;
(2) trajectory C(107*3^k) - 3k;
(3) for blocks 21, 25, 28, 29 and the partial block 30 (3 does not divide n, 3n <= N): count, mean delta, F1 share,
    t_2 share, unit-bin hazards (compared with stats.jsonl), and hazards on a fine delta grid (width 0.05) to test the
    relative-defect collapse without the bin-centre approximation d + 1/2."""
import json, math, sys
import numpy as np

N = 4_000_000_000
mm = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
assert mm.shape[0] == N + 1
S2 = {r['b']: r for r in map(json.loads, open(sys.argv[2])) if r.get('S') == 2}
S1 = {(r['x'], r['b']): r for r in map(json.loads, open(sys.argv[2])) if r.get('S') == 1}

print('sanity C(1,2,6,107,299,897) =', [int(mm[i]) for i in (1, 2, 6, 107, 299, 897)])

M = 20000
c = np.zeros(M + 1, dtype=np.int64); c[1] = 1
for n in range(2, M + 1):
    best = int((c[1:n // 2 + 1] + c[n - 1:n - n // 2 - 1:-1]).min())
    d = 2
    while d * d <= n:
        if n % d == 0:
            best = min(best, int(c[d] + c[n // d]))
        d += 1
    c[n] = best
bad = np.nonzero(c[1:] != mm[1:M + 1].astype(np.int64))[0]
print('own DP vs table, n <= %d: mismatches = %d' % (M, len(bad)))

print('C(107*3^k) - 3k, k=0..8:', [int(mm[107 * 3 ** k]) - 3 * k for k in range(9)])

L3 = math.log(3.0)
FINE = 0.05
def block(b):
    lo, hi = 1 << b, (1 << (b + 1)) - 1
    hi = min(hi, N // 3)
    cnt = 0; sdel = 0.0; f1 = 0; t2 = 0
    ub_t = np.zeros(40, np.int64); ub_f = np.zeros(40, np.int64)
    fb_t = np.zeros(int(20 / FINE), np.int64); fb_f = np.zeros(int(20 / FINE), np.int64)
    for r in (1, 2):
        s = lo + ((r - lo) % 3)                         # first n >= lo with n % 3 == r
        CH = 3 * (1 << 22)
        for a in range(s, hi + 1, CH):
            e = min(a + CH - 3, hi)                     # last n in chunk, same residue
            e -= (e - a) % 3
            k = (e - a) // 3 + 1
            cn = np.asarray(mm[a:e + 1:3], dtype=np.int64)
            c3 = np.asarray(mm[3 * a:3 * e + 1:9], dtype=np.int64)
            c2 = np.asarray(mm[2 * a:2 * e + 1:6], dtype=np.int64)
            assert len(cn) == len(c3) == len(c2) == k
            nn = np.arange(a, e + 1, 3, dtype=np.float64)
            dl = cn - 3.0 * np.log(nn) / L3
            isf = c3 <= cn + 2
            cnt += k; sdel += float(dl.sum()); f1 += int(isf.sum()); t2 += int((c2 == cn + 2).sum())
            d = np.clip(np.floor(dl).astype(np.int64), 0, 39)
            ub_t += np.bincount(d, minlength=40); ub_f += np.bincount(d[isf], minlength=40)
            fd = np.clip(np.floor(dl / FINE).astype(np.int64), 0, len(fb_t) - 1)
            fb_t += np.bincount(fd, minlength=len(fb_t)); fb_f += np.bincount(fd[isf], minlength=len(fb_t))
    return dict(cnt=cnt, mean=sdel / cnt, f1=f1, t2=t2, ub_t=ub_t, ub_f=ub_f, fb_t=fb_t, fb_f=fb_f)

res = {}
for b in (21, 25, 28, 29, 30):
    R = block(b); res[b] = R
    s = S2[b]
    ref_bins = {d: (t, f) for d, t, f in s['bins']}
    mine = {d: (int(R['ub_t'][d]), int(R['ub_f'][d])) for d in range(40) if R['ub_t'][d]}
    nd = sum(1 for d in set(ref_bins) | set(mine) if ref_bins.get(d) != mine.get(d))
    t2ref = S1.get((2, b))
    print('b=%d cnt=%d (ref %d) mean=%.6f (ref %.6f) F1=%.4f%% (ref %.4f%%) t2=%.3f%% (ref %s) unit-bins differing: %d' % (
        b, R['cnt'], s['cnt'], R['mean'], s['mean_delta'], 100 * R['f1'] / R['cnt'], 100 * s['f1'] / s['cnt'],
        100 * R['t2'] / R['cnt'], '%.3f%%' % (100 * t2ref['tight'] / t2ref['tot']) if t2ref else '-', nd))
    for d in sorted(mine):
        if mine[d][0] >= 10**5:
            t, f = mine[d]
            lo = d * int(1 / FINE); hi = lo + int(1 / FINE)
            ft = R['fb_t'][lo:hi]; cen = (np.arange(lo, hi) + 0.5) * FINE
            wmean = float((ft * cen).sum() / ft.sum())
            print('   d=%d t=%d h=%.3f%% centre z=%.3f, true within-bin mean z=%.3f' % (
                d, t, 100 * f / t, d + 0.5 - R['mean'], wmean - R['mean']))

pts = [(0.34, 3.78), (0.517, 6.32), (0.72, 9.65), (1.34, 22.06), (1.517, 27.99), (1.72, 36.67), (2.517, 68.92), (2.72, 78.33)]
def phi(z):
    for (z0, h0), (z1, h1) in zip(pts, pts[1:]):
        if z0 <= z <= z1:
            w = (z - z0) / (z1 - z0)
            return math.exp((1 - w) * math.log(h0) + w * math.log(h1))
    return None

print('fine-grid collapse: hazard (%) at relative defect z = delta - mean(b), z-bins of width 0.2, cells >= 1e5')
grid = np.arange(-2.0, 2.81, 0.2)
print('   z     ' + '  '.join('b=%-6d' % b for b in res) + '  author-phi')
for z0 in grid:
    line = []
    for b, R in res.items():
        cen = (np.arange(len(R['fb_t'])) + 0.5) * FINE - R['mean']
        m = (cen >= z0) & (cen < z0 + 0.2)
        t = int(R['fb_t'][m].sum()); f = int(R['fb_f'][m].sum())
        line.append('%7.3f ' % (100 * f / t) if t >= 10**5 else '   -    ')
    p = phi(z0 + 0.1)
    print('%5.1f  ' % z0 + ' '.join(line) + ('  %.3f' % p if p else '  -'))

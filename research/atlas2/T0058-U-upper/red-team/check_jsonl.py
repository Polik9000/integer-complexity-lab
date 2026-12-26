"""Red team T0058: re-analysis of EXP-0021 stats.jsonl (no table access).
Usage: python3 -I check_jsonl.py stats.jsonl
Checks: README numbers (F1 shares, t_107, hazard table, witnesses), Q1 extended to cells the author's z-range excluded,
untested even blocks 22/26, discrimination of the collapse (shift c per block instead of mean delta), coarse skew."""
import json, math, sys

rows = [json.loads(l) for l in open(sys.argv[1])]
S1 = [r for r in rows if r.get('S') == 1]
S2 = {r['b']: r for r in rows if r.get('S') == 2}

print('== F1 share (3 not| n), wsum vs w1 ==')
for b in range(10, 31):
    r = S2[b]
    print(b, 'full' if r['full'] else 'PART', '%.3f%%' % (100 * r['f1'] / r['cnt']),
          'wsum/f1=%.3f' % (r['wsum'] / r['f1']), 'w1==wsum' if r['w1'] == r['wsum'] else 'DIFF')

print('== t_x shares for x=107 and x=2 ==')
for x in (107, 2):
    print(x, [(r['b'], round(100 * r['tight'] / r['tot'], 2), r['full']) for r in S1 if r['x'] == x and r['b'] >= 10])

def h(b, d):
    for dd, t, f in S2[b]['bins']:
        if dd == d:
            return t, f / t
    return 0, float('nan')

print('== hazard table b x d (count, %) ==')
for b in (20, 24, 28):
    print(b, [(d, h(b, d)[0], round(100 * h(b, d)[1], 2)) for d in range(3, 11) if h(b, d)[0]])

def build_phi(blocks, zlo, zhi, tmin, shift):
    pts = sorted((d + 0.5 - shift(b), f / t) for b in blocks for d, t, f in S2[b]['bins']
                 if t >= tmin and zlo <= d + 0.5 - shift(b) <= zhi and f > 0)
    return pts

def interp(pts, z):
    for (z0, h0), (z1, h1) in zip(pts, pts[1:]):
        if z0 <= z <= z1:
            w = (z - z0) / (z1 - z0) if z1 > z0 else 0
            return math.exp((1 - w) * math.log(h0) + w * math.log(h1))
    return None

mean = lambda b: S2[b]['mean_delta']

print('== author phi (8 points), applied to all blocks 14..30, cells t>=1e5 inside range ==')
A = build_phi((20, 24, 28), 0.3, 2.8, 10**4, mean)
print('points', len(A))
for b in range(14, 31):
    out = []
    for d, t, f in S2[b]['bins']:
        z = d + 0.5 - mean(b)
        if t >= 10**5:
            p = interp(A, z)
            out.append('d%d z=%.2f r=%s' % (d, z, '%.3f' % (f / t / p) if p else 'out'))
    print(b, '; '.join(out))

print('== extended phi: all bins of 20/24/28 with t>=1e4, no z restriction ==')
B = build_phi((20, 24, 28), -99, 99, 10**4, mean)
print('points', [(round(z, 2), round(100 * p, 3)) for z, p in B])
mono = all(B[i + 1][1] >= B[i][1] for i in range(len(B) - 1))
print('extended phi monotone in z:', mono)
for b in range(14, 31):
    out = []
    for d, t, f in S2[b]['bins']:
        z = d + 0.5 - mean(b)
        if t >= 10**5:
            p = interp(B, z)
            if p:
                out.append('d%d z=%.2f r=%.3f%s' % (d, z, f / t / p, '' if 0.8 <= f / t / p <= 1.25 else ' MISS'))
    print(b, '; '.join(out))

print('== discrimination: replace mean delta(b) by mean(24) + c*(b-24); phi from 20/24/28 (z in [0.3,2.8] as author);')
print('   Q1 cells: odd blocks 21..29, t>=1e5, z in range; report n cells, min/max ratio, pass ==')
for c in (0.0, 0.10, 0.15, 0.18, 0.20, 0.22, 0.25, 0.30, 0.40):
    sh = lambda b, c=c: mean(24) + c * (b - 24)
    P = build_phi((20, 24, 28), 0.3, 2.8, 10**4, sh)
    P = sorted(P)
    rs = []
    for b in (21, 23, 25, 27, 29):
        for d, t, f in S2[b]['bins']:
            z = d + 0.5 - sh(b)
            if t >= 10**5 and P and P[0][0] <= z <= P[-1][0]:
                p = interp(P, z)
                if p:
                    rs.append(f / t / p)
    mono = all(P[i + 1][1] >= P[i][1] for i in range(len(P) - 1))
    print('c=%.2f phi_pts=%d monotone=%s cells=%d ratio=[%.3f, %.3f] pass=%s' % (
        c, len(P), mono, len(rs), min(rs) if rs else float('nan'), max(rs) if rs else float('nan'),
        bool(rs) and all(0.8 <= r <= 1.25 for r in rs)))

print('== coarse third moment of delta from unit bins (bin centres; indicative only) ==')
for b in (20, 24, 28):
    r = S2[b]; n = r['cnt']; m = r['mean_delta']
    m2 = sum(t * (d + 0.5 - m) ** 2 for d, t, f in r['bins']) / n
    m3 = sum(t * (d + 0.5 - m) ** 3 for d, t, f in r['bins']) / n
    print(b, 'skew~%.3f' % (m3 / m2 ** 1.5))

print('== model: implied per-step hazards vs T0001 conditional hazards (b=22, 26) ==')
obs_h = {22: (5.27, 1.19, 0.51), 26: (5.84, 1.51, 0.66)}
mod = {22: (4.965, 7.321, 8.253), 26: (5.280, 7.876, 9.067)}
for b in (22, 26):
    c1, c2, c3 = [v / 100 for v in mod[b]]
    print(b, 'model h1=%.2f h2=%.2f h3=%.2f' % (100 * c1, 100 * (c2 - c1) / (1 - c1), 100 * (c3 - c2) / (1 - c2)),
          'observed (T0001) h1,h2,h3 =', obs_h[b])

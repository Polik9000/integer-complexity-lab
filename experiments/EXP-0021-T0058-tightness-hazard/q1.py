"""EXP-0021 held-out check Q1 (registered after the main run; written after seeing the S2 bins of blocks 16, 20, 24, 28
and 30 only). phi(z) is fixed from blocks 20, 24, 28: z = d + 0.5 - mean_delta(b), log-linear interpolation of the
hazard. Test: odd blocks 21..29, bins with >= 1e5 members and z in [0.34, 2.72]; ratio h/phi must lie in [0.8, 1.25].
Usage: python3 q1.py stats.jsonl"""
import json, math, sys
rows = [json.loads(l) for l in open(sys.argv[1])]
S2 = {r['b']: r for r in rows if r.get('S') == 2}
pts = []
for b in (20, 24, 28):
    m = S2[b]['mean_delta']
    for d, t, f in S2[b]['bins']:
        z = d + 0.5 - m
        if 0.3 <= z <= 2.8 and t >= 10**4:
            pts.append((z, f / t))
pts.sort()
def phi(z):
    for (z0, h0), (z1, h1) in zip(pts, pts[1:]):
        if z0 <= z <= z1:
            w = (z - z0) / (z1 - z0)
            return math.exp((1 - w) * math.log(h0) + w * math.log(h1))
    return None
print('phi points', [(round(z, 3), round(100 * h, 2)) for z, h in pts])
ok = True; n = 0
for b in (21, 23, 25, 27, 29):
    m = S2[b]['mean_delta']
    for d, t, f in S2[b]['bins']:
        z = d + 0.5 - m
        if t >= 10**5 and pts[0][0] <= z <= pts[-1][0]:
            p = phi(z); r = (f / t) / p; n += 1
            good = 0.8 <= r <= 1.25; ok &= good
            print(b, d, t, 'z=%.3f' % z, 'h=%.3f%%' % (100 * f / t), 'phi=%.3f%%' % (100 * p), 'ratio=%.3f' % r, 'ok' if good else 'MISS')
print('Q1', 'PASS' if ok and n > 0 else 'FAIL', 'cells', n)

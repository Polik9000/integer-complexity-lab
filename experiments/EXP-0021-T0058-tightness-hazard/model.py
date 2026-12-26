"""EXP-0021 post-hoc heuristic model (no evidence label; OBSERVATION-level fit).
(a) Spread of delta per block from the S2 bins (bin centres, Sheppard-corrected).
(b) Model: first-drop hazard at step j for an n with relative defect z is phi(z - s*j), s = growth of mean delta per factor 3;
    P(drop within H steps | z) = 1 - prod_{j<H} (1 - phi(z - s j)). Compared with the observed shares p_H(b) (T0001, EXP-0011).
phi: log-linear interpolation of the points of blocks 20, 24, 28 (as in q1.py), extended log-linearly beyond the ends
(lower end with the slope of the first segment), capped at 1. Usage: python3 model.py stats.jsonl"""
import json, math, sys
rows = [json.loads(l) for l in open(sys.argv[1])]
S2 = {r['b']: r for r in rows if r.get('S') == 2}
pts = sorted((d + 0.5 - S2[b]['mean_delta'], f / t) for b in (20, 24, 28) for d, t, f in S2[b]['bins']
             if t >= 10**4 and 0.3 <= d + 0.5 - S2[b]['mean_delta'] <= 2.8)
def phi(z):
    if z <= pts[0][0]:
        (z0, h0), (z1, h1) = pts[0], pts[1]
    elif z >= pts[-1][0]:
        (z0, h0), (z1, h1) = pts[-2], pts[-1]
    else:
        for (z0, h0), (z1, h1) in zip(pts, pts[1:]):
            if z0 <= z <= z1: break
    w = (z - z0) / (z1 - z0)
    return min(1.0, math.exp((1 - w) * math.log(h0) + w * math.log(h1)))
print('(a) mean and sd of delta (3 does not divide n):')
for b in range(14, 31):
    r = S2[b]; n = r['cnt']; m = r['mean_delta']
    v = sum(t * (d + 0.5 - m) ** 2 for d, t, f in r['bins']) / n - 1 / 12
    print('  b=%d mean=%.3f sd=%.3f' % (b, m, math.sqrt(v)))
obs = {(1, 26): 5.837, (2, 26): 7.256, (3, 26): 7.867, (1, 22): 5.271, (2, 22): 6.402, (3, 22): 6.881}
print('(b) model vs observed p_H(b) (observed from T0001 README, %):')
for b in (22, 26):
    s = (S2[b + 1]['mean_delta'] - S2[b - 1]['mean_delta']) / 2 * math.log2(3)
    for H in (1, 2, 3, 40):
        tot = 0.0
        for d, t, f in S2[b]['bins']:
            z = d + 0.5 - S2[b]['mean_delta']
            q = 1.0
            for j in range(H):
                q *= 1 - phi(z - s * j)
            tot += t * (1 - q)
        print('  b=%d s=%.3f H=%d model=%.3f%% observed=%s' % (b, s, H, 100 * tot / S2[b]['cnt'], obs.get((H, b), '-')))

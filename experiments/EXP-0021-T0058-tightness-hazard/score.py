"""EXP-0021 scoring of the pre-registered predictions P1-P5 (written before the run).
Usage: python3 score.py stats.jsonl"""
import json, sys

rows = [json.loads(l) for l in open(sys.argv[1])]
S1 = [r for r in rows if r.get('S') == 1]
S2 = {r['b']: r for r in rows if r.get('S') == 2}

def share(a, b):
    return a / b if b else float('nan')

res = {}
# P1: t_x(b) strictly decreasing over consecutive full blocks with b >= 20, for x in {2,4,5,7,8,10,11}.
p1 = {}
for x in [2, 4, 5, 7, 8, 10, 11]:
    seq = sorted((r['b'], share(r['tight'], r['tot'])) for r in S1 if r['x'] == x and r['full'] and r['b'] >= 20)
    p1[x] = all(seq[i + 1][1] < seq[i][1] for i in range(len(seq) - 1)) and len(seq) >= 2
res['P1'] = (all(p1.values()), p1)

def h(b, d):
    for dd, t, f in S2[b]['bins']:
        if dd == d:
            return t, share(f, t)
    return 0, float('nan')

# P2: h(b,d) nondecreasing in d for b in {24, 28}, bins with >= 1e4 members.
p2 = {}
for b in [24, 28]:
    seq = [(d, s) for d, t, f in S2[b]['bins'] for s in [share(f, t)] if t >= 10**4]
    p2[b] = all(seq[i + 1][1] >= seq[i][1] for i in range(len(seq) - 1))
res['P2'] = (all(p2.values()), p2)

# P3: for each d with >= 1e4 members in b = 20, 24, 28: h(20,d) < h(24,d) < h(28,d).
p3 = {}
for d in range(40):
    t20, h20 = h(20, d); t24, h24 = h(24, d); t28, h28 = h(28, d)
    if min(t20, t24, t28) >= 10**4:
        p3[d] = h20 < h24 < h28
res['P3'] = (all(p3.values()) and len(p3) > 0, p3)

# P4: increments of mean delta over consecutive full blocks 20..29 all in [0.02, 0.25].
inc = [S2[b + 1]['mean_delta'] - S2[b]['mean_delta'] for b in range(20, 29)]
res['P4'] = (all(0.02 <= v <= 0.25 for v in inc), [round(v, 4) for v in inc])

# P5: over full blocks 24..29: sum witnesses (j <= 100) explain >= 50 % of F1, j = 1 alone >= 25 %.
F = sum(S2[b]['f1'] for b in range(24, 30)); W = sum(S2[b]['wsum'] for b in range(24, 30)); W1 = sum(S2[b]['w1'] for b in range(24, 30))
res['P5'] = (share(W, F) >= 0.5 and share(W1, F) >= 0.25, {'wsum/f1': round(share(W, F), 4), 'w1/f1': round(share(W1, F), 4)})

for k, (ok, detail) in res.items():
    print(k, 'PASS' if ok else 'FAIL', detail)

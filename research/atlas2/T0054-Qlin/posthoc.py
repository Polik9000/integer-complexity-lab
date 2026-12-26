"""Post-hoc (not pre-registered) breakdown of revsearch output: heads with a certified violation at W >= w, per level.
Usage: python3 posthoc.py viol.json"""
import sys, json, collections
V = json.load(open(sys.argv[1]))
best = {}
for d in V:
    k = (d['side'], d['a'])
    best[k] = max(best.get(k, 0), d['W'])
ells = sorted(set(d['ell'] for d in V))
for side in ('minus', 'plus'):
    print(f"# {side}: number of heads with a certified violation at W >= w")
    ws = list(range(10, 23))
    print("  ell " + " ".join(f"{w:6d}" for w in ws))
    for l in ells:
        row = []
        for w in ws:
            row.append(sum(1 for (s, a), W in best.items() if s == side and W >= w and 3 ** l <= a < 3 ** (l + 1)))
        print(f"  {l:3d} " + " ".join(f"{x:6d}" for x in row))
# which cofactor sizes realise the longest violations
print("# longest violations per level: log3 r and log3 M")
import math
for l in ells:
    for side in ('minus', 'plus'):
        Vs = [d for d in V if d['ell'] == l and d['side'] == side]
        if not Vs:
            continue
        m = max(d['W'] for d in Vs)
        tops = [d for d in Vs if d['W'] == m]
        lr = sorted(round(math.log(d['r'], 3), 1) for d in tops)
        print(f"  ell={l} {side} maxW={m} count={len(tops)} log3(r) in [{lr[0]}, {lr[-1]}]")

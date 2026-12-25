"""T0053 post-hoc observation (not pre-registered): split the (Q^-) side-regime violations of T0050 (side.txt) and the
heads of explore_small.txt by the observed instability Delta_obs (column 3 of explore_small.txt; >= 1 certifies instability).
Usage: python3 side_status.py <T0050 dir>"""
import sys, os, collections
d = sys.argv[1]
rows = [l.split() for l in open(os.path.join(d, 'explore_small.txt')) if l[0].isdigit()]
st = {r[0]: r[2] for r in rows}
print(f"prime heads: {len(rows)}; Delta_obs = 0: {sum(1 for r in rows if r[2] == '0')}; Delta_obs >= 1: {sum(1 for r in rows if r[2] != '0')}")
viol = collections.Counter(); heads = collections.defaultdict(set)
for l in open(os.path.join(d, 'side.txt')):
    h = l.split()[1]; k = 'unstable' if st[h] != '0' else 'Delta_obs=0'
    viol[k] += 1; heads[k].add(int(h))
for k in ('unstable', 'Delta_obs=0'):
    print(f"side-regime (Q^-) violations at {k} heads: {viol[k]} in {len(heads[k])} heads: {sorted(heads[k])}")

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
# Split by a mod 3 (added after the red team; Corollary 2 concerns only heads a = 2 mod 3).
for r3 in (2, 1):
    hs = [r for r in rows if int(r[0]) % 3 == r3]
    print(f"a = {r3} mod 3: heads {len(hs)} (Delta_obs = 0: {sum(1 for r in hs if r[2] == '0')}, unstable: {sum(1 for r in hs if r[2] != '0')})")
    for k in ('unstable', 'Delta_obs=0'):
        hk = sorted(h for h in heads[k] if h % 3 == r3)
        vk = sum(1 for l in open(os.path.join(d, 'side.txt')) if int(l.split()[1]) % 3 == r3 and (st[l.split()[1]] != '0') == (k == 'unstable'))
        print(f"  violations at {k} heads: {vk} in {len(hk)} heads: {hk}")

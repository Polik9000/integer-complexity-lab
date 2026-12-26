"""For every k <= K, check that S_k covers all leaders n < 4e9 with
delta(n) < k delta(2) (exact test), for several pruning variants.
usage: python3 check_levels.py K leadersK.txt [variant ...]
variants: full, notrunc, noD2, noleaf, none"""
import os
import subprocess
import sys
import time

from build import Builder
from ldp import Table, defect_lt_kalpha, leader, t_poly

K = int(sys.argv[1])
tab = Table()
cand = []
for line in open(sys.argv[2]):
    n, c = map(int, line.split())
    if leader(n, tab):
        cand.append((n, c))
variants = sys.argv[3:] or ['full']
opts = {'full': {}, 'notrunc': dict(trunc=False), 'noD2': dict(D2=False),
        'noleaf': dict(leafrule=False), 'none': dict(trunc=False, D2=False, leafrule=False)}


def covered(S):
    lines = []
    for (t, C, nf) in S:
        p, nv = t_poly(t)
        lines.append('%d %d %d %s' % (C, nv, len(p), ' '.join('%d %d' % mc for mc in sorted(p.items()))))
    out = subprocess.run(['./effreps', os.environ.get('ICL_COST_BIN', 'cost.bin')],
                         input='\n'.join(lines) + '\n', capture_output=True, text=True,
                         check=True).stdout
    return {int(l.split()[0]) for l in out.split('\n') if l}


for v in variants:
    t0 = time.time()
    b = Builder(tab, verbose=False, **opts[v])
    b.run(K)
    sizes, bad = [], []
    for k in range(1, K + 1):
        B = {n for n, c in cand if defect_lt_kalpha(c, n, k)}
        cov = covered(b.S[k])
        sizes.append(len(b.S[k]))
        if B - cov:
            bad.append((k, sorted(B - cov)[:5]))
    print('%-8s K=%d sizes %s  levels with missing leaders: %s  (%.0fs)'
          % (v, K, sizes, bad or 'none', time.time() - t0), flush=True)

import os
import subprocess, collections
from build import Builder
from ldp import Table, fmt, leader, t_poly
tab = Table()
b = Builder(tab, verbose=False); b.run(34); S = b.S[34]
lines = []
for (t, C, nf) in S:
    p, nv = t_poly(t)
    lines.append('%d %d %d %s' % (C, nv, len(p), ' '.join('%d %d' % mc for mc in sorted(p.items()))))
out = subprocess.run(['./effreps', os.environ.get('ICL_COST_BIN', 'cost.bin')], input='\n'.join(lines)+'\n',
                     capture_output=True, text=True, check=True).stdout
cnt = collections.Counter(); ex = {}
for l in out.split('\n'):
    if not l: continue
    N, i = map(int, l.split())
    if not leader(N, tab):
        cnt[i] += 1; ex.setdefault(i, N)
print('pairs producing non-leaders:', len(cnt))
for i, c in cnt.most_common(12):
    print('  %-40s : %d   #nonleaders %d e.g. %d' % (fmt(S[i][0]), S[i][1], c, ex[i]))

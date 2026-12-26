import sys
sys.path.insert(0, 'research-loop/research/atlas2/T0015-alg8-certificate')
from build import Builder
from ldp import Table
from cov import covered
tab = Table()
K = int(sys.argv[1])
b = Builder(tab, verbose=False); b.run(K)
cov = covered([(p[0], p[1]) for p in b.S[K]])
nonlead = sum(1 for n in cov if n % 3 == 0 and tab(n) == tab(n // 3) + 3)
lowdef = sum(1 for n in cov if 3 ** tab(n) * 2 ** (3 * K) < n ** 3 * 3 ** (2 * K))
print('K', K, 'covered', len(cov), 'non-leaders', nonlead, 'delta<K alpha', lowdef, 'delta>=K alpha', len(cov) - lowdef)

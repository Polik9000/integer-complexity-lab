"""Coverage check of S_{K,delta(2)} against the exact table (all leaders
n < 4e9 with delta(n) < K delta(2)) and against Altman's layers 1..K, using
the C enumerator ./effreps.

usage: python3 validate_big.py K leadersK.txt altman_output.txt
"""
import os
import subprocess
import sys
import time

from build import Builder
from ldp import (Table, defect_lt_kalpha, fmt, leader, nf_of_tree, parse_layers,
                 t_degree, t_poly)

K = int(sys.argv[1])
tab = Table()
t0 = time.time()
b = Builder(tab, verbose=False)
b.run(K)
S = b.S[K]
tb = time.time() - t0


def covered_by(pairs):
    lines = []
    for (t, C, *_r) in pairs:
        p, nv = t_poly(t)
        lines.append('%d %d %d %s' % (C, nv, len(p), ' '.join('%d %d' % mc for mc in sorted(p.items()))))
    out = subprocess.run(['./effreps', os.environ.get('ICL_COST_BIN', 'cost.bin')],
                         input='\n'.join(lines) + '\n', capture_output=True, text=True,
                         check=True).stdout
    cov = {}
    for line in out.split('\n'):
        if line:
            N, i = map(int, line.split())
            cov.setdefault(N, set()).add(i)
    return cov


L = set()
for line in open(sys.argv[2]):
    n, c = map(int, line.split())
    if defect_lt_kalpha(c, n, K) and leader(n, tab):
        L.add(n)
t1 = time.time()
cov = covered_by(S)
deg = {}
for p in S:
    deg[t_degree(p[0])] = deg.get(t_degree(p[0]), 0) + 1
print('K=%d: |S_K| = %d (built in %.1fs), degrees %s' % (K, len(S), tb, deg))
print('  leaders n < %d with delta < K*delta(2): %d' % (tab.N, len(L)))
miss = sorted(L - set(cov))
print('  covered by S_K: %d, MISSING %d %s  (enum %.1fs)'
      % (len(L & set(cov)), len(miss), miss[:10], time.time() - t1))
nonB = [N for N in cov if N not in L]
print('  efficiently represented numbers < table bound not in B_{K alpha}: %d '
      '(non-leaders %d, leaders with larger defect %d)'
      % (len(nonB), sum(1 for N in nonB if not leader(N, tab)),
         sum(1 for N in nonB if leader(N, tab))))
usedS = set().union(*[v for N, v in cov.items() if N in L])
useless = [i for i in range(len(S)) if i not in usedS]
print('  pairs of S_K that cover no element of B below the table bound: %d %s'
      % (len(useless), [fmt(S[i][0]) + ' : %d' % S[i][1] for i in useless][:12]))

if len(sys.argv) > 3:
    layers, other = parse_layers(open(sys.argv[3]).read())
    A = [(t, C, nf_of_tree(t)) for k in range(1, K + 1) for (t, C) in layers.get(k, [])]
    covA = covered_by(A)
    print('  Altman layers 1..%d: %d pairs (%d distinct polynomials); covers %d/%d of B; '
          'B covered by one side only: %d'
          % (K, len(A), len({a[2] for a in A}), len(L & set(covA)), len(L),
             len((L & set(covA)) ^ (L & set(cov)))))
    usedA = set().union(*[v for N, v in covA.items() if N in L])
    uselessA = [i for i in range(len(A)) if i not in usedA]
    print('  Altman pairs covering no element of B below the table bound: %d' % len(uselessA))

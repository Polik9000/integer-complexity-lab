"""Validation of S_{K, delta(2)} (default K = 12) without trusting Altman's code.

(a) every leader n < X (default 4e9 - 1, the table bound) with
    delta(n) < K delta(2) is efficiently 3-represented by a pair of S_K;
(b) for K = 12: compare with the classification AZ Thm 5.1 (A_{12 delta(2)});
(c) compare with Altman's `lowdefect K` output (layers 1..K): sizes, mutual
    coverage by the dominance relation, and numerically.
"""
import os
import subprocess
import sys
import time

from build import Builder
from ldp import (Table, defect_lt_kalpha, eff_reps, fmt, leader, nf_of_tree,
                 parse_layers, t_degree, t_eval1, t_leaf_paths, t_subst_leaf)
from compare import coverage_map

K = int(sys.argv[1]) if len(sys.argv) > 1 else 12
LEADERS = sys.argv[2] if len(sys.argv) > 2 else 'leaders%d.txt' % K
ALTMAN = sys.argv[3] if len(sys.argv) > 3 else 'ld%d.txt' % K

tab = Table()
X = tab.N - 1
t0 = time.time()
b = Builder(tab, verbose=False)
b.run(K)
S = b.S[K]
print('S_%d built: %d pairs (%.1fs); sizes by k:' % (K, len(S), time.time() - t0),
      [len(b.S[k]) for k in range(1, K + 1)])

# ---------------------------------------------------------------- (a)
L = set()
for line in open(LEADERS):
    n, c = map(int, line.split())
    assert tab(n) == c
    if defect_lt_kalpha(c, n, K) and leader(n, tab):
        L.add(n)
print('(a) exact leaders n <= %d with delta(n) < %d*delta(2): %d' % (X, K, len(L)))
covered = {}
for (t, C, nf) in S:
    for N, n in eff_reps(t, C, X, tab):
        covered.setdefault(N, []).append(fmt(t))
miss = sorted(L - set(covered))
print('    efficiently 3-represented by S_%d: %d; MISSING: %d %s'
      % (K, len(L & set(covered)), len(miss), miss[:20]))
extra = sorted(n for n in covered if n not in L and leader(n, tab)
               and defect_lt_kalpha(tab(n), n, K))
assert not extra
nonB = len([n for n in covered if n not in L])
print('    numbers <= X efficiently represented by S_%d but not in B: %d' % (K, nonB))

# ---------------------------------------------------------------- (b)
if K == 12:
    fam = {}   # leader-part generators: (base value m, complexity) for n = m*3^k

    def add(m, c):
        if m <= X:
            fam[m] = c if m not in fam else min(fam[m], c)
    for k in range(0, 21):
        add(3 ** k, 3 * k) if k >= 1 else None
        for a in range(0, 12):
            if a or k:
                add(2 ** a * 3 ** k, 2 * a + 3 * k)
        for a in range(7):
            add(5 * 2 ** a * 3 ** k, 5 + 2 * a + 3 * k)
        for a in range(6):
            add(7 * 2 ** a * 3 ** k, 6 + 2 * a + 3 * k)
        for a in range(4):
            add(19 * 2 ** a * 3 ** k, 9 + 2 * a + 3 * k)
        for a in range(3):
            add(13 * 2 ** a * 3 ** k, 8 + 2 * a + 3 * k)
            add(55 * 2 ** a * 3 ** k, 12 + 2 * a + 3 * k)
        for a in range(2):
            add(37 * 2 ** a * 3 ** k, 11 + 2 * a + 3 * k)
        add(25 * 3 ** k, 10 + 3 * k)
        add(17 * 3 ** k, 9 + 3 * k)
        add(73 * 3 ** k, 13 + 3 * k)
        for a in range(3):
            for bb in range(3 - a):
                for l in range(0, 21):
                    if bb or l:
                        add(2 ** a * (2 ** bb * 3 ** l + 1) * 3 ** k,
                            2 * (a + bb) + 3 * (l + k) + 1)
    add(1, 1)
    bad = [(m, c, tab(m)) for m, c in fam.items() if tab(m) != c]
    print('(b) AZ Thm 5.1 families: %d numbers <= X; listed complexity != table: %d %s'
          % (len(fam), len(bad), bad[:5]))
    famL = {m for m in fam if leader(m, tab)}
    famdef = all(defect_lt_kalpha(fam[m], m, 12) for m in fam)
    print('    all family members have delta < 12 delta(2): %s' % famdef)
    print('    family leaders == table leaders (<= X): %s  (fam-only %s, table-only %s)'
          % (famL == L, sorted(famL - L)[:10], sorted(L - famL)[:10]))

# ---------------------------------------------------------------- (c)
try:
    text = open(ALTMAN).read()
except FileNotFoundError:
    text = subprocess.run([os.environ.get('ALTMAN_LOWDEFECT', 'lowdefect'), str(K)],
                          capture_output=True, text=True, check=True).stdout
layers, other = parse_layers(text)
A = [(t, C, nf_of_tree(t)) for k in range(1, K + 1) for (t, C) in layers.get(k, [])]
print('(c) Altman layers 1..%d: %d pairs (per layer %s); unparsed lines: %s'
      % (K, len(A), [len(layers.get(k, [])) for k in range(1, K + 1)], other))


cm = coverage_map(S, A)
unc = [q for q in A if not cm[id(q)]]
print('    Altman pairs covered by a pair of ours (specialisation/scaling, cost ok): %d/%d'
      % (len(A) - len(unc), len(A)))
for q in unc:
    reps = [N for N, n in eff_reps(q[0], q[1], X, tab)]
    inB = [N for N in reps if N in L]
    print('      not structurally covered: %-28s : %d   efficient reps <= X: %d, in B: %s'
          % (fmt(q[0]), q[1], len(reps), inB[:6]))
cm2 = coverage_map(A, S)
unc2 = [q for q in S if not cm2[id(q)]]
print('    our pairs covered by an Altman pair: %d/%d' % (len(S) - len(unc2), len(S)))
for q in unc2:
    print('      not covered: %s : %d' % (fmt(q[0]), q[1]))
# numerically
covA = set()
for (t, C, nf) in A:
    for N, n in eff_reps(t, C, X, tab):
        covA.add(N)
print('    numerically (<= X): Altman covers %d/%d of B, ours %d/%d; B-elements covered by '
      'exactly one side: %s'
      % (len(L & covA), len(L), len(L & set(covered)), len(L),
         sorted((L & covA) ^ (L & set(covered)))[:10]))
deg = {}
for p in S:
    deg[t_degree(p[0])] = deg.get(t_degree(p[0]), 0) + 1
print('    degree distribution of S_%d: %s' % (K, deg))

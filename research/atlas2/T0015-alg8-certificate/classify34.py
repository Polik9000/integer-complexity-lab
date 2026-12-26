"""Classify Altman's pairs (layers 1..34) that are not structurally covered by S_34."""
import collections
from build import Builder
from compare import coverage_map
from ldp import Table, fmt, leader, nf_of_tree, parse_layers, t_cost, t_lead
tab = Table()
b = Builder(tab, verbose=False); b.run(34); S = b.S[34]
layers, _ = parse_layers(open('../lowdefect34.txt').read())
A = [(t, C, nf_of_tree(t)) for k in range(1, 35) for (t, C) in layers[k]]
cm = coverage_map(S, A)
unc = [q for q in A if not cm[id(q)]]
cls = collections.Counter()
ex = {}
for t, C, nf in unc:
    tc = t_cost(t, tab.get)
    if tc is not None and tc < C:
        c = 'C > ||f|| (represents nothing efficiently)'
    elif not t[1]:
        c = 'constant, non-leader' if tab.has(t[0]) and not leader(t[0], tab) else 'constant, other'
    elif t[0] % 3 == 0:
        c = 'root label divisible by 3 (R4: no leaders)'
    elif any(not sub[1] and (sub[0] + cc) % 3 == 0 for sub, cc in t[1]):
        c = 'root leaf w x + c with 3 | w+c (R5: leaders need x >= 1)'
    else:
        c = 'other'
    cls[c] += 1
    ex.setdefault(c, []).append(fmt(t) + ' : %d' % C)
print('uncovered Altman pairs:', len(unc))
for c, n in cls.most_common():
    print('  %5d  %s   e.g. %s' % (n, c, ex[c][:3]))

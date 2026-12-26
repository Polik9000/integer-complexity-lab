# dump each pair as: C d nmon (mask coeff)*, skipping pairs with a coefficient sum > X (they represent nothing <= X)
import os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, D); sys.path.insert(0, D+'/../T0015-alg8-certificate')
from bound import expand, renumber
from ldp import parse_line
X = int(sys.argv[2]); out = open(sys.argv[3], 'w'); n = kept = 0
for line in open(sys.argv[1]):
    if ' : ' not in line: continue
    t, C = parse_line(line.strip()); n += 1
    pl, d = renumber(*expand(t))
    if sum(pl.values()) > X: continue
    kept += 1
    out.write('%d %d %d %s\n' % (C, d, len(pl), ' '.join('%d %d' % (m, c) for m, c in sorted(pl.items()))))
print('pairs', n, 'kept', kept)

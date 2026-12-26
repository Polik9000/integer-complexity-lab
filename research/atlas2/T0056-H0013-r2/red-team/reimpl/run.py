import sys, time, json
from clusolve import load, solve_pair, analyse, ev
from collections import Counter
import os
path = os.environ.get('COVERING') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'T0015-alg8-certificate', 'covering_S34.txt')
mode = sys.argv[1]
extra = int(sys.argv[2]) if len(sys.argv) > 2 else 0
skip = (sys.argv[3] == 'skip') if len(sys.argv) > 3 else False
pairs = load(path)
t0 = time.time()
nfam = 0; nskip = 0; res = []
Hc = Counter()
for idx, (line, poly, nv, C) in enumerate(pairs):
    f1 = sum(poly.values())
    if skip and 3 ** C >= 27 * f1 ** 3 * 3 ** extra:
        nskip += 1
        continue
    fams = solve_pair(poly, nv, C, mode, extra)
    for fam in fams:
        st, note = analyse(fam)
        if st == 'UNHANDLED':
            print('UNHANDLED', line, note, fam['info'])
            continue
        if st == 'empty':
            continue
        nfam += 1
        res.append((line, C, fam, st, note))
print('mode', mode, 'extra', extra, 'pairs', len(pairs), 'skipped', nskip, 'nonempty raw families', nfam, 'time %.1f' % (time.time() - t0))
import pickle
pickle.dump([(l, C, {k: v for k, v in fam.items()}, st, note) for l, C, fam, st, note in res], open('res_%s_%d.pkl' % (mode, extra), 'wb'))
for line, C, fam, st, note in res:
    print(line, '| J', fam['J'], '| e', fam['e'], '| p', fam['p'], '| q', fam['q'], '| eqs', fam['eqs'], '| slack', fam['slack'], '|', st, note, '|', fam['info'][0], fam['info'][1], fam['info'][2], fam['info'][3])

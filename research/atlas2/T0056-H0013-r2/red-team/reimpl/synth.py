import itertools
from clusolve import solve_pair, analyse, ev
from verify_helpers import pattern, fval
tests = [({3:1, 1:1, 0:11}, 2, 0), ({3:3, 1:3, 0:33}, 2, 0), ({7:1, 3:1, 0:11}, 3, 0),
         ({7:9, 6:9, 0:99}, 3, 0), ({7:1, 5:1, 4:2, 0:11}, 3, 0), ({1:4, 0:11}, 1, 0),
         ({7:4, 6:1, 4:1, 0:1}, 3, 5), ({3:1, 2:1, 1:1, 0:11}, 2, 0)]
for poly, nv, C in tests:
    for mode in ('a', 'lead'):
        fams = solve_pair(poly, nv, C, mode, extra=100)
        pts = set()
        B = 12 if nv == 3 else 25
        for fam in fams:
            st, note = analyse(fam)
            assert st != 'UNHANDLED', note
            if st == 'empty': continue
            for t in itertools.product(range(B + 2), repeat=fam['r']):
                if any(ev(a, t) != 0 for a in fam['eqs']) or any(ev(a, t) < 0 for a in fam['ineqs']): continue
                e = tuple(ev(x, t) for x in fam['e'])
                if max(e + (0,)) <= B: pts.add(e)
        brute = set()
        for e in itertools.product(range(B + 1), repeat=nv):
            pt = pattern(fval(poly, e))
            if pt and ((pt[0] == 0) == (mode == 'a')) and C + 3*sum(e) <= 3*(pt[0]+pt[1]+pt[2]) + 103:
                brute.add(e)
        print(poly, mode, 'brute', len(brute), 'fam', len(pts), 'equal' if brute == pts else 'DIFF', len(fams))

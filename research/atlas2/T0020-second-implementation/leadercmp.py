"""Compare the leaders below 4e9 efficiently represented by two coverings with the exact
set L_k of leaders with delta < k alpha."""
import sys, pickle, json, time
import ldp, altfmt, validate
from ldp import cost
K = int(sys.argv[3])
mine = pickle.load(open(sys.argv[1], 'rb'))[K]
theirs = altfmt.load(sys.argv[2])
lev = validate.load_leaders('leaders40.bin')
L = {N for N, l in lev.items() if l <= K}
def rep_by_pair(S):
    out = {}
    for f, C in S.items():
        for v, e in validate.enum(f, ldp.LIMIT):
            if cost(v) == C + 3 * e:
                out.setdefault(v, []).append(f)
    return out
t = time.time()
rm = rep_by_pair(mine); rt = rep_by_pair(theirs)
print('rep mine', len(rm), 'rep theirs', len(rt), round(time.time() - t, 1))
lm = {N for N in rm if N in L}; lt = {N for N in rt if N in L}
print('L_%d' % K, len(L), 'mine covers', len(lm), 'theirs covers', len(lt),
      'mine-missing', len(L - lm), 'theirs-missing', len(L - lt))
print('represented outside A_K: mine', sum(1 for N in rm if validate.level(N, cost(N)) > K),
      'theirs', sum(1 for N in rt if validate.level(N, cost(N)) > K))
print('non-leaders represented: mine', sum(1 for N in rm if N not in L and ldp.is_leader_num(N) is False),
      'theirs', sum(1 for N in rt if N not in L and ldp.is_leader_num(N) is False))
# pairs of mine not polynomially covered by theirs: what do they represent below 4e9?
nc = [r for r in map(json.loads, open('cmp_mine_by_theirs.jsonl')) if r[2] is None]
ncset = {r[0] for r in nc}
ncpairs = [(f, C) for f, C in mine.items() if ldp.to_str(f) in ncset]
uniq = 0; leaders_from_nc = set(); vac = 0
for f, C in ncpairs:
    reps = [v for v, e in validate.enum(f, ldp.LIMIT) if cost(v) == C + 3 * e]
    if not reps: vac += 1
    leaders_from_nc |= {v for v in reps if v in L}
print('my pairs not poly-covered by theirs:', len(ncpairs), ' representing nothing efficiently <4e9:', vac,
      ' leaders (delta<K a) they represent:', len(leaders_from_nc), ' of which not covered by theirs:', len(leaders_from_nc - lt))
from collections import Counter
print('degree distribution of those pairs', Counter(ldp.deg(f) for f, C in ncpairs))

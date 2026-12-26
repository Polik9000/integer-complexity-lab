import os, sys, pickle, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'T0015-alg8-certificate'))
sys.dont_write_bytecode = True
from ldp import parse_line   # strict recursive-descent parser (no eval)
from cover import canon, tensor, addvar, scale, d0

def tree_poly(t):
    """my own expansion: (K, ((sub,c),...)) = K * prod (sub (x) x_new + c)"""
    K, ch = t
    f = (0, (K,))
    for sub, c in ch:
        f = tensor(f, addvar(tree_poly(sub), c))
    return f

for k in (2, 3, 4):
    mine = pickle.load(open('S%d_litcut.pkl' % k, 'rb'))
    repo = {}
    dup = 0
    for line in open('repo_S%d.txt' % k):
        if ' : ' not in line: continue
        t, C = parse_line(line.strip())
        key = canon(tree_poly(t))
        if key in repo:
            dup += 1
            repo[key] = min(repo[key], C)
        else:
            repo[key] = C
    only_m = [kk for kk in mine if kk not in repo]
    only_r = [kk for kk in repo if kk not in mine]
    cdiff = [kk for kk in mine if kk in repo and mine[kk] != repo[kk]]
    print('k=%d mine %d repo %d (dup canon in repo file: %d) only-mine %d only-repo %d C-diff %d' % (k, len(mine), len(repo), dup, len(only_m), len(only_r), len(cdiff)))
    for kk in (only_m[:3] + only_r[:3] + cdiff[:3]):
        print('   ', kk, mine.get(kk), repo.get(kk))

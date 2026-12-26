# Random low-defect polynomials per Altman Def 4.1; check accessibility (M1) and Prop 4.2.
import random
from collections import defaultdict
def const(k): return ({frozenset():k}, 0)
def tensor(p, q):
    (f, nf), (g, ng) = p, q
    h = defaultdict(int)
    for S, c in f.items():
        for T, d in g.items():
            h[S | frozenset(x+nf for x in T)] += c*d
    return (dict(h), nf+ng)
def addvar(p, c):
    f, nf = p
    h = {S | {nf}: v for S, v in f.items()}
    h[frozenset()] = h.get(frozenset(), 0) + c
    return (h, nf+1)
def rand(depth):
    if depth == 0 or random.random() < 0.2: return const(random.randint(1, 30))
    if random.random() < 0.5: return tensor(rand(depth-1), rand(depth-1))
    return addvar(rand(depth-1), random.randint(1, 30))
def accessible(f):
    M = {S for S, c in f.items() if c > 0}
    if frozenset() not in M: return False
    return all(any((S - {v}) in M for v in S) for S in M if S)
bad = 0
for _ in range(20000):
    f, n = rand(random.randint(1, 6))
    assert all(c > 0 for c in f.values())
    assert frozenset(range(n)) in f and frozenset() in f
    if not accessible(f): bad += 1
print("non-accessible:", bad)

"""Randomised check of normalise (R1,R2,R3,R4,R5) + truncate (T) from build.py:
for random valid pairs (t,C) and random level k, every leader N < X with delta(N) < k*alpha that (t,C)
efficiently 3-represents must be efficiently 3-represented by some output pair."""
import sys, random, itertools
sys.path.insert(0, 'research-loop/research/atlas2/T0015-alg8-certificate')
from build import Builder
from ldp import Table, t_cost
from cov import expand

tab = Table()
X = 10 ** 7

def leader(n):
    return n % 3 or tab(n) < tab(n // 3) + 3

def lt_kalpha(c, n, k):
    return 3 ** c * 2 ** (3 * k) < n ** 3 * 3 ** (2 * k)

def effs(t, C, k):
    poly, nv = expand(t)
    out = set()
    def val(e):
        s = 0
        for m, v in poly.items():
            for i in range(nv):
                if m >> i & 1:
                    v *= 3 ** e[i]
            s += v
        return s
    def rec(i, e):
        if i == nv:
            N = val(e)
            if N < X and tab(N) == C + 3 * sum(e) and leader(N) and lt_kalpha(tab(N), N, k):
                out.add(N)
            return
        m = 0
        while True:
            e2 = e + [m] + [0] * (nv - i - 1)
            if val(e2) >= X:
                break
            rec(i + 1, e + [m])
            m += 1
    rec(0, [])
    return out

def rtree(depth, budget):
    K = random.choice([1, 1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 16, 19])
    ch = []
    if depth > 0:
        for _ in range(random.choice([0, 1, 1, 2, 3])):
            if budget[0] <= 0:
                break
            budget[0] -= 1
            ch.append((rtree(depth - 1, budget), random.choice([1, 1, 1, 2, 3, 4, 5, 6, 8, 9, 12])))
    if not ch and K == 1 and random.random() < 0.5:
        K = random.choice([2, 3, 4, 6])
    return (K, tuple(sorted(ch)))

class Fake: pass
b = Builder.__new__(Builder)
b.tab = tab; b.cx = tab.get; b.leafrule = True; b.stats = {}; b._ub = {}
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
ntest = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
bad = 0; nonempty = 0; changed = 0
for it in range(ntest):
    t = rtree(3, [4])
    C = t_cost(t, tab.get) + random.choice([0, 0, 0, 0, 1, 3])
    k = random.randint(2, 30)
    before = effs(t, C, k)
    if before:
        nonempty += 1
    r = b.normalise(t, C, k)
    outs = []
    if r is not None:
        for (tp, Cp) in b.truncate(r[0], r[1], k, {}):
            r2 = b.normalise(tp, Cp, k)
            if r2 is not None:
                outs.append(r2)
    after = set()
    for (tp, Cp) in outs:
        after |= effs(tp, Cp, k)
    if r is not None and r != (t, C):
        changed += 1
    if not before <= after:
        bad += 1
        print('LOSS', t, C, k, sorted(before - after)[:5], r, outs[:5])
print('tests', ntest, 'nonempty', nonempty, 'modified', changed, 'losses', bad)

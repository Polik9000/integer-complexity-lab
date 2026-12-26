"""Fuzz the discard tests with random valid low-defect pairs (C = t_cost with exact table labels, and C = t_cost+1..2):
every discarded region is spot-checked against the exact table (instr.spot_region)."""
import sys, random, math
sys.path.insert(0, 'scratch/redteam/K/code')
import instr
from ldp import t_const, t_mul, t_lin, t_cost, fmt, t_degree
TAB = instr.TAB
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
LABELS = [1, 1, 1, 2, 2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 24, 27, 32, 36, 46, 64, 81, 107, 162, 243]
def rnd_tree(deg):
    if deg == 0: return t_const(random.choice(LABELS))
    if deg >= 2 and random.random() < 0.4:
        a = random.randint(1, deg - 1)
        t1 = t_lin(rnd_tree(a - 1), random.choice([1, 1, 1, 2, 3, 4, 6, 9]))
        t2 = rnd_tree(deg - a)
        if not t2[1]: t2 = t_lin(t2, random.choice([1, 2, 3])) if deg - a >= 1 else t2
        return t_mul(t1, t2) if t_degree(t_mul(t1, t2)) == deg else t1
    t = t_lin(rnd_tree(deg - 1), random.choice([1, 1, 1, 2, 3, 4, 6, 9, 27]))
    if random.random() < 0.5: t = t_mul(t_const(random.choice([2, 3, 3, 4, 6, 9, 27, 5, 8])), t)
    return t
nreg = 0
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3000):
    deg = random.choice([0, 1, 1, 2, 2, 3])
    t = rnd_tree(deg)
    tc = t_cost(t, lambda n: TAB[n] if n < len(TAB) else None)
    if tc is None: continue
    C = tc + random.choice([0, 0, 0, 1, 2])
    d = t_degree(t)
    for E in (2, 4):
        if d * math.log(E + 2) > 16: break
        instr.pair_check(t, C, E)
print('fuzz stats', dict(instr.stats))
print('bad', len(instr.bad))
for b in instr.bad[:20]: print(b)

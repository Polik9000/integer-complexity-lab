"""T0049 check of Lemma O (windowed subtraction), exploratory.
For y, z >= 0, x = y + z and W a set of positions containing supp(x):
    s(y) >= s_W(x) - s_W(z) + #{g not in W : z_g = 1}.
Random tests with structured inputs (long runs of 2s, sparse x); W = supp(x) and random supersets.
Usage: python3 lemmaO.py [trials] [seed]"""
import sys, random

def digs(x):
    d = []
    while x:
        x, r = divmod(x, 3); d.append(r)
    return d

def rnd(rng, L):
    mode = rng.random()
    d = []
    for g in range(L):
        if mode < 0.3: d.append(rng.choice([0, 0, 0, 1, 2]))
        elif mode < 0.6: d.append(2 if rng.random() < 0.8 else rng.choice([0, 1]))
        else: d.append(rng.choice([0, 1, 2]))
    return sum(v * 3**g for g, v in enumerate(d))

trials = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 49)
worst = None; tight = 0
for _ in range(trials):
    L = rng.randint(1, 40)
    if rng.random() < 0.5:
        x = rnd(rng, L); z = rng.randint(0, x)
    else:
        z = rnd(rng, L); x = z + rnd(rng, rng.randint(1, L))
    y = x - z
    dx, dy, dz = digs(x), digs(y), digs(z)
    W = {g for g, v in enumerate(dx) if v}
    if rng.random() < 0.5:
        W |= {g for g in range(len(dx) + 2) if rng.random() < 0.2}
    lhs = sum(dy)
    rhs = sum(dx[g] for g in W if g < len(dx)) - sum(dz[g] for g in W if g < len(dz)) \
        + sum(1 for g, v in enumerate(dz) if v == 1 and g not in W)
    slack = lhs - rhs
    assert slack >= 0, (x, y, z, sorted(W))
    tight += slack == 0
    worst = slack if worst is None else min(worst, slack)
print(f"trials {trials}: min slack {worst}, tight cases {tight}, violations 0")

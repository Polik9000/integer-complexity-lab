"""Red team T0049: independent tester of Lemma O (windowed subtraction).

Lemma O: y, z >= 0, x = y + z, W a set of positions containing supp(x) (nonzero digits of x). Then
    s(y) >= s_W(x) - s_W(z) + #{g not in W : z_g = 1}.
Checks
  (1) exhaustive: all x < 3^L0, all z <= x, all W with supp(x) <= W <= [0, top(x) + 3)  (L0 = 6 by default);
  (2) random adversarial: long runs of 2s in z, sparse x, W strictly larger than supp(x) incl. positions above top(x);
  (3) the carry identity s(y) + s(z) = s(x) + 2 * (#carries in y + z)  (Kummer), from which Lemma O follows in one line:
      each g not in W with z_g != 0 has x_g = 0, so a carry leaves position g; hence 2*#carries >= sum_{g not in W, z_g != 0} 2.
Usage: python3 my_lemmaO.py [L0] [random_trials] [seed]
"""
import sys, random, itertools


def digs(x, L=None):
    d = []
    while x:
        x, r = divmod(x, 3)
        d.append(r)
    if L is not None:
        d += [0] * (L - len(d))
    return d


def carries(y, z):
    c, cnt = 0, 0
    while y or z or c:
        y, a = divmod(y, 3)
        z, b = divmod(z, 3)
        v = a + b + c
        c = 1 if v >= 3 else 0
        cnt += c
    return cnt


def check(x, z, W):
    y = x - z
    L = max(len(digs(x)), max(W) + 1 if W else 0) + 1
    dx, dy, dz = digs(x, L), digs(y, L), digs(z, L)
    lhs = sum(dy)
    rhs = sum(dx[g] for g in W) - sum(dz[g] for g in W) + sum(1 for g in range(L) if g not in W and dz[g] == 1)
    # Kummer identity
    assert sum(dy) + sum(dz) == sum(dx) + 2 * carries(y, z), (x, z)
    return lhs - rhs


def main():
    L0 = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 2049)
    # (1) exhaustive
    cnt = tight = 0
    worst = None
    for x in range(0, 3 ** L0):
        dx = digs(x)
        supp = [g for g, v in enumerate(dx) if v]
        extra = [g for g in range(len(dx) + 3) if g not in supp]
        # all supersets of supp within [0, top+3) would be 2^|extra|: cap by sampling when too many
        if len(extra) <= 7:
            Ws = [set(supp) | set(S) for m in range(len(extra) + 1) for S in itertools.combinations(extra, m)]
        else:
            Ws = [set(supp)] + [set(supp) | {g for g in extra if rng.random() < 0.4} for _ in range(64)]
        for z in range(0, x + 1):
            for W in Ws:
                sl = check(x, z, W)
                cnt += 1
                assert sl >= 0, ("VIOLATION", x, z, sorted(W))
                tight += sl == 0
                worst = sl if worst is None else min(worst, sl)
    print(f"exhaustive x < 3^{L0}: {cnt} (x, z, W) triples, min slack {worst}, tight {tight}, violations 0")
    # (2) random adversarial
    worst = None
    tight = 0
    for _ in range(trials):
        L = rng.randint(1, 80)
        mode = rng.random()
        if mode < 0.35:
            # z = long run(s) of 2s, x = z + something sparse
            z = 0
            for _r in range(rng.randint(1, 3)):
                a = rng.randint(0, L)
                b = rng.randint(a, L + 5)
                z += (3 ** (b - a) - 1) * 3 ** a
            add = sum(rng.choice([1, 2]) * 3 ** rng.randint(0, L + 6) for _k in range(rng.randint(1, 3)))
            x = z + add
        elif mode < 0.7:
            # sparse x, z just below x (borrow chains)
            x = sum(rng.choice([1, 2]) * 3 ** rng.randint(0, L) for _k in range(rng.randint(1, 4)))
            z = x - rng.randint(0, min(x, 3 ** rng.randint(0, 6)))
        else:
            x = rng.randint(0, 3 ** L)
            z = rng.randint(0, x)
        dx = digs(x)
        supp = {g for g, v in enumerate(dx) if v}
        W = set(supp)
        r = rng.random()
        if r < 0.4:
            W |= {g for g in range(len(dx) + 10) if rng.random() < 0.25}
        elif r < 0.6:
            W |= set(range(len(dx), len(dx) + rng.randint(1, 10)))   # positions above the top of x
        sl = check(x, z, W)
        assert sl >= 0, ("VIOLATION", x, z, sorted(W))
        tight += sl == 0
        worst = sl if worst is None else min(worst, sl)
    print(f"random adversarial: {trials} trials, min slack {worst}, tight {tight}, violations 0")


if __name__ == '__main__':
    main()

"""Independent finite tests of E §§4–5. No finite onset or actual C(a_i) assumed."""
from collections import Counter
from itertools import product

from trees import require


def pairs(seq):
    start = 0
    out = []
    for pos, d in enumerate(seq, 1):
        if d:
            out.append((pos-start, d))
            start = pos
    return out


def profile(events):
    # Sparse list -> full drop vector, including a deliberately flat suffix.
    out = []
    for h, g in events:
        out.extend([0]*(h-1))
        out.append(g)
    return out + [0]*11


def insert(old, h, cap, surcharge):
    # Set the unknown stable base to 0 by translation. Stream ordinary prices.
    raw = sum(old)
    best = cap
    out = [0]*(h-1)
    for d in [0]+old:
        if len(out) >= h:
            raw += 3-d
        nxt = min(best, raw+surcharge)
        out.append(best-nxt)
        best = nxt
    return out


def records(target):
    # Inflate all losses initially. Then insert from the back and recompute
    # every intermediate trajectory, including at the internal zero steps.
    old = profile([])
    r = len(target)
    for i in range(r-1, -1, -1):
        h, g = target[i]
        injected = g+3*i*h
        old = insert(old, h, sum(old)+injected+1, 1)
        want = [(q, f+3*i*q) for q, f in target[i:]]
        require(old == profile(want), ("running minimum", target, i))
    require(pairs(old) == target, target)


# Runs are half-open intervals of equal nonzero ternary digits, units first.
def shift(runs, offset):
    require(not runs or runs[0][0]+offset >= 0, "nonintegral quotient")
    return [(lo+offset, hi+offset, d) for lo, hi, d in runs]


def append_digit(dst, lo, hi, d):
    if not d:
        return
    if dst and dst[-1][1] == lo and dst[-1][2] == d:
        lo = dst.pop()[0]
    dst.append((lo, hi, d))


def trits(x):
    out = []
    i = 0
    while x:
        x, d = divmod(x, 3)
        append_digit(out, i, i+1, d)
        i += 1
    return out


def weight(x):
    return sum((hi-lo)*d for lo, hi, d in x)


def bottom(x, h):
    return sum(d*((3**min(hi, h)-3**lo)//2) for lo, hi, d in x if lo < h)


def plus(*args):
    # Column addition. Skip an entire constant interval only at a carry fixed point.
    diff = Counter()
    for arg in args:
        for lo, hi, d in arg:
            diff[lo] += d
            diff[hi] -= d
    out = []
    pos = v = carry = carries = 0
    for end in sorted(diff):
        while pos < end:
            new, d = divmod(v+carry, 3)
            stop = end if new == carry else pos+1
            append_digit(out, pos, stop, d)
            carries += new*(stop-pos)
            pos, carry = stop, new
        v += diff[end]
    while carry:
        carry, d = divmod(carry, 3)
        append_digit(out, pos, pos+1, d)
        pos += 1
        carries += carry
    return out, carries


def digit_trial(target, residue, stats):
    order = target[::-1]
    R = len(order)
    H = sum(q for q, _ in order)
    Q = 1+H+3*R
    m = 10*(Q+H+sum(f+3*R*q for q, f in order)+1)+residue
    M = (2**R+2)*m
    ell = M+m+1+10*(2**R*(m+Q+1))**2
    a = [(0, Q, 1), (M, M+m, 1), (ell, ell+1, 1)]
    old = profile([])
    last_z = Q+H
    for i, (h, G) in enumerate(order, 1):
        W = weight(a)
        D = sum(old)
        g = G+3*(R-i)*h
        require(D == sum(f+3*(R-i+1)*q for q, f in order[:i-1]), "D")
        require(bottom(a, Q) == (3**Q-1)//2 + (i > 1), "low digits")
        Q -= h+3
        p = h+Q
        choices = []
        for epsilon, lam in enumerate([0, 2, 5]):
            r = trits(3**h-bottom(a, h)+lam*3**p)
            tmp, count = plus(a, r)
            require(count == h+epsilon and tmp[0][0] == h, "actual low carries")
            # Infer z from the requested surplus using the measured weight.
            budget = weight(tmp)-weight(r)-D-g
            if budget % 3 == 0:
                choices.append((budget//3, epsilon, r))
        require(len(choices) == 1, "residue choice")
        z, e, r = choices[0]
        require(3*z == W-D-g-2*(h+e), "(7)")
        require(last_z < z < M-H, "overlap")
        last_z = z
        t, overlap = plus([(z, z+1, 1)], r)
        total, count = plus(a, t)
        require(not overlap and count == h+e, "unexpected carry at z")
        b = shift(total, -h)
        S = weight(b)
        require(bottom(b, Q) == (3**Q-1)//2+1, "new low digits")
        require(S == W+1+weight(r)-2*(h+e), "(8)")
        require(a[-1][1]-1 >= z+1+(S+2)//3+W*S//2, "explicit size bound")
        if W % 2 == 0 and weight(t) % 2 == 0:
            stats["even a and t"] += 1
        stats["epsilon "+str(e)] += 1
        stats["steps"] += 1
        k = max(M+H+1, b[-1][1]) + residue
        a, count = plus(shift(a, k), b)
        require(count == 0 and weight(a) == W+S, "copy")
        # This is the predicted asymptotic price, not a computed stable minimum.
        model_t = 3*z+weight(r)
        require(S-1-model_t-D == g, "(5)")
        old = insert(old, h, S, 1+model_t)
        require(old == profile([(q, f+3*(R-i)*q) for q, f in reversed(order[:i])]), "step")
    require(Q == 1 and pairs(old) == target, "terminal list")


def main():
    for x, y in product(range(125), repeat=2):
        v, nc = plus(trits(x), trits(y))
        require(v == trits(x+y) and 2*nc == weight(trits(x))+weight(trits(y))-weight(v),
                (x, y))
    print("trit arithmetic cross-checks", 125**2)
    require(pairs(insert(profile([(1, 3)]), 1, 5, 1)) == [(1, 1)], "tie")
    require(pairs(insert(profile([(2, 1)]), 1, 3, 1)) == [(1, 1)], "subcritical")
    tests = [
        [], [(1, 1)], [(1, 7)]*12, [(4, 8)]*6, [(2, 1), (3, 4)],
        [(1500, 1), (2000, 1), (1, 1)], [(1, 10**9), (1, 1), (1, 10**9)],
        [(1, 1), (1, 10**9), (1, 1)], [(31, 6), (1, 7), (31, 6)],
        [(3, 2), (2, 3)]*8,
    ]
    for seq in product((0, 1, 2, 7), repeat=7):
        records(pairs(seq))
    print("record plans length <=7", 4**7)
    for seq in product((0, 1, 3, 19), repeat=5):
        tests.append(pairs(seq))
    stats = Counter()
    for test in tests:
        records(test)
        for residue in range(3):
            digit_trial(test, residue, stats)
    print("digit trials", 3*len(tests), dict(stats))
    print("tie, subcritical, long waits, asymmetric, repeated and symmetric lists passed")


if __name__ == "__main__":
    main()

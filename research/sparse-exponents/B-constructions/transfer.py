"""Finite witness propagation from 18-bit prefixes. No sampling or new S_r scan."""
from collections import Counter
from fractions import Fraction
import json

from construct import anchors, binary, require, solver

WIDTH, DEPTH, STEPS, SCALE = 18, 8, 120, 2_000_000


def initial(best, depth):
    """State is (residue mod 3**j, gap vector of length j)."""
    states = Counter()
    for n in range(1 << (WIDTH-1), 1 << WIDTH):
        if best(n).excess < binary(n):
            continue
        require(best(n).excess == binary(n), n)
        gaps = []
        q = n
        for _ in range(depth):
            u, t = divmod(q, 3)
            gaps.append(best(u).excess + 2 + t - best(q).excess)
            q = u
        require(min(gaps) >= 0, (n, gaps))
        states[n % 3**depth, tuple(gaps)] += 1 << (WIDTH - n.bit_count())
    return states


def advance(residue, gaps, bit):
    """Try both a binary extension and the newly available triple at each level."""
    r, x = residue, bit
    new = []
    for gap in gaps:
        r, t = divmod(r, 3)
        x = (2*t+x) // 3
        new.append(gap + t - 2*x)
    saving = 0
    for i in reversed(range(len(new))):
        diff = new[i] - saving
        saving = max(0, -diff)
        new[i] = max(0, diff)
    if saving > 0:
        return None  # strict witness at the top
    return (2*residue+bit) % (3**len(gaps)), tuple(new)


def shorten(states, denom, depth, scale):
    """Forget only a deepest alternative. Transfer all its mass, never erase a prefix."""
    pools = [Counter() for _ in range(depth+1)]
    for key, weight in states.items():
        pools[len(key[1])][key] = weight
    out = {}
    for j in range(depth, 0, -1):
        for (res, gaps), weight in pools[j].items():
            if j > 1 and weight*scale < denom:
                pools[j-1][res % 3**(j-1), gaps[:-1]] += weight
            else:
                out[res, gaps] = weight
    require(sum(out.values()) == sum(states.values()), "lost weight in projection")
    return out


def harmonic(states, denom):
    """Survival if from now on we only use the first gap, for arbitrarily many bits."""
    by_gap = Counter()
    for (_, gaps), weight in states.items():
        by_gap[gaps[0]] += weight
    return sum(Fraction(w, denom)*(1 - Fraction(1, 2**(e+1))) for e, w in by_gap.items())


def bridge_ratio(r, a):
    """Largest ratio of slice probability to product probability for a prefix of 3a bits."""
    ratio = Fraction(1)
    for x in range(r-a+1, r+1):
        ratio *= Fraction(9*x*(2*x-1), 2*(3*x-1)*(3*x-2))
    return ratio


def propagate(states, depth, steps, scale):
    denom = 3**(WIDTH-1)
    log = []
    peak = 0
    for t in range(steps+1):
        states = shorten(states, denom, depth, scale)
        peak = max(peak, len(states))
        if t % 10 == 0 or t == steps:
            log.append(dict(step=t, states=len(states), remaining=sum(states.values()),
                            denominator=denom, harmonic=str(harmonic(states, denom))))
        if t == steps:
            return log, peak
        nxt = Counter()
        eliminated = 0
        for (res, gaps), weight in states.items():
            for bit in (0, 1):
                key = advance(res, gaps, bit)
                w = weight * (2-bit)
                if key is None:
                    eliminated += w
                else:
                    nxt[key] += w
        require(sum(nxt.values()) + eliminated == 3*sum(states.values()), ("step", t))
        states = nxt
        denom *= 3


def main():
    raw, seeded = solver({}), solver(anchors())
    start = initial(seeded, DEPTH)
    first = {}
    for label, fn in (("primary", raw), ("archived", seeded)):
        s = initial(fn, 1)
        weights = Counter()
        for (_, (e,)), w in s.items():
            weights[e] += w
        first[label] = dict(by_gap=weights, one_gap_limit=str(harmonic(s, 3**(WIDTH-1))))
        fn.cache_clear()
    log, peak = propagate(start, DEPTH, STEPS, SCALE)
    a, rem = divmod(WIDTH+STEPS, 3)
    require(rem == 0, a)
    p = Fraction(log[-1]["remaining"], log[-1]["denominator"])
    ratio = bridge_ratio(1000, a)
    require(p < Fraction(39, 1000) and p*ratio < Fraction(1, 25), "bound")
    return dict(width=WIDTH, depth=DEPTH, steps=STEPS, scale=SCALE, one_level=first,
                peak_after_projection=peak, trace=log, product_mass=str(p),
                ratio_at_1000=str(ratio), bound_at_1000=str(p*ratio))


if __name__ == "__main__":
    print(json.dumps(main(), indent=2, sort_keys=True))

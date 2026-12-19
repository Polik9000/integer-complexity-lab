"""D2. Reconstruct A at 5209806 without any imports or inputs from A.

Run with Python 3.10+ and the standard library. Optional --write DIR
materializes test CSVs for checking the behavior of A's own validators.
"""

import argparse
from collections import Counter
import hashlib
from pathlib import Path
import resource
import time

M = 20160
COST = {2: 1, 3: 2, 5: 3, 7: 4}
CSV_SHA = "e3e8e0d67356f1aacda1e4719d6e2b322ce439df897ea4279b02f2a7f4d29caa"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def reconstruct():
    # Build edges backwards. Each quotient y and remainder r has
    # a unique predecessor (p*y+r) mod M, even across a wrap.
    edges = {}
    for p in COST:
        groups = [[] for _ in range(M)]
        for y in range(M):
            for r in range(p):
                groups[(p*y+r) % M].append(y)
        require(all(len(row) == p for row in groups), "degree")
        edges[p] = groups
    unit = {p: 10000*a - ((p**13300).bit_length()-1) for p, a in COST.items()}
    h = [0]*M
    for t in range(30):
        pairs = [min((unit[p] + 10000*(x % p) +
                      sum(h[y] for y in edges[p][x])//p, p) for p in COST)
                 for x in range(M)]
        if t < 29:
            h = [v for v, _ in pairs]
    return h, [p for _, p in pairs]


def encode(h, actions):
    return "".join("%d,%d\n" % item for item in zip(h, actions)).encode("ascii")


def verify(h, actions, *, check_span=True):
    require(len(h) == len(actions) == M, "length")
    require(all(type(z) is int for z in h), "potential")
    require(all(type(p) is int and p in COST for p in actions), "actions")
    if check_span:
        require(max(h)-min(h) < 80000, "span")
    logs = {p: (p**13300).bit_length()-1 for p in COST}
    require(list(logs.values()) == [13300, 21080, 30881, 37337], "logs")
    limits = {p: (p**(13290*p)).bit_length()-1 for p in COST}
    peak, gap = [], []
    indegree = [0]*M
    for x, p in enumerate(actions):
        ys = [n//p for n in range(x, M*p, M)]
        for y in ys:
            indegree[y] += 1
        val = sum(h[y]-h[x] for y in ys) + p*10000*(COST[p]+x % p)
        num = val - p*logs[p]
        require(num <= -31*p, ("BLOCK (2)", x))
        peak.append(num*(210//p))
        gap.append(limits[p]-val-p)
        require(gap[-1] >= 0, ("direct", x))
    return max(peak), peak.index(max(peak)), min(gap), gap.index(min(gap)), indegree


def stopped(actions):
    # A finite coupling check. All possible paths have positive mass.
    # Check every observed fiber AND that the predicted masses sum to 210.
    lengths = Counter()
    histories = 0
    for x in (0, 1, 105, 110, 210, 637, 10146, 16667, M-1):
        pool = Counter()
        for z in range(210):
            n, left, path = x + M*z, 210, ()
            while left % (p := actions[n % M]) == 0:
                left //= p
                n //= p
                path += (n % M,)
            pool[path] += 1
            lengths[len(path)] += 1
        histories += len(pool)
        for path, number in pool.items():
            state, expected = x, 210
            for y in path:
                p = actions[state]
                require(expected % p == 0 and
                        (p*y+state%p) % M == state, "history")
                expected //= p
                state = y
            require(number == expected and expected % actions[state] != 0, "fiber")
        require(sum(pool.values()) == 210, "mass")
    require(histories == 669 and lengths == {1: 765, 2: 327, 3: 193, 4: 605}, "paths")
    print("histories", histories, sorted(lengths.items()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", type=Path)
    opt = parser.parse_args()
    h, actions = reconstruct()
    raw = encode(h, actions)
    require(hashlib.sha256(raw).hexdigest() == CSV_SHA and len(raw) == 153704, "CSV")
    require((min(h), max(h)) == (-28668, 45987), "extremes")
    require(Counter(actions) == {2: 15498, 3: 2875, 5: 1317, 7: 470}, "counts")
    hi, arg, lo, first, indegree = verify(h, actions)
    require((hi, arg, lo, first) == (-6615, 10146, 24, 16667), "residuals")
    print("CSV", len(raw), CSV_SHA)
    print("potential", min(h), max(h), "counts", sorted(Counter(actions).items()))
    print("maximum, state, direct gap, state", hi, arg, lo, first)
    stopped(actions)
    u = 10**9*(1+30*7**15)
    # Prove the quantitative bound without truncating its last term.
    require(10000*((8+10*(4*u**2+14))*u+40*(2*u**3+4*u**2+14)*(1+30*7**15))
            < u**4, "BLOCK exact")
    print("u", u)
    tests = [([0]*M, actions), (h[:-1], actions[:-1]), (h, [1]+actions[1:]),
             ([h[0]-10**6]+h[1:], actions)]
    # An unvisited state can have an arbitrarily high potential without
    # invalidating the local inequalities. The telescoping error changes.
    x = indegree.index(0)
    wide = h.copy()
    wide[x] += 10**6
    require(x == 23 and h[x] == 2808 and actions[x] == 2, "wide mutation")
    verify(wide, actions, check_span=False)
    tests.append((wide, actions))
    for hh, aa in tests:
        try:
            verify(hh, aa)
        except ValueError as exc:
            print("rejected", exc)
        else:
            raise ValueError("missed negative control")
    print("zero indegree", indegree.count(0), "first", x, "wide span", max(wide)-min(wide))
    if opt.write:
        opt.write.mkdir(parents=True, exist_ok=True)
        for name, vec in (("canonical", h), ("wide", wide)):
            with (opt.write / (name+".csv")).open("xb") as file:
                file.write(encode(vec, actions))


if __name__ == "__main__":
    start, cpu = time.monotonic(), time.process_time()
    main()
    print("wall_s %.4f cpu_s %.4f maxrss_Linux_KiB %d" %
          (time.monotonic()-start, time.process_time()-cpu,
           resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))

"""Small self-contained replay of the finite premise of the main proof.

Rebuild A's witness, check D2's rate directly, and compare the two boundary
layers using B's reported remaining mass. Rebuilding the latter mass itself
is a separate step (REPRODUCE.md). Linux, CPython 3.10+, standard library.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import comb
import resource
import time

M = 2**6 * 3**2 * 5 * 7
S = 10000
COST = {2: 1, 3: 2, 5: 3, 7: 4}
CSV = "e3e8e0d67356f1aacda1e4719d6e2b322ce439df897ea4279b02f2a7f4d29caa"
# B/projection.json, trace at step 120. Reproduced by D2/audit_b.py.
W = 9037492703911616748410162715472499081323823867510512475908358016


def require(ok, label):
    if not ok:
        raise ValueError(label)


def rebuild():
    # The successor mean depends only on floor(x/p). Compute each block once.
    h = [0] * M
    logs = {p: (p**13300).bit_length() - 1 for p in COST}
    for iteration in range(1, 31):
        values = {}
        for p, price in COST.items():
            step = M // p
            means = [sum(h[i::step]) // p for i in range(step)]
            values[p] = [S * (price + x % p) - logs[p] + means[x // p]
                         for x in range(M)]
        if iteration == 30:
            return [(h[x], min(COST, key=lambda p: (values[p][x], p)))
                    for x in range(M)]
        h = list(map(min, zip(*values.values())))
    raise RuntimeError("unreachable")


def block(rows):
    require(len(rows) == M, "length")
    h, actions = zip(*rows)
    require(all(type(v) is int for v in h), "potential")
    require(all(type(p) is int and p in COST for p in actions), "actions")
    require(max(h) - min(h) < 8 * S, "potential span")
    # Avoid real logarithms, even at the improved coefficient 13289/10000.
    direct = {p: (p**(16 * 13289 * p)).bit_length() - 1 for p in COST}
    logs = {p: (p**13300).bit_length() - 1 for p in COST}
    gaps, residuals = [], []
    for x, p in enumerate(actions):
        # Reconstruct the quotient states from each actual dividend x + M*j.
        cost = S * (COST[p] + x % p)
        total = sum(cost + h[(x + M*j) // p] - h[x] for j in range(p))
        residuals.append((210 // p) * (total - p * logs[p]))
        gaps.append(direct[p] - 16 * total - p)
        require(residuals[-1] <= -31 * 210, ("A", x))
        require(gaps[-1] >= 0, ("D2", x))
    digest = sha256("".join(f"{h},{p}\n" for h, p in rows).encode("ascii")).hexdigest()
    require(digest == CSV, "different witness")
    print("sha256", digest)
    print("states", M, "actions", sorted(Counter(actions).items()), "span", max(h)-min(h))
    print("max A", max(residuals), "at", residuals.index(max(residuals)),
          "min D2 gap", min(gaps), "at", gaps.index(min(gaps)))
    c = 1 + 30 * 7**15
    u = 10**9 * c
    t = u**3
    # Multiply the positive error by u before comparing with t/160000.
    error = (8 + 10*(4*u*u + 14))*u + 40*(2*t + 4*u*u + 14)*c
    require(7**16 < 2**45 and 160000*error < t*u, "quota error")
    print("u", u, "quota inequality OK")


def threshold():
    # Cancel 3**137. Maximize over all 138 weights, without the product formula.
    for r in (882, 883):
        den = comb(3*r-1, r-1)
        bounds = [Fraction(W * comb(3*r-138, r-j), den * 2**(138-j))
                  for j in range(1, 139)]
        top = max(bounds)
        require(bounds[45] == top and bounds.count(top) == 1, ("mode", r))
        require((top > Fraction(1, 25) if r == 882 else top < Fraction(1, 25)),
                ("crossing", r))
        print("r", r, "max at weight 46, floor(10^12 * bound)", top * 10**12 // 1)


if __name__ == "__main__":
    start, cpu = time.monotonic(), time.process_time()
    block(rebuild())
    threshold()
    print("wall_s %.4f cpu_s %.4f maxrss_Linux_KiB %d" %
          (time.monotonic()-start, time.process_time()-cpu,
           resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))

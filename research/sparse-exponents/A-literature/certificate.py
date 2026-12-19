"""Generate and independently check an integer potential for the exponent cost.

Requires Python >= 3.10, standard library only.  The CSV is optional.
The checker can also verify a supplied candidate without running the search.
"""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
import resource
import sys
import time

M = 20160  # 2**6 * 3**2 * 5 * 7
SCALE = 10000
NUM = 13300  # SCALE * 1.33
RADICES = (2, 3, 5, 7)
L = {2: 13300, 3: 21080, 5: 30881, 7: 37337}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def generate():
    """30 rounds, with floor division even for negative values."""
    h = [0] * M
    for iteration in range(30):
        new = [None] * M
        action = [None] * M
        for p in RADICES:
            base = p.bit_length() + p.bit_count() - 2
            step = M // p
            for i in range(step):
                cost = SCALE * base - L[p] + sum(h[i::step]) // p
                for d in range(p):
                    x = p * i + d
                    val = cost + SCALE * d
                    if new[x] is None or val < new[x]:
                        new[x], action[x] = val, p
        # The last actions are evaluated at the *previous* potential.
        if iteration == 29:
            return h, action
        h = new
    raise RuntimeError("no potential")


def bytes_of(h, action):
    return "".join(f"{u},{a}\n" for u, a in zip(h, action)).encode("ascii")


def load_csv(path):
    rows = [line.split(",") for line in path.read_text(encoding="ascii").splitlines()]
    require(len(rows) == M and all(len(r) == 2 for r in rows), "malformed certificate")
    return [int(u) for u, _ in rows], [int(a) for _, a in rows]


def check(h, action):
    """No minimization or rounding. Rebuild all successors by actual division."""
    require(len(h) == len(action) == M, "wrong dimensions")
    require(all(type(u) is int for u in h), "nonintegral potential")
    require(all(type(p) is int and p in RADICES for p in action), "bad action")
    # BLOCK (3) uses a telescoping error below 8, invariant under translation.
    require(max(h) - min(h) < 8 * SCALE, "potential span")
    additions = {2: 1, 3: 2, 5: 3, 7: 4}
    for p in RADICES:
        require(M % p == 0 and 2 <= p < 8, "invalid multiplier")
        require(2**L[p] <= p**NUM < 2**(L[p] + 1), f"log bound {p}")
    scaled = []
    for x, p in enumerate(action):
        v = SCALE * (additions[p] + x % p) - L[p] - h[x]
        residual = p * v + sum(h[(x + M * j) // p] for j in range(p))
        require(residual <= -31 * p, f"drift at state {x}")
        scaled.append((210 // p) * residual)
    worst = max(scaled)
    return dict(states=M, actions=dict(sorted(Counter(action).items())),
                h_min=min(h), h_max=max(h), drift_denominator=210 * SCALE,
                max_numerator=worst, first_worst=scaled.index(worst),
                csv_sha256=hashlib.sha256(bytes_of(h, action)).hexdigest())


def controls(h, action):
    # A globally constant potential fails at the state M - 1 for every action.
    # State 23 has no incoming edge in the canonical policy. Raising its
    # potential preserves every local drift inequality but breaks the span.
    wide = list(h)
    wide[23] += 1000000
    mutations = [([0] * M, action), (h, action[:-1]), (h, [1] + action[1:]),
                 ([h[0] - 1000000] + h[1:], action), (wide, action)]
    for bad in mutations:
        try:
            check(*bad)
        except ValueError:
            continue
        raise RuntimeError("invalid input accepted")
    return len(mutations)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--emit", type=Path, help="write h,action rows in order 0 to M-1")
    modes.add_argument("--check", type=Path, help="check an existing CSV only")
    opt = parser.parse_args()
    start, wall = time.process_time(), time.monotonic()
    h, a = load_csv(opt.check) if opt.check else generate()
    report = check(h, a)
    report["rejected_controls"] = controls(h, a)
    if opt.emit:
        opt.emit.write_bytes(bytes_of(h, a))
    report.update(python=sys.version.split()[0], cpu_s=round(time.process_time()-start, 4),
                  wall_s=round(time.monotonic()-wall, 4),
                  maxrss_linux_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

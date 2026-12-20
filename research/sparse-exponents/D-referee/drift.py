"""Finite witness for the drift lemma in BLIND.md. Run with Python 3.10+.

No files, third-party packages, numerical logarithms or random samples are used.
The search is untrusted. Only check() is needed to validate a proposed vector.
"""

from collections import Counter
import json
import resource
import sys
import time

MOD = 2**6 * 3**2 * 5 * 7
SCALE = 10**6
# Each triple gives radix d, additive cost l_d and floor(1000 log2 d).
DATA = ((2, 1, 1000), (3, 2, 1584), (5, 3, 2321), (7, 4, 2807))


def build(rounds=30):
    """Use one rounded value update per round, grouped by the quotient."""
    v = [0] * MOD
    for _ in range(rounds):
        best = [None] * MOD
        for d, cost, ell in DATA:
            stride = MOD // d
            for q in range(stride):
                total = sum(v[q::stride])
                start = SCALE * cost - 1328 * ell + (total + d - 1) // d
                for r in range(d):
                    i = d * q + r
                    candidate = start + SCALE * r
                    if best[i] is None or candidate < best[i]:
                        best[i] = candidate
        v = best
    return v


def check(v):
    """Recompute every one-step inequality from the d actual lifts of s.

    Compare unrounded sums after clearing denominators. Do not rely on the
    optimizer's quotient indexing or on convergence of the iteration.
    """
    if MOD != 20160 or len(v) != MOD or any(type(x) is not int for x in v):
        raise ValueError("invalid vector")
    if max(v) - min(v) >= 8 * SCALE:
        raise ValueError("oscillation")
    if [(d, c) for d, c, _ in DATA] != [(2, 1), (3, 2), (5, 3), (7, 4)]:
        raise ValueError("radices or costs")
    for d, _, ell in DATA:
        if MOD % d or not 2**ell <= d**1000 < 2**(ell + 1):
            raise ValueError(("bad radix or logarithm", d))

    counts = Counter()
    changes = []
    for s, value in enumerate(v):
        candidates = []
        for d, cost, ell in DATA:
            lifts = [s + j * MOD for j in range(d)]
            price = SCALE * (cost + s % d) - 1328 * ell
            # The numerator is d times the scaled expected change.
            num = d * (price - value) + sum(v[(y // d) % MOD] for y in lifts)
            candidates.append((-((-num) // d), d, num))
        ceiling, d, num = min(candidates)  # smallest radix on ties
        if num > -500 * d:
            raise ValueError(("insufficient drift", s, d, num))
        counts[d] += 1
        changes.append(ceiling)
    return {
        "states": len(v), "radix_counts": dict(sorted(counts.items())),
        "potential_range": [min(v), max(v)],
        "rounded_drift_range": [min(changes), max(changes)],
        "worst_state": changes.index(max(changes)),
    }


def main():
    v = build()
    result = check(v)
    # Negative control: no potential correction. A constant vector must fail.
    try:
        check([0] * MOD)
    except ValueError as exc:
        if exc.args[0][0] != "insufficient drift":
            raise
        result["zero_vector_rejected_at"] = exc.args[0][1]
    else:
        raise ValueError("negative control passed")
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    start, cpu = time.perf_counter(), time.process_time()
    main()
    print(f"wall_s={time.perf_counter()-start:.4f} cpu_s={time.process_time()-cpu:.4f}"
          f" maxrss_linux_KiB={resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}",
          file=sys.stderr)

"""Algorithm 7, literal brute force (alg7.solve_brute), shared across many n.

solve_brute(t, C, n) for 3-free n enumerates every exponent tuple e with
f(3^e) <= 3^V n  (V = Lemma 6.1 bound for f; alg7.enum_upto, complete since f
is increasing in every variable) and keeps those whose 3-free part is n,
recording j = v3(f(3^e)).  Lemma 6.1 says v3(f(3^e)) <= V for EVERY e, so a
tuple with 3-free part n always has f(3^e) <= 3^V n.  Hence for a set T of
3-free targets with maximum X, one enumeration of all e with
f(3^e) <= 3^V X, bucketed by 3-free part, returns for every n in T exactly
the solution set solve_brute(t, C, n) returns.  (A tuple with 3-free part n
and f(3^e) > 3^V n would contradict Lemma 6.1; it is detected and raises.)

This is the brute-force side of the bulk runs at high covering levels, where
the per-n brute force costs seconds; the structural side (alg7.solve) is
still run per n and the two solution sets are compared pair by pair.
"""
import multiprocessing as mp

import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T0015-alg8-certificate'))  # T0015 modules
from alg7 import enum_upto, lemma61, split3
from ldp import t_poly


class Lemma61Violation(AssertionError):
    pass


def brute_many(pairs, targets, idx_offset=0):
    """pairs: list of (tree, C); targets: iterable of 3-free n.  Returns
    {n: {pair index: set of (e, j)}} (only nonempty entries), and the number
    of enumerated tuples."""
    T = set(targets)
    assert all(n % 3 for n in T)
    X = max(T)
    res = {}
    count = 0
    for i, (t, C) in enumerate(pairs):
        V = lemma61(t_poly(t)[0].values())
        for val, e in enum_upto(t, 3 ** V * X):
            count += 1
            b, m = split3(val)
            if m in T:
                if b > V:
                    raise Lemma61Violation((t, C, e, val))
                res.setdefault(m, {}).setdefault(i + idx_offset, set()).add((e, b))
    return res, count


_G = {}


def _chunk(args):
    lo, hi = args
    return brute_many(_G['pairs'][lo:hi], _G['targets'], lo)


def brute_many_parallel(pairs, targets, workers=4, chunks=64):
    """Same as brute_many, pairs split over a fork pool."""
    _G['pairs'], _G['targets'] = pairs, list(targets)
    step = max(1, -(-len(pairs) // chunks))
    jobs = [(lo, min(lo + step, len(pairs))) for lo in range(0, len(pairs), step)]
    res, count = {}, 0
    if workers > 1:
        with mp.get_context('fork').Pool(workers) as pool:
            parts = pool.map(_chunk, jobs, chunksize=1)
    else:
        parts = [_chunk(j) for j in jobs]
    for r, c in parts:
        count += c
        for n, d in r.items():
            for i, s in d.items():
                res.setdefault(n, {}).setdefault(i, set()).update(s)
    return res, count

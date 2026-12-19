"""Small independent checks for G's two exclusion criteria."""
import importlib.util
import itertools
from collections import Counter
from pathlib import Path

import pytest

PATH = (Path(__file__).resolve().parents[1] /
        "research/sparse-exponents/G-priority-review/check_priority.py")
SPEC = importlib.util.spec_from_file_location("check_priority", PATH)
g = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(g)


def brute(bases, r):
    # Enumerate permutations directly, without calling the optimal subproblem.
    choices = []
    for order in set(itertools.permutations(bases)):
        total, q = 0, r
        for p in order:
            q, digit = divmod(q, p)
            total += digit
        choices.append((total, order))
    return min(choices)


@pytest.mark.parametrize("p", [2, 3, 5, 7, 11])
def test_strict_rounding(p):
    u = g.upper(p)
    assert 2 ** (3*(u-1)) <= p ** (4*g.SCALE) < 2 ** (3*u)


def test_drift_independent_transition_and_corruption():
    for m in (6, 2310):
        h = g.potential(m)
        for slack, x, p in g.residuals(m, h):
            indices = range(x//p, m, m//p)
            v = g.SCALE * (g.COST[p] + x % p) - g.upper(p)
            assert slack == v + sum(h[y]-h[x] for y in indices)//p > 0
        h[0] += 10**7
        assert min(g.residuals(m, h))[0] < 0


def test_local_relaxation_against_every_order():
    targets = set(g.smooth(216)) - {1}
    assert targets == {2**a * 3**b * 5**c * 7**d
                       for a, b, c, d in itertools.product(range(8), range(5),
                                                          range(4), range(3))
                       if 1 < 2**a * 3**b * 5**c * 7**d <= 216}
    cap = 24
    rows = {w: dict(g.low_sums(targets, w, cap)) for w in (2, 4, 8)}
    for d in targets:
        factors = g.factors(d)
        exact = Counter()
        for r in range(d):
            total, order = brute(factors, r)
            assert g.best_first(d, r) == (total, order[0])
            exact[total] += 1
        hist = [exact[i] for i in range(cap)]
        assert rows[8][d] == hist
        for a, b, c in zip(rows[2][d], rows[4][d], hist):
            assert a >= b >= c
        assert g.digit_lower(d, hist) == sum(i*n for i, n in exact.items())
        assert g.digit_lower(d, rows[2][d]) <= g.digit_lower(d, hist)
        assert g.digit_lower(d, hist[:3]) <= g.digit_lower(d, hist)


def test_ties_and_boundaries():
    assert g.canonical_end(((2, 0), (3, 0)))
    assert not g.canonical_end(((3, 0), (2, 0)))
    assert not g.canonical_end(((3, 2), (2, 0)))
    assert g.digit_lower(4, [1, 5, 2]) == 3
    assert g.margin(6, [6]) < 0
    assert g.margin(6, [1, 2, 2, 1]) > 0
    with pytest.raises(ValueError):
        g.factors(0)
    with pytest.raises(ValueError):
        g.factors(11)

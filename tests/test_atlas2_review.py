"""Small regressions for the scope of the statements reviewed in PR #33."""

from pathlib import Path
import runpy

import pytest


ROOT = Path(__file__).resolve().parents[1]
ATLAS = ROOT / "research" / "atlas2"
drec = runpy.run_path(str(ATLAS / "T0049-r-seeds" / "drec.py"))


@pytest.mark.parametrize("gap", [0, 6, 100])
def test_final_term_after_peeling_every_seed(gap):
    p = drec["setup"](3, (1, 1), gap=gap)
    groups, rest = ((0, 1),), ()
    x1 = drec["A"](p, groups[0]) + 1
    x2 = drec["A"](p, rest) * p["U"] - 1
    assert x1 % 3 == x2 % 3 == 0
    terms = [x1 // 3, x2 // 3]
    assert [drec["s"](v) for v in terms] == [5, 2]
    assert drec["defi"](p, rest) == 0
    assert drec["margin"](p, (groups, rest), terms) == 7 - 6
    with pytest.raises(ValueError, match="final term"):
        drec["margin"](p, (groups, rest), terms[:1])


def test_shift_transfer_short_window():
    # Efficient representation checked against C(387479539) in the table replay.
    ell, k, sigma = 8, 10, 5
    x, y = 3**7, 3**k
    assert (3*x + 1)*y + 1 == (3**ell + 1)*3**k + 1 == 387479539
    first = min(e for e in (0, k, k + 7) if e >= ell + sigma)
    assert first == 17 and first > k
    assert 2*sigma <= k < ell + 2*sigma
    assert 2*(first - ell - sigma)*3 <= 5 + 3*(7 + k)  # outside case (i)


def test_real_budget_floor():
    # At D = 119/10 the old shortcut would give more than 9.
    assert 2**(528*119 - 26500) > 9**10000
    for d in range(90, 361):
        exponent = d // 30 - 1
        assert 30*exponent >= d - 60
        assert 3*exponent + 3 <= d/10

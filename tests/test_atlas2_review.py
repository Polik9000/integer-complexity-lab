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


def test_head_observation_is_not_stability():
    observe = runpy.run_path(str(ATLAS / "T0052-Kmax" / "negshare.py"))["observe"]
    # C(3^j H) for H=887. Index by n, as in EXP-0011.
    costs = bytearray(887*3**4 + 1)
    for j, value in enumerate([23, 25, 28, 31, 34]):
        costs[887*3**j] = value
    head = observe(costs, 887)
    assert head.shifts_after_observed_min_ge_3 and head.visible_drop
    assert (head.first_min, head.best) == (1, 22)
    assert not observe(costs[:-1], 887).shifts_after_observed_min_ge_3

    z = 1619*3**2 - 7
    costs = bytearray(z*9 + 1)
    costs[z], costs[z*3], costs[z*9] = 30, 33, 35
    node = observe(costs, z)
    assert (node.first_min, node.best) == (2, 29)
    assert node.visible_drop and not node.shifts_after_observed_min_ge_3


def test_prefix_coverage_of_original_table():
    import json
    from math import comb

    records = ATLAS / "T0004-least-witnesses" / "bounds-4e9.jsonl"
    found = set()
    for line in records.read_text().splitlines():
        row = json.loads(line)
        if row.get("kind") != "P" or row["t"] != 0 or row["len"] > 4:
            continue
        pattern = format(row["code"], "o").zfill(row["len"])
        if pattern[-1] != "0" and sum(map(int, pattern)) <= 4 and row["lb"]:
            assert 3**len(pattern)*row["lb"] <= 4_000_000_000
            found.add(pattern)
    assert "004" not in found
    assert [comb(k+3, 3) - sum(len(p) == k for p in found) for k in range(1, 5)] == [0, 0, 9, 26]
    # The above archive alone cannot settle the 150M assertion.
    assert 27*150_000_000 - 4_000_000_000 == 50_000_000


def test_five_h0013_refutations():
    import json
    from algorithms.expression import evaluate

    costs = [0, 1]
    for n in range(2, 768):
        adds = [costs[i] + costs[n-i] for i in range(1, n//2 + 1)]
        products = [costs[i] + costs[n//i] for i in range(2, n) if n % i == 0]
        costs.append(min(adds + products))
    cases = {(3, 2, 5), (5, 2, 7), (5, 4, 9), (6, 3, 9), (6, 3, 11)}
    certs = {}
    for file in (ROOT / "certificates/atlas2").glob("ATLAS2-T0056-H0013-*.json"):
        cert = json.loads(file.read_text())
        expr = evaluate(cert["expression"])
        assert (expr.value, expr.ones) == (int(cert["n"]), cert["ones"])
        certs[expr.value] = expr.ones
    assert len(certs) == len(cases)
    for ell, prev, k in cases:
        a = 3**ell + (3**prev if prev >= 3 else 0) + 11
        assert ell < 7 and k >= ell + prev
        assert certs[a*3**k + (a+1)//3] < 3*k + costs[a] + 3


def test_replayed_sharing_reports():
    folder = ATLAS / "T0052-Kmax"
    for split, totals in [("train", (343, 15, 9, 0)), ("test", (6688, 309, 118, 3))]:
        count, rows, heads, nodes = totals
        before = (folder / f"{split}_negshare.txt").read_text()
        after = (folder / f"{split}_negshare_review.txt").read_text()
        assert before.partition("P1 (")[0] == after.partition("P1 (")[0]
        assert f"head shifts_after_observed_min_ge_3 overall: {count} of {count}" in after
        assert f"visible drops of H: {rows} rows ({heads} heads)" in after
        assert f"visible drops of Z: {nodes} rows" in after
        assert "stable candidates" not in after

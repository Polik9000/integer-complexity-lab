"""Small regressions for the scope of the statements reviewed in PR #33."""

from pathlib import Path
import runpy

import pytest

from algorithms.exact_single import ExactSearch
from algorithms.exact_table import complexity_table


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


@pytest.fixture(scope="module")
def exact():
    return ExactSearch(complexity_table(2400)).complexity


def test_tight_sum_before_stabilization(exact):
    n = 123707 * 3**4
    price = exact(n, 50)
    assert price == exact(n-1, 49) + 1 == 50
    assert exact(3*n, 52) - 15 == 37 < price - 12 == 38


def test_shift_transfer_short_window(exact):
    ell, k, sigma = 8, 10, 5
    x, y = 3**7, 3**k
    assert (3*x + 1)*y + 1 == (3**ell + 1)*3**k + 1 == 387479539
    assert exact(387479539, 56) == 5 + 3*(7 + k)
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


def test_head_observation_is_not_stability(exact):
    observe = runpy.run_path(str(ATLAS / "T0052-Kmax" / "negshare.py"))["observe"]
    # C(3^j H) for H=887. Index by n, as in EXP-0011.
    costs = bytearray(887*3**4 + 1)
    for j, value in enumerate([23, 25, 28, 31, 34]):
        costs[887*3**j] = exact(887*3**j, value)
    head = observe(costs, 887)
    assert head.shifts_after_observed_min_ge_3 and head.visible_drop
    assert (head.first_min, head.best) == (1, 22)
    assert not observe(costs[:-1], 887).shifts_after_observed_min_ge_3

    z = 1619*3**2 - 7
    costs = bytearray(z*9 + 1)
    for j, value in enumerate([30, 33, 35]):
        costs[z*3**j] = exact(z*3**j, value)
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


def test_five_h0013_refutations(exact):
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
        assert exact(expr.value, expr.ones) == expr.ones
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


def test_uncensored_linear_envelopes():
    costs = complexity_table(2308)
    data = ATLAS / "T0050-Q-long" / "explore_small.txt"
    totals = [0, 0]
    failures = []
    for line in data.read_text().splitlines():
        fields = line.split()
        a = int(fields[0])
        if a < 5:
            continue
        for sign, (column, margin) in enumerate([(3, 17), (5, 558)]):
            w, edge = map(int, fields[column:column+2])
            if not 0 <= w <= edge-2:
                continue
            totals[sign] += 1
            exponent = 400*costs[a] - 100*w
            # w <= 4*delta + margin/100, with no floating-point comparison.
            assert a**1200 <= 3**(exponent + margin)
            if sign == 0 and a**1200 > 3**(exponent + 16):
                failures.append((a, w))
    assert totals == [312, 247]
    assert failures == [(19, 4)]
    assert 19*3**5 - 1 == 2*2308 and costs[2] + costs[2308] < 15 + costs[19] + 2


def test_prime_family_rounding():
    from decimal import Decimal, localcontext

    def head(m):
        return 1 + 4*(3**m + 1)*(1 + ((3**m - 3)//2)*(3**(2*m - 1) + 1))

    assert head(1) == 17
    with localcontext() as ctx:
        ctx.prec = 50
        for m, price, bound, ratio in [
            (5, 64, 5130, 196), (7, 89, 6110, 246), (18, 223, 8108, 524),
            (155, 1872, 13108, 3070), (295, 3553, 14108, 5488),
        ]:
            delta = price - 3*Decimal(head(m)).ln()/Decimal(3).ln()
            assert 1000*delta < bound
            if m == 295:
                assert 100000*head(m) > 199999*3**1179
                assert 199999**30000 > 3**18927 * 10**150000
                assert ratio*161073 < 884*1000000 < ratio*161080
            else:
                assert 100000*(3*m-1) > ratio*(bound+2000)


def test_chain_identity_and_terminal_margin():
    import random

    rng = random.Random(4949)
    for r in range(2, 5):
        # U=13 leaves room for a positive last term even with no seeds left.
        p = drec["setup"](3, (1,)*r, gap=0)
        seen = set()
        for groups, rest in drec["chains"](r):
            if not groups:
                continue
            for _ in range(8):
                slack = drec["sample"](p, (groups, rest), rng)
                if slack is not None:
                    assert slack >= 0
                    seen.add(bool(rest))
        assert seen == {True, False}


def test_n4_upper_and_lower_implication():
    import json
    from algorithms.expression import evaluate

    file = ROOT / "certificates/atlas2/ATLAS2-T0059-N4-122.json"
    n3 = 2**15 * (3**10+1)
    n4 = n3 * (3**20+1)
    expr = evaluate(json.loads(file.read_text())["expression"])
    assert (expr.value, expr.ones) == (n4, 122)
    assert drec["s"](n4) == 64
    # Assuming C(N4) <= 121 gives delta < 2.61, within the k=3 cover.
    assert 3**(12100-261) < n4**300
    # The implied lower bound 6-121+3 log_3 N4 strictly exceeds c3.
    assert n4**3 > 3**59 * n3**3


def test_atlas_review_index():
    import re

    def rows(path, columns):
        result = {}
        for line in path.read_text().splitlines():
            if not re.match(r"^\| R-0(3\d\d|40[0-6]) \|", line):
                continue
            cells = re.split(r"(?<!\\)\|", line)[1:-1]
            assert len(cells) == columns, line
            code = cells[0].strip()
            assert code not in result
            result[code] = cells[2]
        assert list(result) == [f"R-{i:04d}" for i in range(300, 407)]
        return result

    for index in (rows(ROOT / "RESULTS.md", 4), rows(ROOT / "papers/atlas2/main.md", 3)):
        assert "REFUTED" in index["R-0321"]
        assert "H-0013 `REFUTED`" in index["R-0397"]
        assert "H-0015 `CONJECTURE`" in index["R-0397"]
        assert "CONJECTURE" in index["R-0405"] and "PROVEN" in index["R-0405"]


def test_unit_exception_in_defect_budget():
    costs = complexity_table(27)
    # L_0(1) = 1, L_1(1) = 0. The value 0 is minimal by the cube bound.
    assert costs[1] == 1
    assert [costs[3**j] - 3*j for j in range(1, 4)] == [0, 0, 0]
    # The unrestricted maximum at D=0 cannot satisfy an upper bound with a factor D.
    register = (ROOT / "RESULTS.md").read_text()
    row = next(line for line in register.splitlines() if line.startswith("| R-0382 |"))
    assert "K_{>1}^st(d)" in row

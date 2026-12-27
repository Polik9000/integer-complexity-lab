"""Regression and adversarial checks for H-0010, including two independent DPs."""
from collections import Counter
import csv
from itertools import combinations_with_replacement
from math import prod
from pathlib import Path
import runpy
import shutil
import subprocess

import pytest

from algorithms.exact_table import complexity_table


EXPERIMENT = Path(__file__).resolve().parents[1] / "experiments" / "EXP-0023-atlas3-digit-bound"
bound, cross, search = [runpy.run_path(str(EXPERIMENT / file))
                        for file in ("check_bounds.py", "cross.py", "structured.py")]


def test_finite_inequalities():
    assert bound["sums_and_constants"]() == [5, 7, 10, 13, 19, 28, 39, 55]
    bound["check_stabilization"]()


def test_relaxed_products():
    rows = bound["relaxed"]()
    assert bound["verify_small"](rows) == [1, 2, 8, 10, 30, 155]
    assert len(rows) == 206
    assert cross["check_small"](EXPERIMENT / "short.csv") == 206
    assert cross["read_small"](EXPERIMENT / "short.csv") == Counter(
        (path, n, c) for n, c, path in rows)
    # Strict boundary and negative control on the putative envelope.
    assert not bound["below"](2**15, 30, 15)
    assert bound["below"](2**15, 29, 15)
    with pytest.raises(ArithmeticError):
        bound["verify_small"](rows, (0, 1, 3, 7, 9))


def test_missing_multiset_is_detected(tmp_path):
    lines = (EXPERIMENT / "short.csv").read_text().splitlines()
    damaged = tmp_path / "short.csv"
    damaged.write_text("\n".join(lines[:-1])+"\n")
    with pytest.raises(ArithmeticError, match="incomplete"):
        cross["check_small"](damaged)


def test_cells_and_known_values():
    with (EXPERIMENT / "cells.csv").open() as file:
        data = list(csv.DictReader(file))
    assert len(data) == 910
    assert sum(int(row["count"]) for row in data) == 100_000_000
    for row in data:
        n, c = int(row["largest"]), int(row["price"])
        assert bound["digits"](n) == int(row["digit_sum"])
        if n**3 * 3**30 != 2**45 * 3**c:
            cross["compare"](n, c, 32768, 30)


def test_dynamic_program_and_corrupt_price(tmp_path):
    compiler = shutil.which("g++")
    if not compiler:
        pytest.skip("C++17 compiler required for independent recurrence")
    exe, raw, cells = [tmp_path / f for f in ("scan", "prices.bin", "cells.csv")]
    subprocess.run([compiler, "-std=c++17", "-O2", "-Wall", "-Wextra",
                    str(EXPERIMENT / "scan.cpp"), "-o", str(exe)], check=True)
    subprocess.run([str(exe), "100000", str(raw), str(cells)], check=True)
    assert cross["check_cells"](raw, cells, 1800)[1] == [32768, 98304]
    prices = bytearray(raw.read_bytes())
    original = complexity_table(100000)
    assert all(prices[n] == original[n] for n in range(1, len(prices)))
    assert prices[1439] == 26 and prices[321] == 18
    prices[321] -= 1
    raw.write_bytes(prices)
    with pytest.raises(ArithmeticError, match="recurrence"):
        cross["check_cells"](raw, cells, 500)


def test_shifts_and_tampered_upper_cost():
    x = 32768
    for r in range(8):
        assert x*59048 == 32768*(3**(10*2**r)-1)
        assert search["weight"](x) == 16*2**r
        if r == 3:
            assert x == search["TARGET"]
            assert search["cap"](3*x, 246, 128)
            with pytest.raises(ArithmeticError, match="candidate"):
                search["cap"](x, 242, 128)
        x *= 1 + 3**(10*2**r)
    assert search["first_carry"](4) == 150
    assert not search["check"](search["nested"](200, 17))[2]
    assert not search["check"](search["structured"](14, 3))[2]


def test_gap_equivalence_by_independent_subset_sums():
    for shifts in combinations_with_replacement(range(1, 42), 3):
        a, b, c = shifts
        sums = sorted((0, a, b, c, a+b, a+c, b+c, a+b+c))
        disjoint = all(v-u >= 10 for u, v in zip(sums, sums[1:]))
        n = 32768 * prod(3**t+1 for t in shifts)
        assert (bound["digits"](n) == 128) == disjoint


def test_three_independent_digit_sums():
    for n in range(1, 1500):
        assert cross["trits"](n) == search["weight"](n) == bound["digits"](n)
    for k in range(1, 129):
        assert bound["digits"](2**k) == search["weight"](2**k)


def test_tight_product_and_shifted_equality():
    assert bound["weight_lt"](2**11, 22, 32768, 30)
    assert not bound["weight_lt"](32768*9, 36, 32768, 30)
    with pytest.raises(ArithmeticError):
        cross["compare"](32768*9, 36, 32768, 30)
    # Expanding M*(a+1) must not charge M*1 for a redundant unit.
    assert bound["digits"](32768*(3**10+1)) == 2*bound["digits"](32768)
    assert bound["digits"](32768*(3**9+1)) < 2*bound["digits"](32768)


def test_pinned_cost_and_dense_families():
    import json
    checks = runpy.run_path(str(EXPERIMENT / "records.py"))
    for k, (name, n, c, m) in checks["RECORDS"].items():
        doc = json.loads((checks["ROOT"] / "certificates" / name).read_text())
        assert checks["verify"](k, doc) == (n, c, 2**m, c+2-m)
        with pytest.raises(ValueError, match="statement"):
            checks["verify"](k, dict(doc, n=str(n+3)))
        with pytest.raises(ValueError, match="statement"):
            checks["verify"](k, dict(doc, ones=c-1))
        with pytest.raises(ValueError, match="upper"):
            checks["verify"](k, dict(doc, expression="1"))
    for r in range(1, 10):
        b = 2**r
        x = prod(3**(2**i)+1 for i in range(r))
        assert x*2 == 3**b-1
        assert search["weight"](2*x) == 2*b
        assert 4*8**2*8 > 21*9**2


def test_small_positive_valuations_have_a_product():
    c = cross["price_prefix"](321)
    for n in range(6, 321, 3):
        assert c[n] == min(c[i]+c[n//i] for i in range(2, n) if n%i == 0)
    assert c[321] < c[3]+c[107]

"""Small independent and negative controls for Atlas III A, EXP-0025."""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


base = load_module("base_check", "experiments/EXP-0025-atlas3-exponential-base/check.py")
export = load_module("base_export", "research/atlas3-exponential-base/check_export.py")


def test_elementary_constants():
    base.verify_constants()


def test_table_against_exact_small_costs():
    assert list(base.brute_table(16)) == [0, 1, 2, 3, 4, 5, 5, 6, 6, 6, 7, 8, 7, 8, 8, 8, 8]
    c = base.brute_table(500)
    assert c[160] == 15
    assert c[449] == 19


def test_all_ternary_complements():
    for h in range(1, 7):
        for t in range(1, 3**h+1):
            assert base.weight(t*(3**h-1)) == 2*h
    assert base.weight(0) == 0


def test_family_small_and_separated():
    assert base.family(2, 5, 1) == (160, 39041, 482, 117605, 37)
    assert base.check_large(2) == (4, 15925, 47779)
    with pytest.raises(ValueError):
        base.family(2, 4, 1)


def test_old_budget_by_enumeration():
    def extend(budget, product):
        # Ordered choices of subsequent q's, with arbitrary unused capacity.
        yield product
        for q in range(1, budget+1):
            yield from extend(budget-q, product*q)

    old = base.old_optima(15)
    for d in range(5, 16):
        ans = max(v for first in range(1, d) for n in range(1, d)
                  for second in range(1, d-2*first-n)
                  for v in extend(d-2*first-n-second-1, n*first*second))
        assert ans == old[d]
        if d >= 7:
            assert ans == base.partition(d-3)
    with pytest.raises(ValueError):
        base.partition(3)


def test_profile_window_stops_at_boundary():
    c = base.brute_table(500)
    assert list(base.small_windows(c, 0)) == [(2, 1, 137, 17, (16, 16))]
    assert not list(base.small_windows(c[:411], 0))


def test_tiny_optimizer():
    assert base.optimize(base.brute_table(72), 2, 2) == (18, [(2, 1, 1)])


@pytest.mark.parametrize("data", ["", json.dumps({"meta": {}}), "invalid"])
def test_empty_or_malformed_export_cannot_pass(tmp_path, data):
    source = tmp_path / "input.ndjson"
    source.write_text(data, encoding="utf-8")
    with pytest.raises(ValueError):
        export.prepare(source, tmp_path / "changed.ndjson")

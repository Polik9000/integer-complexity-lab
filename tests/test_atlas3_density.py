"""Independent finite checks for Atlas III B, no download needed."""
import csv
import importlib.util
import itertools
import math
from collections import Counter, defaultdict
from pathlib import Path
import shutil
import subprocess

import pytest

EXP = Path(__file__).resolve().parents[1] / "experiments/EXP-0022-atlas3-density"


def load(name):
    spec = importlib.util.spec_from_file_location("atlas3b_" + name, EXP / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def direct(n):
    c = [0, 1]
    for v in range(2, n+1):
        a = min(c[i] + c[v-i] for i in range(1, v))
        c.append(min([a] + [c[i] + c[v//i] for i in range(2, v) if v % i == 0]))
    return c


def test_small_arithmetic_and_tight_transfer():
    c = direct(4000)
    assert (c[107], c[321]) == (16, 18)
    assert sum(map(int, "10222")) == 7 and int("10222", 3) == 107
    for m in range(1, 4000//321+1):
        if c[m*107] == c[m]+16:
            assert c[m*321] < c[m*107]+3


def test_both_extrema_are_attainable(monkeypatch):
    monkeypatch.syspath_prepend(str(EXP))
    bounds = load("analyse").bounds
    for x in itertools.combinations_with_replacement(range(4), 5):
        possible = defaultdict(set)
        for y in itertools.product(*(range(v+1) for v in x)):
            counts = Counter(i for i, j in zip(x, y) if i > j)
            possible[tuple(sorted(y))].add(tuple(counts[i] for i in range(4)))
        for y, feasible in possible.items():
            low, high, _ = bounds(Counter(x), Counter(y), 1)
            assert tuple(low[i] for i in range(4)) in feasible
            assert tuple(high[i] for i in range(4)) in feasible
            assert all(all(low[i] <= row[i] <= high[i] for i in range(4)) for row in feasible)
    with pytest.raises(ValueError):
        bounds(Counter([0]), Counter([1]), 1)
    with pytest.raises(ValueError):
        bounds(Counter([1]), Counter([0]), 2)


@pytest.mark.skipif(not shutil.which("g++"), reason="requires g++")
def test_every_cell_by_unpruned_dp(tmp_path):
    c = direct(7000)
    file = tmp_path / "cost.bin"
    file.write_bytes(bytes(c))
    scan = tmp_path / "scan"
    subprocess.run(["g++", "-std=c++17", "-O2", EXP/"scan.cpp", "-o", scan], check=True)
    endpoints = list(load("edges").endpoints((len(c)-1)//3))
    for j, a in enumerate(endpoints):
        assert a**60 <= 3**j < (a+1)**60
    inp = " ".join(map(str, endpoints))
    res = subprocess.run([scan, file], input=inp, capture_output=True, text=True, check=True)
    seen = {}
    for row in csv.reader(res.stdout.splitlines()[1:]):
        values = tuple(map(int, row))
        key = values[:4]
        assert key not in seen
        seen[key] = values[4:]
    expected = defaultdict(lambda: [0]*6)
    for n in range(1, len(c)):
        k = math.floor(20*c[n]-60*math.log(n, 3)+1e-10)
        prev = 0
        for h in range(1, 7):
            if n*3**h >= len(c):
                break
            d = c[n] - (c[n*3**h]-3*h)
            key = n.bit_length()-1, h, int(n % 3 != 0)
            a = expected[key+(k,)]
            a[0] += 1
            expected[key+(k-20*d,)][1] += 1
            a[2] += d > 0
            a[3] += prev == 0 and d > 0
            a[4] += prev == 0
            a[5] += d
            prev = d
    assert seen == {key: tuple(value) for key, value in expected.items()}
    file.write_bytes(bytes([0, 1, 2, 20]))
    assert subprocess.run([scan, file], input=inp, capture_output=True, text=True).returncode == 4


def test_stored_windows_and_masks():
    for row in csv.DictReader((EXP/"windows.csv").read_text().splitlines()):
        x = {k: int(v) for k, v in row.items()}
        assert x["low"] <= x["hit"] <= x["high"] <= min(x["n"], x["amount"])
        assert x["first"] <= min(x["at_risk"], x["hit"])
        assert x["complete"] == (3**x["h"]*(2**(x["b"]+1)-1) <= 4_000_000_000)
    for row in csv.DictReader((EXP/"family.csv").read_text().splitlines()):
        _, w, g, r, count, sharp, tight, first = map(int, row.values())
        assert count == math.comb(w-1-(r-1)*(g-1), r-1)
        assert sharp <= tight <= first <= count

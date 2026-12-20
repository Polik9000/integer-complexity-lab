"""Small regression and adversarial tests for EXP-0010, never run the large batches."""
import hashlib
from pathlib import Path
import shutil
import sqlite3
import sys

import pytest

HERE = Path(__file__).resolve().parents[1] / "research/structure-atlas/A-data"
sys.path.insert(0, str(HERE))
import atlas  # noqa: E402
from core import (arithmetic, counts, factors, natural, parse, reference, root_info,
                  sieve, splits, validate_factors)  # noqa: E402
from algorithms.exact_table import complexity_table  # noqa: E402


@pytest.fixture
def database(tmp_path):
    c = bytes(complexity_table(400))
    path = tmp_path / "cost.bin"
    path.write_bytes(c)
    db = sqlite3.connect(":memory:")
    atlas.populate(db, path, c, {})
    yield db, path, c
    db.close()


def test_reference_and_structure():
    c = bytes(complexity_table(2000))
    spf = sieve(2000)
    expected = counts(c)
    for n, value, roots in reference(2000):
        actual = list(splits(n, c, factors(n, spf)))
        assert c[n] == value and len(actual) == expected[n]
        assert [x[:3] for x in actual] == roots
        assert n**3 <= 3**value
        if n <= 2000//3:
            assert c[3*n] <= value+3
    assert c[1439] == 26 and c[1023] == 22
    assert [c[3**k] for k in range(1, 7)] == list(range(3, 19, 3))
    assert list(splits(10, c, [(2, 1), (5, 1)])) == [("*", 2, 5, 2, 5), ("+", 1, 9, 1, 6)]
    assert list(splits(4, c, [(2, 2)])) == [("*", 2, 2, 2, 2), ("+", 1, 3, 1, 3),
                                            ("+", 2, 2, 2, 2)]
    # For 11 the 2+9 root lies strictly beyond the improvement threshold.
    assert 3**7 < 18**3 <= 3**8
    assert len(list(splits(11, c, [(11, 1)]))) == 2


def test_query(database):
    db, path, c = database
    atlas.check_data(db, path, c, {})
    assert atlas.query(db, 1)["roots"] == []
    assert atlas.query(db, 7)["number"]["plus_one_required"] == 1
    assert atlas.query(db, 10)["number"]["category"] == "both"
    assert atlas.query(db, 11)["number"]["category"] == "add-only"
    assert atlas.query(db, 12)["number"]["mul_count"] == 2
    assert atlas.query(db, 400)["number"]["c_next"] is None
    assert atlas.query(db, 1)["number"]["triple_gap"] == -1
    assert atlas.query(db, 16)["expression"].count("1") == 8
    assert atlas.query(db, 4)["expression"] == "((1+1)*(1+1))"


@pytest.mark.parametrize("sql", [
    "UPDATE numbers SET upper_bound=8,lower_bound=8,c_exact=8 WHERE n='10'",
    "DELETE FROM root_splits WHERE n='10' AND op='+'",
    "UPDATE root_splits SET b='6' WHERE n='10' AND op='*'",
    "UPDATE features SET factorization='2^1' WHERE n='12'",
    "UPDATE features SET plus_one_required=1 WHERE n='10'",
    "UPDATE evidence SET status='PROVEN'",
    "UPDATE numbers SET root_scope='PARTIAL' WHERE n='11'",
    "UPDATE expressions SET op='+',a='1',b='9' WHERE n='10'",
    "UPDATE neighbours SET c_triple=11 WHERE n='10'",
    "UPDATE root_splits SET ca=4,cb=3 WHERE n='10' AND op='*'",
    "DELETE FROM numbers WHERE n='22'",
])
def test_bad_row(database, sql):
    db, path, c = database
    db.execute(sql)
    with pytest.raises(ValueError):
        atlas.check_data(db, path, c, {})


def test_duplicate(database):
    with pytest.raises(sqlite3.IntegrityError):
        database[0].execute("INSERT INTO root_splits SELECT * FROM root_splits WHERE n='4'")


def test_partial_is_not_negative():
    assert root_info("UNKNOWN", []) == (None,)*7
    assert root_info("PARTIAL", [("+", 1, 9, 1, 6)]) == (None, 1, None, None, None, 1, None)
    assert root_info("PARTIAL", [("*", 2, 5, 2, 5)]) == (None, None, 1, None, None, None, 0)
    assert arithmetic(2**69-1, None, None)[1:7] == ("unknown", "unknown", None, None, None, None)
    assert natural(str(2**69-1)) == 2**69-1
    for bad in (12, "0", "03", "٣", "3e3", "12 ", "-1"):
        with pytest.raises(ValueError):
            natural(bad)
    for bad in ([(2, 1)], [(4, 1), (3, 1)], [(2, 1), (2, 1), (3, 1)]):
        with pytest.raises(ValueError):
            validate_factors(12, bad, {2, 3})


def test_price_and_syntax():
    for s, n, k in [("1+2", 3, 2), ("11", 11, 2), ("1-1", 1, 2), ("1+1", 2, 1),
                    ("(1+1)*(1+1)", 4, 2), ("1+1*1", 3, 3), ("1", True, 1)]:
        with pytest.raises(ValueError):
            parse(s, n, k)
    assert parse("1+(1+1)*(1+1)", 5, 5)[-1] == (5, "+", 1, 4, 1, 4)
    for value in (6, 8):
        bad = bytearray(complexity_table(100))
        bad[10] = value
        with pytest.raises(ValueError):
            counts(bad)


@pytest.mark.skipif(not shutil.which("gcc"), reason="no C compiler")
def test_cli_build_and_hash(tmp_path):
    info = atlas.build(tmp_path/"out", 127)
    assert atlas.check(tmp_path/"out", expected=info)["expanded"] == 127
    assert info["files"]["cost.bin"]["sha256"] == hashlib.sha256(bytes(complexity_table(127))).hexdigest()
    leaf = atlas.build(tmp_path/"one", 1)
    assert leaf["check"]["rows"]["root_splits"] == 0


@pytest.mark.skipif(not shutil.which("gcc"), reason="no C compiler")
def test_compact(tmp_path):
    import subprocess
    from compact import run_check
    cost, flags = tmp_path/"c", tmp_path/"f"
    c = bytearray(complexity_table(1000))
    cost.write_bytes(c)
    info = run_check(cost, flags)
    b = flags.read_bytes()
    assert len(b) == len(c)
    assert b[0] == b[1] == 0
    add = mul = 0
    for n, value, roots in reference(1000):
        a = sum(r[0] == "+" for r in roots)
        m = len(roots)-a
        unit = ("+", 1, n-1) in roots
        assert b[n] == (a > 0) + 2*(m > 0) + 4*unit + 8*(unit and len(roots) == 1)
        add += a
        mul += m
    assert (add, mul) == (info["add"], info["mul"])
    c[10] += 1
    cost.write_bytes(c)
    with pytest.raises(subprocess.CalledProcessError):
        run_check(cost, flags)


def test_archive_schema_and_conflict():
    from archive import exact_tree, verified_factors, prime
    data = {}
    exact_tree(data, "(1+1)*(1+1)", 4, 4, "test")
    assert len(data[2]["roots"]) == 1
    with pytest.raises(ValueError, match="incompatible tree"):
        exact_tree(data, "(1+1)*1", 2, 3, "contradiction")
    assert verified_factors(2**67-1) == [(193707721, 1), (761838257287, 1)]
    assert verified_factors(2**70+1) is None
    assert not prime(65537*3)


def test_archive_recipes():
    from archive import expand, fermat, mersenne, multiply, read
    seeds = {1: "1", 2: "1+1+1"}
    rows = read(HERE / "witnesses.jsonl")
    for row in rows:
        if "steps" in row:
            expr = expand(row, seeds)
        else:
            expr = row["expression"]
            if row["tag"].startswith("m"):
                seeds.setdefault(int(row["tag"][1:]), expr)
        parse(expr, natural(row["n"]), row["cost"])
    for mask in range(1, 63):
        parse(multiply(fermat(mask), fermat(63-mask)), mersenne(64), 132)
    with pytest.raises(ValueError):
        expand({**rows[-1], "sha256": "0"*64}, seeds)


def test_wide():
    from wide import single, near_lower
    c = bytes(complexity_table(1000))
    assert near_lower(1000) == {n: c[n] for n in range(1, 1001) if 3**(c[n]-1) < n**3}
    flags = bytearray(len(c))
    flags[10] = 7
    assert single(c, flags, 10)["roots"] == [["*", "2", "5", 2, 5], ["+", "1", "9", 1, 6]]
    flags[10] = 3
    with pytest.raises(ValueError):
        single(c, flags, 10)


def test_boundary_of_missing_roots(database):
    db, path, c = database
    # Keep a valid literal and no dangling key. The missing roots alone must fail.
    text = atlas.render(db, 11)
    db.execute("UPDATE expressions SET kind='upper',op=NULL,a=NULL,b=NULL,literal=? WHERE n='11'",
               (text,))
    db.execute("DELETE FROM root_splits WHERE n='11'")
    with pytest.raises(ValueError, match="root coverage"):
        atlas.check_data(db, path, c, {})


def test_control_sieve():
    from controls import primes_to
    for end in (1, 2, 4, 9, 29, 49, 997):
        trial = [n for n in range(2, end+1) if all(n % d for d in range(2, n))]
        for step in (1, 17, 1000):
            assert list(primes_to(end, step)) == trial


def test_pinned_archive():
    from archive import read, check_lower
    history = read(HERE/"history.jsonl")
    rows = read(HERE/"lower.jsonl")
    assert len(check_lower(rows, history)) == 58
    with pytest.raises(ValueError, match="missing proof"):
        check_lower(rows[:-1], history)
    with pytest.raises(ValueError, match="conflict"):
        check_lower(rows + rows[:1], history)
    forged = [{**r, "gt": 144} if r["tag"] == "m69" else r for r in rows]
    with pytest.raises(ValueError):
        check_lower(forged, history)
    weak = [{**r, "min_nonunit": 140} if r["tag"] == "m67" else r for r in rows]
    with pytest.raises(ValueError):
        check_lower(weak, history)


def test_mixed_database(tmp_path):
    from archive import load_checked, mersenne
    from sparse import compare
    data = load_checked()
    c = bytes(complexity_table(100))
    path = tmp_path / "cost.bin"
    path.write_bytes(c)
    assert compare(data, c)["keys"] > 0
    with sqlite3.connect(":memory:") as db:
        atlas.populate(db, path, c, data)
        atlas.check_data(db, path, c, data)
        assert atlas.query(db, 10)["number"]["root_scope"] == "ALL"
        special = atlas.query(db, mersenne(67))["number"]
        assert special["plus_one_required"] == 1 and special["c_prev"] == 139
        assert special["category"] == "add-only"
        for k, price in [(68, 141), (69, 144)]:
            row = atlas.query(db, mersenne(k))["number"]
            assert row["c_exact"] == price and row["category"] is None
            assert row["root_scope"] == "PARTIAL" and row["add_count"] is None
        bound = atlas.query(db, mersenne(128))
        row = bound["number"]
        assert row["root_scope"] == "UNKNOWN" and row["upper_bound"] == 261
        assert row["c_exact"] is row["c_prev"] is row["triple_gap"] is row["defect"] is None
        assert row["primality"] == "unknown" and not bound["roots"]
        assert bound["expression"].count("1") == 261
        assert atlas.query(db, 193707721)["number"]["primality"] == "prime"
    db.close()


def test_release_index():
    from release import verify
    verify([])


def test_fermat_masks_and_historical_range():
    from math import prod
    from archive import load_checked, mersenne
    data = load_checked()
    for mask in range(1, 70):
        factors = [2**(1 << i)+1 for i in range(7) if mask & (1 << i)]
        row = data[prod(factors)]
        assert row["exact"] and row["cost"] == 2*mask + mask.bit_count()
    matches = []
    for k in range(20, 70):
        row = data[mersenne(k)]
        assert row["exact"]
        ub = 2*k+k.bit_length()+k.bit_count()-4
        assert row["cost"] <= ub
        if row["cost"] == ub:
            matches.append(k)
    assert matches == [32, 33, 34, 64, 65, 66, 67, 68, 69]
    assert sum(not row["exact"] for row in data.values()) == 67

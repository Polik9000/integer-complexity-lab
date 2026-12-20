"""Atlas B negative controls on disposable copies. No large runs or network."""
from contextlib import closing
from decimal import Decimal, localcontext
from itertools import islice
import json
from pathlib import Path
import shutil
import sqlite3
import sys

import pytest

A = Path(__file__).resolve().parents[1] / "research/structure-atlas/A-data"
sys.path.insert(0, str(A))
import archive
import atlas
import compact
import controls
import inventory
import release
import replay
import snapshot
import sparse
import wide
from certificates.verify import verify
from replay import read


def replace_run(out, info):
    (out / "run.json").write_text(json.dumps(info))


def refresh(out, *names):
    info = json.loads((out / "run.json").read_bytes())
    for name in names:
        info["files"][name] = atlas.metadata(out / name)
    replace_run(out, info)
    return info


@pytest.fixture(scope="module")
def small(tmp_path_factory):
    if not shutil.which("gcc"):
        pytest.skip("no C compiler")
    folder = tmp_path_factory.mktemp("runs")
    atlas.build(folder / "custom", 64)
    compact.make(folder / "checkcompact", 10_000)
    return folder


@pytest.fixture
def local(small, tmp_path):
    return shutil.copytree(small / "custom", tmp_path / "custom")


@pytest.fixture
def wide_run(small, tmp_path):
    return shutil.copytree(small / "checkcompact", tmp_path / "checkcompact")


@pytest.mark.parametrize("key,bad", [
    ("N", 65), ("N", 64.0), ("archive", True), ("archive", 0),
    ("seed", atlas.SEED+1), ("seed", float(atlas.SEED)),
])
def test_local_fields_even_if_caller_trusts_local_metadata(local, key, bad):
    info = refresh(local)
    info[key] = bad
    replace_run(local, info)
    with pytest.raises(ValueError, match=key):
        atlas.check(local, expected=info)


def test_published_endpoint_checked_before_open(tmp_path):
    out = tmp_path / "p1"
    out.mkdir()
    info = snapshot.manifest()["runs"]["p1"]
    for key in ("measured_run_json", "command"):
        del info[key]
    info["N"] = 10_001
    replace_run(out, info)
    for check in (atlas.check, atlas.connection, release.inspect):
        with pytest.raises(ValueError, match="run mismatch: N"):
            if check is release.inspect:
                check(out, info)
            else:
                check(out, local=True)


def test_local_opt_in_and_actual_metadata(local):
    with pytest.raises(ValueError, match="unknown release"):
        atlas.connection(local)
    with closing(atlas.connection(local, local=True)) as db:
        assert atlas.query(db, 10)["number"]["c_exact"] == 7
    with closing(sqlite3.connect(local / "atlas.sqlite")) as db:
        db.execute("UPDATE metadata SET value='63' WHERE key='limit'")
        db.commit()
    with pytest.raises(ValueError, match="N"):
        atlas.check(local, expected=refresh(local, "atlas.sqlite"))


@pytest.mark.parametrize("view,original,substitute", [
    ("atlas", "SELECT c_exact,", "SELECT c_exact+1 AS c_exact,"),
    ("cross_relations", "c_exact+3", "c_exact+4"),
])
def test_rehashed_view_is_rejected_by_schema(local, view, original, substitute):
    path = local / "atlas.sqlite"
    with closing(sqlite3.connect(path)) as db:
        sql, = db.execute("SELECT sql FROM sqlite_schema WHERE name=?", (view,)).fetchone()
        assert original in sql
        db.execute(f"DROP VIEW {view}")
        db.execute(sql.replace(original, substitute))
        if view == "atlas":
            assert db.execute("SELECT c_exact FROM atlas WHERE n='10'").fetchone() == (8,)
        with pytest.raises(ValueError, match="schema definitions"):
            atlas.query(db, 10)
    forged = refresh(local, "atlas.sqlite")
    with pytest.raises(ValueError, match="schema definitions"):
        atlas.check(local, expected=forged)
    with pytest.raises(ValueError, match="schema definitions"):
        atlas.connection(local, local=True)


def test_changed_table_definition(local):
    with closing(sqlite3.connect(local / "atlas.sqlite")) as db:
        db.execute("ALTER TABLE numbers ADD COLUMN extra INTEGER")
    with pytest.raises(ValueError, match="schema definitions"):
        atlas.check(local, expected=refresh(local, "atlas.sqlite"))


@pytest.mark.parametrize("sql,reason", [
    ("DELETE FROM root_splits WHERE n='11' AND a='2';"
     "UPDATE features SET add_count=1,plus_one_required=1 WHERE n='11'", "missing root"),
    ("UPDATE root_splits SET ca=2,cb=5 WHERE n='10' AND op='+'", "child costs"),
    ("UPDATE neighbours SET c_next=13 WHERE n='64'", "relations"),
    ("UPDATE root_splits SET a='02',b='09' WHERE n='11' AND a='2'", "decimal key"),
    ("UPDATE root_splits SET a='3',b='8' WHERE n='11' AND a='2'", "child costs"),
])
def test_logical_check_after_rehash(local, sql, reason):
    with closing(sqlite3.connect(local / "atlas.sqlite")) as db:
        db.executescript(sql)
    with pytest.raises(ValueError, match=reason):
        atlas.check(local, expected=refresh(local, "atlas.sqlite"))


def test_sparse_evidence_cannot_be_promoted(small, tmp_path):
    source = tmp_path / "mixed"
    atlas.build(source, 64, archived=True)
    for i, sql in enumerate([
        "UPDATE features SET root_add_possible=0 WHERE n='1048575'",
        "UPDATE features SET plus_one_required=1 WHERE n='1048577'",
        "UPDATE numbers SET c_exact=upper_bound, lower_bound=upper_bound, root_scope='ALL' "
        f"WHERE n='{2**128-1}'",
    ]):
        out = shutil.copytree(source, tmp_path / f"case-{i}")
        with closing(sqlite3.connect(out / "atlas.sqlite")) as db:
            assert db.execute(sql).rowcount == 1
            db.commit()
        with pytest.raises(ValueError):
            atlas.check(out, expected=refresh(out, "atlas.sqlite"))


@pytest.mark.parametrize("suffix", ["-wal", "-shm", "-journal"])
def test_open_snapshot(local, suffix):
    (local / ("atlas.sqlite" + suffix)).touch()
    with pytest.raises(ValueError, match="closed SQLite"):
        atlas.connection(local, local=True)


def test_release_is_pinned_before_analysis(wide_run, tmp_path, monkeypatch):
    assert release.inspect(wide_run, snapshot.manifest()["runs"]["checkcompact"]) == 3
    assert len(wide.inspect(wide_run, "12")["roots"]) == 2
    assert wide.inspect(wide_run, "6")["c_exact"] == 5
    with pytest.raises(ValueError, match="wrong run kind"):
        atlas.connection(wide_run)
    with pytest.raises(ValueError, match="unknown release"):
        wide.inspect(wide_run.rename(tmp_path / "other"), "12")
    (tmp_path / "MANIFEST.json").write_bytes((A / "MANIFEST.json").read_bytes() + b" ")
    monkeypatch.setattr(snapshot, "HERE", tmp_path)
    with pytest.raises(ValueError, match="unrecognized"):
        release.verify([])


@pytest.mark.parametrize("index,price,flag,target", [(4, 5, None, "12"), (6, 6, 5, "6")])
def test_renewing_local_hashes_cannot_admit_bad_arrays(wide_run, index, price, flag, target):
    cost, flags = wide_run / "cost.bin", wide_run / "flags.bin"
    c, f = bytearray(cost.read_bytes()), bytearray(flags.read_bytes())
    c[index] = price
    if flag is not None:
        f[index] = flag
    cost.write_bytes(c)
    flags.write_bytes(f)
    # The low-level equality search alone cannot validate a table.
    point = wide.single(c, f, int(target))
    if target == "12":
        assert point["roots"] == [["*", "2", "6", 2, 5]]
    else:
        assert point["c_exact"] == 6 and point["expression"].count("1") == 6
    with pytest.raises(ValueError, match="file mismatch"):
        wide.inspect(wide_run, target)
    forged = refresh(wide_run, "cost.bin", "flags.bin")
    for action in (lambda: wide.inspect(wide_run, target), lambda: controls.run(wide_run),
                   lambda: sparse.cross({}, wide_run), lambda: release.inspect(wide_run, forged)):
        with pytest.raises(ValueError, match="run mismatch: files"):
            action()


@pytest.mark.parametrize("field", ["files", "statistics", "cost", "controls", "seed", "archive"])
def test_exact_run_fields(wide_run, field):
    info = refresh(wide_run)
    if field == "files":
        info["files"]["extra"] = info["files"]["cost.bin"]
    elif field == "statistics":
        info[field]["leaf"] = True  # Python equality with 1 would pass.
    elif field == "cost":
        info[field] = "changed"
    elif field == "controls":
        info[field] = float(info[field])
    else:
        info[field] = None  # absent differs from null
    replace_run(wide_run, info)
    with pytest.raises(ValueError, match="run mismatch"):
        wide.inspect(wide_run, "12")


def test_nested_duplicate_run_field(wide_run):
    path = wide_run / "run.json"
    path.write_text(path.read_text().replace('"leaf":1', '"leaf":0,"leaf":1'))
    with pytest.raises(ValueError, match="duplicate"):
        wide.inspect(wide_run, "10")


@pytest.mark.parametrize("tag,method", [("m21", "rank/cover"), ("q", "legacy/v2+strict")])
def test_ledger_body_swap(tag, method):
    rows = read(A / "lower.jsonl")
    row = next(r for r in rows if (r["tag"], r["method"]) == (tag, method))
    row["body_sha256"] = "0"*64
    with pytest.raises(ValueError, match="lower ledger digest" if tag == "m21" else tag):
        archive.check_lower(rows, read(A / "history.jsonl"))


def test_revised_verifier_pinned(monkeypatch):
    # Keep unrelated future edits of historical inputs outside this unit test.
    old = snapshot.decode(snapshot.pinned("inputs.json"))["main"]["files"]["certificates/verify.py"]
    subset = {"main": {"files": {"certificates/verify.py": old}}}
    monkeypatch.setattr(replay, "pinned", lambda name: json.dumps(subset))
    replay.check_pins(A.parents[2], "main")
    monkeypatch.setitem(snapshot.REVISED_TOOLS, "../../../certificates/verify.py", "0"*64)
    with pytest.raises(ValueError, match="changed input: main/certificates/verify.py"):
        replay.check_pins(A.parents[2], "main")


def test_committed_lower_panel(tmp_path):
    shutil.copyfile(A / "lower.jsonl", tmp_path / "lower.jsonl")
    rows = read(A / "lower.jsonl")
    panel = [r for r in rows if r["method"] == "committed/v2+strict"]
    assert rows[:4] == panel and [r["tag"] for r in panel] == ["m20", "m24", "m30", "m40"]
    for row in panel:
        actual = replay.main_cert(int(row["tag"][1:]), row["gt"] + 1, tmp_path)
        assert snapshot.same(actual, row)
    pairs = list(islice(inventory.inventory(tmp_path), 8))
    assert len(pairs) == 8 and pairs == read(A / "proof-files.jsonl")[:8]


@pytest.mark.parametrize("n,ones", [
    (2.5, 2.5), (2, 2), (2.0, 2), ("02", 2), ("+2", 2), ("2\n", 2),
    ("٢", 2), ("0", 2), ("2", "2"), ("2", 2.0), ("2", 2.5), ("2", 0),
    (True, 1), ("1", True),
])
def test_no_numeric_coercion(tmp_path, n, ones):
    path = tmp_path / "upper.json"
    path.write_text(json.dumps(dict(id="test", n=n, ones=ones,
                                    expression="1" if n is True or n == "1" else "1+1")))
    assert not verify(path)[0]


@pytest.mark.parametrize("extra", [
    '"n":"3",', '"ones":3,', '"expression":"1",',
    '"meta":{"n":2,"n":2},', '"meta":NaN,',
])
def test_duplicate_or_non_json_upper(tmp_path, extra):
    path = tmp_path / "upper.json"
    fields = '"id":"test","n":"2","ones":2,"expression":"1+1"}'
    path.write_text("{" + fields)
    assert verify(path)[0]
    path.write_text("{" + extra + fields)
    assert not verify(path)[0]


@pytest.mark.parametrize("n,c,nearest", [(517634, 40, "4.071882746"), (813086, 42, "4.838776779")])
def test_display_is_not_a_threshold(n, c, nearest):
    with localcontext() as ctx:
        ctx.prec = 60
        defect = c - 3 * Decimal(n).ln() / Decimal(3).ln()
        assert defect.quantize(Decimal("1e-9")) == Decimal(nearest)
    assert (defect < 1) == (3**(c-1) < n**3)


def test_historical_checksum_label(wide_run):
    def checksum(start):
        h = start
        for b in (wide_run / "cost.bin").read_bytes()[1:]:
            h = ((h ^ b) * 1099511628211) % (1 << 64)
        return f"{h:016x}"

    assert checksum(1469598103934665603) == "ca0955af104cbfb2"
    assert checksum(14695981039346656037) == "c09273c0f26a8924"

"""Negative controls on temporary copies only. Known permissive paths are regression cases."""
from copy import deepcopy
import gzip
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from unittest.mock import patch

from audit_common import lines, manifest, need, obj
from check_database import schema
from check_lower_b import independent
from check_sparse import parse
from preflight import fixed


def reject(label, operation, kind=ValueError, contains=""):
    try:
        operation()
    except kind as exc:
        need(contains in str(exc), (label, str(exc)))
        print("rejected", label)
    else:
        raise AssertionError(("accepted", label))


def db_probes(a, work, tmp):
    import atlas
    import release
    small = tmp/"small"
    atlas.build(small, 64)
    for n in (0, 1000001):
        reject(f"dense N={n}", lambda: atlas.build(tmp/"unused", n))
    for label, script, reason in [
        ("tie erased and counters adjusted",
         "DELETE FROM root_splits WHERE n='11' AND a='2';"
         "UPDATE features SET add_count=1,plus_one_required=1 WHERE n='11'", "missing root"),
        ("child costs offset with same total",
         "UPDATE root_splits SET ca=2,cb=5 WHERE n='10' AND op='+'", "child costs"),
        ("wrong endpoint neighbour",
         "UPDATE neighbours SET c_next=13 WHERE n='64'", "relations"),
        ("noncanonical decimal operand",
         "UPDATE root_splits SET a='02',b='09' WHERE n='11' AND a='2'", "decimal key"),
        ("overpriced alternate in place of genuine tie",
         "UPDATE root_splits SET a='3',b='8' WHERE n='11' AND a='2'", "child costs"),
    ]:
        out = shutil.copytree(small, tmp/label)
        with sqlite3.connect(out/"atlas.sqlite") as db:
            db.executescript(script)
        db.close()
        reject(label, lambda: atlas.check(out), contains=reason)
    out = shutil.copytree(work/"combined", tmp/"combined")
    fixed(a, out)
    for sql, label in [
        ("UPDATE features SET root_add_possible=0 WHERE n='1048575'", "NULL turned into absence"),
        ("UPDATE features SET plus_one_required=1 WHERE n='1048577'", "single witness made mandatory"),
        ("UPDATE numbers SET c_exact=upper_bound, lower_bound=upper_bound, root_scope='ALL' "
         f"WHERE n='{2**128-1}'", "bound promoted to minimum"),
    ]:
        with sqlite3.connect(out/"atlas.sqlite") as db:
            need(db.execute(sql).rowcount == 1, label)
        db.close()
        reject(label, lambda: atlas.check(out))
        shutil.copyfile(work/"combined/atlas.sqlite", out/"atlas.sqlite")
    out = shutil.copytree(work/"p1", tmp/"p1")
    expected = manifest(a)["runs"]["p1"]
    local = obj(out/"run.json")
    local["N"] += 1
    (out/"run.json").write_text(json.dumps(local))
    atlas.check(out, expected=obj(out/"run.json"))
    print("accepted locally: N changed only in run.json")
    reject("wrong N vs fixed release", lambda: release.inspect(out, expected))
    local["N"] -= 1
    (out/"run.json").write_text(json.dumps(local))
    with sqlite3.connect(out/"atlas.sqlite") as db:
        old = db.execute("SELECT sql FROM sqlite_schema WHERE name='atlas'").fetchone()[0]
        db.execute("DROP VIEW atlas")
        db.execute(old.replace("SELECT c_exact,", "SELECT c_exact+1 AS c_exact,"))
    db.close()
    reject("wrong view vs intact local hash", lambda: atlas.check(out, expected=local),
           contains="atlas.sqlite")
    local["files"]["atlas.sqlite"] = atlas.metadata(out/"atlas.sqlite")
    (out/"run.json").write_text(json.dumps(local))
    atlas.check(out, expected=local)
    db = atlas.connection(out)
    info = atlas.query(db, 10)
    db.close()
    need(info["number"]["c_exact"] == 8 and parse(info["expression"])[0] == (10, 7), info)
    print("accepted locally: changed view and renewed local digest, query(10) says 8")
    db = atlas.connection(out)
    reject("view vs schema", lambda: schema(db, a), contains="schema")
    db.close()
    reject("changed view vs release", lambda: release.inspect(out, expected))
    reject("changed view vs B preflight", lambda: fixed(a, out))


def compact_probes(a, work, tmp):
    import atlas
    import compact
    import core
    import release
    import wide
    out = shutil.copytree(work/"checkcompact", tmp/"checkcompact")
    expected = manifest(a)["runs"]["checkcompact"]
    fixed(a, out)
    need(len(wide.inspect(out, "12")["roots"]) == 2, "control")
    for idx, target in [(4, "12"), (6, "6")]:
        local = obj(work/"checkcompact/run.json")
        c = bytearray((work/"checkcompact/cost.bin").read_bytes())
        f = bytearray((work/"checkcompact/flags.bin").read_bytes())
        c[idx] += 1
        if idx == 6:
            f[6] = 5
        (out/"cost.bin").write_bytes(c)
        (out/"flags.bin").write_bytes(f)
        reject("changed byte vs local hash", lambda: wide.inspect(out, target), contains="digest")
        reject("changed cost vs counts", lambda: core.counts(c))
        reject("changed cost vs compact.c", lambda: compact.run_check(out/"cost.bin", tmp/"out.bin"),
               subprocess.CalledProcessError)
        for name in ("cost.bin", "flags.bin"):
            local["files"][name] = atlas.metadata(out/name)
        (out/"run.json").write_text(json.dumps(local))
        row = wide.inspect(out, target)
        if idx == 4:
            need(row["roots"] == [["*", "2", "6", 2, 5]] and row["flags"] == 2, row)
        else:
            need(row["c_exact"] == 6 and parse(row["expression"])[0] == (6, 6), row)
        print("accepted locally: renewed digests", target, row["c_exact"], row["roots"])
        reject("changed compact data vs release", lambda: release.inspect(out, expected))
        reject("changed compact data vs B preflight", lambda: fixed(a, out))


def archive_probes(a, tmp):
    import archive
    from certificates.verify import verify
    ledger = lines(a/"lower.jsonl")
    history = lines(a/"history.jsonl")
    bad = deepcopy(ledger)
    next(r for r in bad if r["tag"] == "m21")["body_sha256"] = "0"*64
    need(archive.check_lower(bad, history) == archive.check_lower(ledger, history), "metadata")
    print("accepted by check_lower alone: unarchived m21 body digest overwritten")
    for name in ("history.jsonl", "witnesses.jsonl", "lower.jsonl", "inputs.json", "MANIFEST.json"):
        shutil.copyfile(a/name, tmp/name)
    (tmp/"lower.jsonl").write_text("".join(json.dumps(r)+"\n" for r in bad))
    with patch.object(archive, "HERE", tmp):
        reject("edited ledger vs trusted manifest", archive.load_checked, contains="unsealed")
    bad = deepcopy(ledger)
    next(r for r in bad if r["tag"] == "q")["body_sha256"] = "0"*64
    reject("changed legacy q body", lambda: archive.check_lower(bad, history))
    raw = gzip.decompress((a.parents[2]/"lean-cert/data/certs/k20.jsonl.gz").read_bytes())
    for name, changed in [
        ("composite stand-in", raw.replace(b'"f":[[2,1]]', b'"f":[[4,1]]', 1)),
        ("duplicate budget", raw.replace(b'"j":1,', b'"j":1,"j":1,', 1)),
        ("trailing record", raw+b"{}\n"),
        ("truncated stream", b"\n".join(raw.splitlines()[:-1])+b"\n"),
    ]:
        need(raw != changed, name)
        file = tmp/"mutant.gz"
        file.write_bytes(gzip.compress(changed))
        reject(name, lambda: independent(file, 2**20-1, 41))
    p = tmp/"upper.json"
    p.write_text(json.dumps(dict(id="probe", n=2.5, ones=2.5, expression="1+1")))
    need(verify(p)[0], "upstream behaviour changed")
    print("accepted by verify.py alone: fractional n and ones truncated to 2")
    import core
    reject("noninteger expression pin vs core.parse", lambda: core.parse("1+1", 2.5, 2.5))


def run(a, work):
    manifest(a)
    sys.path.insert(0, str(a))
    with tempfile.TemporaryDirectory() as d:
        db_probes(a, work, Path(d))
        compact_probes(a, work, Path(d))
        archive_probes(a, Path(d))


if __name__ == "__main__":
    run(*(Path(x).resolve() for x in sys.argv[1:]))

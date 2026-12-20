"""Generate, query and check the integer complexity structure atlas."""
import argparse
from collections import Counter
import csv
from itertools import groupby, zip_longest
import json
from math import isqrt
from pathlib import Path
import random
import resource
import sqlite3
import sys
import time

from core import (C_SRC, CV, HERE, LIM, arithmetic, build_table, counts, digest, encode,
                  factors, natural, parse, reference, related, require, root_info,
                  selfridge_floor, sieve, splits, validate_factors)

from snapshot import SQL, closed, match, metadata, pinned, preflight, same

SCHEMA = pinned("schema.sql").decode()
SEED = 20261220
BASE = "3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8"
TABLES = ("metadata", "sources", "symbolic_families", "evidence", "numbers", "features",
          "neighbours", "expressions", "root_splits")


def archive_rows(enabled):
    if not enabled:
        return {}
    from archive import load_checked
    return load_checked()


def provenance(cpath, archive):
    citations = json.loads((HERE / "citations.json").read_text())
    sources = [(key, url, None) for key, url in citations["sources"].items()]
    sources += [("cost", f"{BASE}/algorithms/c/complexity_table.c", digest(C_SRC)),
                ("table", "cost.bin, byte offset = n", digest(cpath))]
    evidence = [("dp", "table", f"1..{cpath.stat().st_size-1}, cost, roots and factors",
                 CV, "complete DP and independent root check", "2026-12-20")]
    if archive:
        for name in ("inputs.json", "history.jsonl", "lower.jsonl", "witnesses.jsonl"):
            sources.append((name, name, digest(HERE / name)))
        for n, r in archive.items():
            evidence.append((f"s{n}", "witnesses.jsonl", r["basis"], CV,
                             "archived pair or optimal subtree" if r["exact"]
                             else "upper witness and Selfridge only", "2026-12-20"))
    return {"metadata": [("schema", "icl-atlas/1"), ("limit", str(cpath.stat().st_size-1)),
                         ("archive", str(int(bool(archive))))],
            "sources": sources, "symbolic_families": [tuple(r) for r in citations["families"]],
            "evidence": evidence}


def common(n, c, archive):
    if n < len(c):
        return c[n], c[n], c[n], "dp", "LEAF" if n == 1 else "ALL"
    r = archive[n]
    u = r["cost"]
    return (u if r["exact"] else None, u, u if r["exact"] else selfridge_floor(n),
            f"s{n}", r["scope"])


def representative(n, u, roots, archive):
    if n == 1:
        return (1, "leaf", None, None, None, "1")
    if not roots:
        return (u, "upper", None, None, None, archive[n]["literal"])
    op, a, b, _, _ = min(roots)
    return (u, "dag", op, str(a), str(b), None)


def extras(archive):
    return {n: r["cost"] for n, r in archive.items() if r["exact"]}


def insert(db, table, row):
    db.execute(f"INSERT INTO {table} VALUES ({','.join('?'*len(row))})", row)


def populate(db, cpath, c, archive):
    db.executescript(SCHEMA)
    db.execute("PRAGMA cache_size=-49152")
    for table, rows in provenance(cpath, archive).items():
        for row in rows:
            insert(db, table, row)
    spf = sieve(len(c)-1)
    more = extras(archive)

    def store(n, pairs, roots):
        key = str(n)
        spec = common(n, c, archive)
        exact, upper, _, _, scope = spec
        require(bool(roots) == (n > 1 and exact is not None), ("scope", n))
        insert(db, "numbers", (key, *spec))
        db.executemany("INSERT INTO root_splits VALUES(?,?,?,?,?,?)",
                       ((key, op, str(a), str(b), x, y) for op, a, b, x, y in roots))
        insert(db, "expressions", (key, *representative(n, upper, roots, archive)))
        insert(db, "features", (key, *arithmetic(n, pairs, exact), *root_info(scope, roots)))
        insert(db, "neighbours", (key, *related(n, exact, c, more)))

    for n in range(1, len(c)):
        pairs = factors(n, spf)
        store(n, pairs, list(splits(n, c, pairs)))
    for n, r in sorted(archive.items()):
        if n >= len(c):
            store(n, r["factors"], r["roots"])
    db.commit()


def check_schema(db):
    def definitions(conn):
        sql = "SELECT type,name,tbl_name,sql FROM sqlite_schema ORDER BY type,name"
        return [tuple(row) for row in conn.execute(sql)]

    require(db.execute("PRAGMA user_version").fetchone()[0] == 1, "schema version")
    reference = sqlite3.connect(":memory:")
    try:
        reference.executescript(SCHEMA)
        require(definitions(db) == definitions(reference), "schema definitions")
    finally:
        reference.close()


def _open(out):
    closed(out)
    uri = (out / "atlas.sqlite").resolve().as_uri()
    return sqlite3.connect(uri + "?mode=ro&immutable=1", uri=True)


def connection(out, *, local=False):
    if local:
        check(out, local=True)
    else:
        preflight(out, SQL)
    db = _open(out)
    try:
        check_schema(db)
    except Exception:
        db.close()
        raise
    return db


def render(db, n):
    def expand(m):
        row = db.execute("SELECT kind,op,a,b,literal FROM expressions WHERE n=?", (m,)).fetchone()
        require(row, ("missing child", m))
        kind, op, a, b, literal = row
        if kind != "dag":
            return literal
        require(0 < natural(a) <= natural(b) < natural(m), "DAG order")
        return "(" + expand(a) + op + expand(b) + ")"

    s = expand(str(n))
    price = db.execute("SELECT upper_bound FROM numbers WHERE n=?", (str(n),)).fetchone()
    parse(s, n, price[0])
    return s


def prime_set(limit):
    possible = bytearray(b"\1") * (limit+1)
    for i in range(2, isqrt(limit)+1):
        if possible[i]:
            possible[2*i::i] = bytes(limit//i-1)
    return {i for i in range(2, limit+1) if possible[i]}


def check_data(db, cpath, c, archive):
    """Streaming certificate of equality by inclusion and independently counted cardinality."""
    check_schema(db)
    require(db.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "integrity")
    require(db.execute("PRAGMA foreign_key_check").fetchone() is None, "foreign key")
    for table, rows in provenance(cpath, archive).items():
        require(db.execute(f"SELECT * FROM {table} ORDER BY 1").fetchall() == sorted(rows), table)
    total = counts(c)
    end = len(c)-1
    primes = prime_set(end)
    more = extras(archive)
    for n, x in more.items():
        require(n > end or c[n] == x, ("source disagreement", n))
    pilot = dict((n, (x, hits)) for n, x, hits in reference(min(10000, end)))
    rng = random.Random(SEED)
    sample = set(range(1, min(10000, end)+1))
    sample.update(rng.sample(range(1, end+1), min(end, 128)))
    sample.add(end)
    sample.update(archive)
    all_rows = db.execute("SELECT * FROM root_splits ORDER BY n,op,a,b")
    groups = iter(groupby(all_rows, key=lambda r: r[0]))
    next_key, group = next(groups, (None, None))
    scans = [db.execute(f"SELECT * FROM {name} ORDER BY n")
             for name in ("numbers", "expressions", "features", "neighbours")]
    seen = 0
    stats = Counter()
    for num, rep, feat, links in zip_longest(*scans):
        require(all((num, rep, feat, links)), "missing row")
        key = num[0]
        n = natural(key)
        require(n <= end or n in archive, ("extra row", n))
        spec = common(n, c, archive)
        require(num[1:] == spec, ("claim or scope", n))
        exact, u, _, _, scope = spec
        roots = []
        if key == next_key:
            for _, op, sa, sb, x, y in group:
                a, b = natural(sa), natural(sb)
                require(1 <= a <= b < n and op in ("*", "+")
                        and (a+b == n if op == "+" else a > 1 and a*b == n)
                        and x+y == exact, ("invalid split", n))
                require((x, y) == tuple(c[t] if t <= end else more[t] for t in (a, b)),
                        ("child costs", n))
                roots.append((op, a, b, x, y))
            next_key, group = next(groups, (None, None))
        require(len(set(roots)) == len(roots), ("duplicate", n))
        require(bool(roots) == (exact is not None and n != 1), ("root coverage", n))
        require(rep == (key, *representative(n, u, roots, archive)), ("representative", n))
        if n <= end:
            require(len(roots) == total[n], ("missing root", n))
            if n in archive:
                r = archive[n]
                require(exact <= r["cost"] and set(r["roots"]) <= set(roots),
                        ("archive disagrees with DP", n))
            if n in pilot:
                require(pilot[n] == (exact, sorted(r[:3] for r in roots)), ("reference", n))
            pairs = [] if feat[1] == "1" else [tuple(map(int, item.split("^")))
                                              for item in feat[1].split("*")]
            validate_factors(n, pairs, primes)
            flags = root_info(scope, roots)
            stats[flags[0]] += 1
            stats["add"] += sum(t[0] == "+" for t in roots)
            stats["mul"] += sum(t[0] == "*" for t in roots)
            stats["required"] += flags[-1]
            stats["plus_one"] += flags[-2]
            stats["max_roots"] = max(stats["max_roots"], len(roots))
            stats["max_cost"] = max(stats["max_cost"], exact)
            stats["triple_drop"] += int(3*n <= end and c[3*n] < exact+3)
        else:
            require(sorted(roots) == archive[n]["roots"], ("sparse roots", n))
            pairs = archive[n]["factors"]
        require(feat == (key, *arithmetic(n, pairs, exact), *root_info(scope, roots)),
                ("features", n))
        require(links == (key, *related(n, exact, c, more)), ("relations", n))
        seen += 1
    require(next_key is None and seen == end+sum(n > end for n in archive), "incomplete database")
    for n in sorted(sample):
        render(db, n)
    return {"dense": dict(stats), "unpruned": len(pilot), "expanded": len(sample),
            "rows": {t: db.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in TABLES}}


def _validate(out, info):
    cpath = out / "cost.bin"
    c = cpath.read_bytes()
    require(1 < len(c) <= 1_000_001, "dense size")
    require(type(info.get("N")) is int and info["N"] == len(c)-1, "N")
    require(type(info.get("seed")) is int and info["seed"] == SEED, "seed")
    require(type(info.get("archive")) is bool, "archive")
    db = _open(out)
    try:
        # check_data also compares metadata.limit, schema and all sources.
        meta = dict(db.execute("SELECT * FROM metadata"))
        require(meta.get("archive") == str(int(info["archive"])), "archive")
        require(meta.get("limit") == str(info["N"]), "N")
        return check_data(db, cpath, c, archive_rows(info["archive"]))
    finally:
        db.close()


def check(out, *, expected=None, local=False):
    info = preflight(out, SQL, local=local or expected is not None)
    if expected is not None:
        match(info, expected)
    result = _validate(out, info)
    require(same(result, info.get("check")), "counts")
    return result


def measure(t0):
    a = resource.getrusage(resource.RUSAGE_SELF)
    b = resource.getrusage(resource.RUSAGE_CHILDREN)
    return {"cpu_s": round(a.ru_utime+a.ru_stime+b.ru_utime+b.ru_stime, 3),
            "elapsed_s": round(time.monotonic()-t0, 3), "self_peak_KiB": a.ru_maxrss,
            "child_peak_KiB": b.ru_maxrss}


def build(out, limit, archived=False):
    t0 = time.monotonic()
    require(1 <= limit <= 1_000_000, "dense limit 1..1000000")
    archive = archive_rows(archived)
    out.mkdir(parents=True)
    cpath = out / "cost.bin"
    info = {"N": limit, "archive": archived, "seed": SEED, "sqlite": sqlite3.sqlite_version}
    info["cost"] = build_table(limit, cpath)
    c = cpath.read_bytes()
    require(all(p**3 <= 3**j < (p+1)**3 for j, p in enumerate(LIM)), "cutoff")
    db = sqlite3.connect(out / "atlas.sqlite")
    try:
        populate(db, cpath, c, archive)
    finally:
        db.close()
    info["built"] = measure(t0)
    info["check"] = _validate(out, info)
    info["files"] = {name: metadata(out / name) for name in ("atlas.sqlite", "cost.bin")}
    info["total"] = measure(t0)
    (out / "run.json").write_text(encode(info)+"\n")
    return info


def query(db, n):
    """Query a prevalidated connection or a trusted in-memory test fixture."""
    check_schema(db)
    db.row_factory = sqlite3.Row
    key = str(n)
    row = db.execute("SELECT * FROM atlas WHERE n=?", (key,)).fetchone()
    require(row is not None, "outside this database")
    roots = db.execute("SELECT * FROM root_splits WHERE n=? ORDER BY op,length(a),a", (key,))
    proof = db.execute("SELECT * FROM evidence JOIN sources ON source=sources.id WHERE evidence.id=?",
                       (row["evidence_id"],)).fetchone()
    return dict(number=dict(row), roots=[dict(x) for x in roots], expression=render(db, n),
                provenance=dict(proof))


def export(db, size):
    check_schema(db)
    require(1 <= size <= 1_000_000, "export size")
    db.row_factory = sqlite3.Row
    writer = csv.writer(sys.stdout, lineterminator="\n")
    for k in range(1, size+1):
        row = db.execute("SELECT * FROM atlas WHERE n=?", (str(k),)).fetchone()
        require(row, ("not covered", k))
        fields = ["n"] + [name for name in row.keys() if name != "n"]
        if k == 1:
            writer.writerow([*fields, "expression", "roots"])
        roots = db.execute("SELECT op,a,b,ca,cb FROM root_splits WHERE n=? ORDER BY op,length(a),a",
                           (str(k),))
        writer.writerow([*(row[f] for f in fields), render(db, k), encode([tuple(x) for x in roots])])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="cmd", required=True)
    for name in ("build", "check", "query", "csv", "compare"):
        sub = subs.add_parser(name)
        sub.add_argument("out", type=Path)
        if name == "build":
            sub.add_argument("--limit", type=int, required=True)
            sub.add_argument("--archive", action="store_true")
        else:
            sub.add_argument("--local", action="store_true",
                             help="fully recheck an unpublished dense build")
        if name == "query":
            sub.add_argument("n", type=natural)
        if name == "csv":
            sub.add_argument("--size", type=int, default=100)
        if name == "compare":
            sub.add_argument("bfile", type=Path)
    opt = parser.parse_args()
    out = opt.out
    if opt.cmd == "build":
        report = build(out, opt.limit, opt.archive)
    elif opt.cmd == "check":
        report = check(out, local=opt.local)
    elif opt.cmd == "compare":
        if opt.local:
            check(out, local=True)
        else:
            preflight(out, SQL)
        c = (out / "cost.bin").read_bytes()
        rows = opt.bfile.read_text().splitlines()
        require(0 < len(rows) < len(c), "comparison range")
        for i, line in enumerate(rows, 1):
            require(list(map(int, line.split())) == [i, c[i]], ("OEIS mismatch", i))
        report = dict(pairs=len(rows), sha256=digest(opt.bfile))
    else:
        db = connection(out, local=opt.local)
        try:
            if opt.cmd == "csv":
                return export(db, opt.size)
            report = query(db, opt.n)
        finally:
            db.close()
    print(json.dumps(report, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()

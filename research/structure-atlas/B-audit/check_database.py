"""Independent streaming audit of every materialized SQLite row, including /combined."""
from collections import Counter
from decimal import Decimal
from functools import cache
from hashlib import sha256
from itertools import groupby
from math import gcd, isqrt, log, prod
from pathlib import Path
import sqlite3
from struct import unpack_from
import sys

from audit_common import BASE, B1_ROWS, CATEGORIES, digest, lines, manifest, need, obj
from check_sparse import parse, reconstruct
from reference import evaluate

CV = "COMPUTATIONALLY VERIFIED"
COUNT_SHA = "7d8f06d5a7f24fbf87608500d0447b436f0447958b44733f0110e6abffd4f049"


def prime_list(n):
    ok = bytearray(b"\x01")*(n+1)
    ok[:2] = b"\x00\x00"
    for p in range(2, isqrt(n)+1):
        if ok[p]:
            ok[2*p::p] = bytes(n//p-1)
    return ok


SMALL = prime_list(10**6)


@cache
def prove(p):
    if p < len(SMALL):
        return p >= 2 and SMALL[p] == 1
    # Sympy is an untrusted proposer of divisors of p-1. Verify the product,
    # recurse on every base and require a full order contribution for each q.
    from sympy import factorint
    pairs = [(int(q), int(e)) for q, e in factorint(p-1).items()]
    need(all(1 < q < p and e > 0 and prove(q) for q, e in pairs) and
         prod(q**e for q, e in pairs) == p-1, ("p-1", p))
    return all(any(pow(x, p-1, p) == 1 and gcd(pow(x, (p-1)//q, p)-1, p) == 1
                   for x in range(2, 1026)) for q, _ in pairs)


def valuation(n, p):
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k


SCALE = 10**22


def log_ratio(x, y):
    """Enclose SCALE * log(x/y), y <= x <= 2y. Floor each of 22 terms."""
    need(0 < y <= x <= 2*y, (x, y))
    if x == y:
        return 0, 0
    a, b = x-y, x+y
    u, v = 2*SCALE*a, b
    total = 0
    for j in range(1, 45, 2):
        total += u//(v*j)
        u *= a*a
        v *= b*b
    # z<=1/3, tail <= 2 z^45/(45 (1-z^2)), i.e. <1 unit at SCALE.
    need(18*SCALE < 8*45*3**45, "log tail")
    return total, total+23


LOG2 = log_ratio(2, 1)


@cache
def log_bounds(p):
    j = p.bit_length()-1
    lo, hi = log_ratio(p, 1 << j)
    return lo+j*LOG2[0], hi+j*LOG2[1]


def nearest(factors, c):
    lo = hi = 0
    for p, e in factors:
        a, b = log_bounds(p)
        lo += e*a
        hi += e*b
    x, y = log_bounds(3)
    low = (2*10**9*(c*x-3*hi)+x)//(2*x)
    high = (2*10**9*(c*y-3*lo)+y)//(2*y)
    need(low == high, ("ambiguous rounding", factors))
    return Decimal(low).scaleb(-9)


def check_arithmetic(n, c, data, rounding):
    label = data[0]
    if n < 2**70:
        pairs = [] if label == "1" else [tuple(map(int, t.split("^"))) for t in label.split("*")]
        fs = dict(pairs)
        need(list(fs) == sorted(fs) and len(fs) == len(pairs) and
             all(1 < p <= n and 1 <= e <= n.bit_length() and prove(p) for p, e in pairs)
             and prod(p**e for p, e in pairs) == n, ("factorization", n))
        total = sum(fs.values())
        form = "*".join(f"{p}^{e}" for p, e in pairs) or "1"
        factors = (form, "complete", ("unit" if n == 1 else "prime" if total == 1 else "composite"),
                   len(fs), total, str(min(fs)) if fs else None, str(max(fs)) if fs else None)
        vals = [fs.get(p, 0) for p in (2, 3, 5, 7)]
    else:
        factors = (None, "unknown", "unknown", None, None, None, None)
        vals = [valuation(n, p) for p in (2, 3, 5, 7)]
    binary = format(n, "b")
    x, size, weight = n, 0, 0
    while x:
        weight += x % 3
        size += 1
        x //= 3
    need(data[:-1] == (*factors, *vals, len(binary), binary.count("1"), size, weight),
         ("arithmetic", n))
    delta = data[-1]
    if c is None:
        need(delta is None, ("defect", n))
        return
    need(type(delta) is float and delta == round(c-3*log(n)/log(3), 9), ("display", n))
    need(n < 2**70, "exact row outside supported factor range")
    target = nearest(pairs, c)
    if Decimal(str(delta)) != target:
        need(abs(Decimal(str(delta))-target) == Decimal("1e-9"), ("precision", n))
        rounding.append((n, delta, str(target)))


def schema(db, a):
    sql = "SELECT type,name,tbl_name,sql FROM sqlite_schema ORDER BY type,name"
    ref = sqlite3.connect(":memory:")
    ref.executescript((a/"schema.sql").read_text())
    need(db.execute("PRAGMA user_version").fetchone() == (1,) and
         list(db.execute(sql)) == list(ref.execute(sql)), "schema including views")
    ref.close()
    need(list(db.execute("PRAGMA integrity_check")) == [("ok",)], "integrity")
    need(not db.execute("PRAGMA foreign_key_check").fetchone(), "foreign keys")


def provenance(db, a, end, extra, c):
    citations = obj(a/"citations.json")
    sources = [(k, v, None) for k, v in citations["sources"].items()]
    source = "algorithms/c/complexity_table.c"
    sources.extend([("cost", BASE+"/"+source, digest(a.parents[2]/source)),
                    ("table", "cost.bin, byte offset = n", sha256(c).hexdigest())])
    evidence = [("dp", "table", f"1..{end}, cost, roots and factors", CV,
                 "complete DP and independent root check", "2026-12-20")]
    if extra:
        for name in ("history.jsonl", "witnesses.jsonl", "inputs.json", "lower.jsonl"):
            sources.append((name, name, digest(a/name)))
        for n, r in extra.items():
            status = "upper witness and Selfridge only" if r.exact is None else "archived pair or optimal subtree"
            evidence.append(("s"+str(n), "witnesses.jsonl", r.basis, CV, status, "2026-12-20"))
    metadata = [("schema", "icl-atlas/1"), ("limit", str(end)), ("archive", "1" if extra else "0")]
    for table, wanted in (("sources", sources), ("metadata", metadata), ("evidence", evidence),
                          ("symbolic_families", list(map(tuple, citations["families"])))):
        need(list(db.execute(f"SELECT * FROM {table} ORDER BY 1")) == sorted(wanted), table)


def facts(scope, pairs):
    a = sum(p[0] == "+" for p in pairs)
    m = len(pairs)-a
    one = int(any(p[:2] == ("+", 1) for p in pairs))
    if scope == "UNKNOWN":
        need(not pairs, "unknown roots")
        return (None,)*7
    if scope == "PARTIAL":
        need(pairs, "missing partial evidence")
        return None, (1 if a else None), (1 if m else None), None, None, (one or None), (
            0 if len(pairs) > one else None)
    return (CATEGORIES[int(bool(a))+2*bool(m)], int(bool(a)), int(bool(m)),
            a, m, one, int(one and len(pairs) == 1))


def dataset(db, a, path, spec, independent, blind):
    schema(db, a)
    end = spec["N"]
    extra = reconstruct(a) if spec["archive"] else {}
    c = (path/"cost.bin").read_bytes()
    need(len(c) == end+1 and c == independent[0][:end+1], "cost array")
    provenance(db, a, end, extra, c)
    keys = bytearray(end+1)
    extras = {z for z in extra if z > end}
    stats = Counter()
    rounding = []
    compared = {}
    groups = groupby(db.execute("SELECT * FROM root_splits ORDER BY n,op,a,b"), lambda t: t[0])
    key, records = next(groups, (None, None))
    scans = [db.execute(f"SELECT * FROM {tab} ORDER BY n") for tab in
             ("numbers", "expressions", "features", "neighbours")]

    def price(x):
        if 1 <= x <= end:
            return c[x]
        return extra[x].exact if x in extra else None

    for num, rep, feat, near in zip(*scans, strict=True):
        s = num[0]
        n = int(s)
        need(n >= 1 and str(n) == s == feat[0] == rep[0] == near[0], ("join", s))
        if n <= end:
            need(not keys[n], ("duplicate", n))
            keys[n] = 1
            target = (c[n],)*3 + ("dp", "ALL" if n > 1 else "LEAF")
        else:
            extras.remove(n)
            target = (*extra[n].bounds(n), "s"+s, extra[n].scope)
        need(num[1:] == target, ("scope/bounds", n))
        exact, upper, _, _, scope = target
        stats[scope] += 1
        stats["over_i64"] += n >= 2**63
        rr = set()
        if s == key:
            for _, op, x, y, i, j in records:
                u, v = int(x), int(y)
                need(x == str(u) and y == str(v) and 1 <= u <= v < n and
                     ((op == "+" and u+v == n) or (op == "*" and u > 1 and u*v == n)) and
                     type(i) is type(j) is int and i == price(u) and j == price(v) and i+j == exact,
                     ("invalid root", n, op, x, y))
                t = (op, u, v, i, j)
                need(t not in rr, ("duplicate", n, t))
                rr.add(t)
            key, records = next(groups, (None, None))
        stats["roots"] += len(rr)
        flags = facts(scope, rr)
        need(feat[17:] == flags, ("features", n, feat[17:], flags))
        if n <= end:
            need(flags[3:5] == unpack_from("<HH", independent[2], 4*n), ("lost root", n))
            need(flags[1]+2*flags[2]+4*flags[5]+8*flags[6] == independent[1][n], ("flag", n))
            stats["peak"] = max(stats["peak"], len(rr))
            if n in extra:
                need(extra[n].exact == exact and extra[n].roots <= rr, ("overlap", n))
            if blind and n <= 20000:
                r = blind[n-1]
                need((r["n"], r["cost"]) == (n, exact) and
                     {tuple(t) for t in r["roots"]} == {t[:3] for t in rr} and
                     r["n_roots"] == len(rr), ("blind roots", n))
                need(flags[1:] == tuple(r[x] for x in ("can_add", "can_multiply", "n_add", "n_mul",
                                                       "can_add_one", "must_add_one")), ("blind flags", n))
                compared[n] = (r["expression"], exact)
                stats["blind_roots"] += len(rr)
        else:
            need(rr == extra[n].roots, ("sparse evidence", n))
        if n == 1:
            choice = (1, "leaf", None, None, None, "1")
        elif exact is None:
            choice = (upper, "upper", None, None, None, extra[n].literal)
        else:
            op, x, y, _, _ = min(rr)
            choice = (exact, "dag", op, str(x), str(y), None)
        need(rep[1:] == choice, ("representative", n))
        check_arithmetic(n, exact, feat[1:17], rounding)
        links = tuple(price(t) for t in (n-1, n+1, 2*n, 3*n, n*n)) if exact else (None,)*5
        need(near[1:] == links, ("neighbours", n))
        if links[3] is not None:
            gap = links[3] - exact - 3
            need(gap <= 0, ("triple", n))
            stats["gaps"] += 1
            stats["sum_gap"] += gap
            stats["boundary_gap"] += int(n <= end < 3*n)
    need(key is None and not extras and sum(keys) == end, "coverage")
    sizes = spec["check"]["rows"]
    for table, expected in sizes.items():
        need(db.execute(f"SELECT count(*) FROM {table}").fetchone() == (expected,), table)
    need(stats["roots"] == sizes["root_splits"] and
         stats["peak"] == spec["check"]["dense"]["max_roots"], "stats")
    for view in ("cross_relations", "atlas"):
        result = db.execute(f"SELECT count(*), count(triple_gap), sum(triple_gap) FROM {view}").fetchone()
        need(result == (sizes["numbers"], stats["gaps"], stats["sum_gap"]), view)
    # Exercise A's real renderer only after fixing all expected data.
    sys.path.insert(0, str(a))
    import atlas
    for n, (b_text, cost) in compared.items():
        s = atlas.render(db, n)
        need(evaluate(b_text) == evaluate(s) == (n, cost), ("expression", n))
        stats["different_text"] += s != b_text
    if blind:
        need(len(compared) == 20000 and stats["blind_roots"] == 71467, "B1 extent")
    for n, entry in extra.items():
        need(parse(atlas.render(db, n))[0] == (n, entry.upper), ("literal", n))
    print(path.name, dict(stats), "rounding alerts", len(rounding), sorted(rounding)[:8], flush=True)


def run(a, work, rows):
    m = manifest(a)
    need(digest(rows) == B1_ROWS, "B1 file")
    blind = lines(rows)
    need(len(blind) == 20000, "B1 length")
    folder = work/"independent"
    need(digest(folder/"counts.bin") == COUNT_SHA, "counts")
    def prefix(name):
        with (folder/name).open("rb") as f:
            return f.read(1_000_001)
    independent = prefix("cost.bin"), prefix("flags.bin"), (folder/"counts.bin").read_bytes()
    ext = m["verification"]["oeis_prefix"]
    pairs = "".join(f'{r["n"]} {r["cost"]}\n' for r in blind[:ext["pairs"]])
    need(sha256(pairs.encode()).hexdigest() == ext["sha256"], "OEIS fingerprint")
    for name in ("p1", "p2", "combined", "100k", "1m"):
        path = work/name
        spec = m["runs"][name]
        for file, target in spec["files"].items():
            need((path/file).stat().st_size == target["bytes"] and digest(path/file) == target["sha256"],
                 (name, file))
        db = sqlite3.connect((path/"atlas.sqlite").as_uri()+"?mode=ro", uri=True)
        try:
            dataset(db, a, path, spec, independent, blind if name == "1m" else None)
        finally:
            db.close()


if __name__ == "__main__":
    run(*(Path(x).resolve() for x in sys.argv[1:]))

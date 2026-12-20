"""Reconstruct witnesses without A's parser. Classify every sparse conclusion."""
import csv
from collections import Counter
from dataclasses import dataclass, field
from hashlib import sha256
from pathlib import Path
import re
import sys

from audit_common import digest, inputs, lines, manifest, need, obj
from check_lower_b import EXP, RANK, ident
from check_wide import roots

PANEL_SHA = "c42c880d8a63e6fdd145ad311a30daf066cad45ed5745adcae19577af283ee91"


@dataclass
class Entry:
    upper: int
    basis: str
    scope: str = "PARTIAL"
    roots: set = field(default_factory=set)
    literal: str | None = None

    @property
    def exact(self):
        return None if self.scope == "UNKNOWN" else self.upper

    def bounds(self, n):
        if self.exact is not None:
            return self.exact, self.upper, self.upper
        l, h = 0, self.upper
        while h-l > 1:
            mid = (h+l)//2
            if 3**mid < n**3:
                l = mid
            else:
                h = mid
        need(h < self.upper and 3**(h-1) < n**3 <= 3**h, n)
        return None, self.upper, h


def parse(s):
    """Recursive descent by precedence, loop on chains, report every occurrence."""
    text = re.sub(r"[ \t\r\n]", "", s) + "$"
    pos = 0
    nodes = []

    def node(op, left, right):
        (x, i), (y, j) = sorted((left, right))
        n = x+y if op == "+" else x*y
        nodes.append((n, (op, x, y, i, j)))
        return n, i+j

    def atom():
        nonlocal pos
        token = text[pos]
        pos += 1
        if token == "1":
            return 1, 1
        need(token == "(", "missing atom")
        pair = chain("+")
        need(text[pos] == ")", "missing )")
        pos += 1
        return pair

    def chain(op):
        nonlocal pos
        def term():
            return atom() if op == "*" else chain("*")
        x = term()
        while text[pos] == op:
            pos += 1
            x = node(op, x, term())
        return x

    result = chain("+")
    need(pos == len(text)-1 and len(nodes)+1 == s.count("1") == result[1], "trailing token")
    return result, nodes


def build_recipe(r, seeds):
    k = r["start"]
    s = seeds[k]
    for step in r["steps"]:
        need(type(step) is int and step in (1, 2, 3), "step")
        if step == 1:
            s = f"(1+1)*({s})+1"
            k += 1
        else:
            power = "(1+1)" + "*(1+1)"*(k-1)
            factor = power+"+1" if step == 2 else f"({power})*({power}+1)+1"
            s = f"({s})*({factor})"
            k *= step
    need(r["tag"] == f"m{k}" and sha256(s.encode()).hexdigest() == r["sha256"], k)
    return s


def fermat(m):
    return "*".join("(" + "*".join(["(1+1)"]*(2**i)) + "+1)"
                    for i in range(6) if m & (2**i))


def reconstruct(a):
    rows = {}
    seeds = {1: "1", 2: "1+1+1"}
    costs = {}
    for q in lines(a/"lower.jsonl"):
        need(costs.setdefault(q["tag"], q["gt"]+1) == q["gt"]+1, q)
    used = set()

    def insert(text, n, k, locator):
        answer, nodes = parse(text)
        need(answer == (n, k), locator)
        for val, root in nodes:
            op, x, y, i, j = root
            entry = rows.setdefault(val, Entry(i+j, locator))
            need(y < val and entry.exact == i+j, (val, root))
            entry.roots.add(root)
            if val == n:
                entry.basis = locator

    witnesses = lines(a/"witnesses.jsonl")
    need(len(witnesses) == 128, "witness count")
    for pos, r in enumerate(witnesses, 1):
        tag, k = r["tag"], r["cost"]
        n = ident(tag)
        need(r["n"] == str(n) and type(k) is int, tag)
        basis = f"witnesses.jsonl:{pos} {tag}"
        if "steps" in r:
            text = build_recipe(r, seeds)
            need(pos > 61 and n not in rows and parse(text)[0] == (n, k), tag)
            rows[n] = Entry(k, basis, "UNKNOWN", literal=text)
            continue
        need(pos <= 61 and costs[tag] == k, tag)
        used.add(tag)
        if tag.startswith("m"):
            seeds.setdefault(int(tag[1:]), r["expression"])
        insert(r["expression"], n, k, basis+" + lower.jsonl#"+tag)
    need(used == set(costs) and costs["m64"] == 132, "pairing")
    for m in range(1, 64):
        term = fermat(m)
        need(parse(term)[0] == (ident(f"f{m}"), 2*m+m.bit_count()), m)
        if m < 63:
            term = f"({term})*({fermat(63-m)})"
        insert(term, ident("m64"), 132, f"lower.jsonl#m64 + complement mask {m}")
    n = ident("m67")
    need(rows[n].roots == {("+", 1, n-1, 1, 139)}, "observed M67")
    # Match A's label here. Independent admission below requires separate evidence.
    rows[n].scope = "ALL"
    rows[n].basis += " + nonunit replay m67, p, q"
    for n, r in rows.items():
        for op, x, y, i, j in r.roots:
            for z, k in ((x, i), (y, j)):
                need((1 if z == 1 else rows[z].exact) == k, ("child", n, z))
    with (a/"sparse.csv").open(newline="") as file:
        data = csv.reader(file)
        need(next(data) == "n c_exact upper_bound lower_bound root_scope known_roots basis".split(),
             "CSV header")
        for (n, r), row in zip(sorted(rows.items()), data, strict=True):
            c, u, l = r.bounds(n)
            need(row == [str(n), str(c or ""), str(u), str(l), r.scope, str(len(r.roots)),
                         r.basis], ("sparse.csv", n))
    return rows


def history(a, pr, early, work):
    inputs(a, pr, early)
    v = manifest(a)["verification"]
    for name in ("history.jsonl", "witnesses.jsonl"):
        need((a/name).read_bytes() == (work/"catalog"/name).read_bytes(), name)
    lower = lines(a/"lower.jsonl")
    files = lines(a/"proof-files.jsonl")
    need(len(lower) == 66 and len(files) == len(set(f["file"] for f in files)) == 132,
         "inventory")
    need(sum(r["records"] for r in lower) == v["lower"]["total_records_across_proofs"], "size")
    prefix = b"".join((a/"lower.jsonl").read_bytes().splitlines(True)[:15])
    need(sha256(prefix).hexdigest() == v["lower"]["checkpoint_prefix_sha256"], "resumption")
    runs = [r for s in v["proof_segments"] for r in s["checkpoints"]]
    need([(r["method"], r["tag"]) for r in lower] == [tuple(z[:2]) for z in runs], "sequence")
    old, rank, cover = {}, {}, {}
    for name, out in (("old", old), ("rank", rank), ("fermat", rank),
                      ("cover-a", cover), ("cover-b", cover), ("cover-f", cover)):
        for r in lines(pr/EXP/(name+".jsonl")):
            if "tag" in r:
                need(r["tag"] not in out, name)
                out[r["tag"]] = r
    need(len(old) == 4 and len(rank) == 14 and rank.keys() == cover.keys(), "PR13")
    tags = {"p", "q", *(f"m{k}" for k in range(20, 70)), *(f"f{k}" for k in range(64, 70))}
    required = {("rank/cover", t) for t in tags}
    required.update(("legacy/v2+strict", t) for t in old)
    required.update(("committed/v2+strict", f"m{k}") for k in (20, 24, 30, 40))
    claims = {}
    for i, r in enumerate(lower):
        tag, mode = r["tag"], r["method"]
        required.remove((mode, tag))
        n, k = ident(tag), r["gt"]+1
        need(r["n"] == str(n) and claims.setdefault(tag, k) == k and
             re.fullmatch("[0-9a-f]{64}", r["body_sha256"]), r)
        previous = None
        if mode == "rank/cover":
            names = [tag+".rank.gz", tag+".rank.bad.gz"]
            need(r["archived"] is (tag in rank) and 1 <= r["claims"] <= r["records"] and
                 r["raised"].startswith((f"open sum at {n},", f"open product at {n},")), r)
            if r["archived"]:
                previous = rank[tag]
                t = cover[tag]
                need((t["target"], t["gt"], t["records"], t["claims"], t["rejection"]) ==
                     (n, k-1, r["records"], r["claims"], r["raised"]), tag)
                if tag == "m67":
                    values = previous["nonunit"]
                    need((values["first"], values["last"], len(values["scores"]),
                          min(values["scores"]), t["min_nonunit"], r["min_nonunit"]) ==
                         (2, 124, 123, 141, 141, 141), values)
                    need((124*(n-124))**3 <= 3**140 < (125*(n-125))**3 and
                         ident("p")*ident("q") == n and claims["p"]+claims["q"] == 142, tag)
        else:
            need(r["raised"] == "rejected by v2 and strict", tag)
            if mode.startswith("legacy"):
                names = [tag+".old.gz", tag+".old.bad.gz"]
                previous = old[tag]
            else:
                names = ["k"+tag[1:]+s for s in (".jsonl.gz", ".raised.gz")]
        if previous:
            need((previous["n"], previous["v"], previous["records"], previous["body_sha256"]) ==
                 (n, k, r["records"], r["body_sha256"]), tag)
        for offset, name in enumerate(names):
            spec = files[2*i+offset]
            need(spec["file"] == name and spec["raised"] is bool(offset) and
                 spec["raw_bytes"] > 0 and re.fullmatch("[0-9a-f]{64}", spec["raw_sha256"]), name)
    need(not required, "coverage")
    hist = lines(a/"history.jsonl")
    need(len(hist) == 100, "history")
    for r in hist:
        tag, val = r["tag"], r["value"]
        n = ident(tag)
        need(r["n"] == str(n), r)
        if r["source"] == "main":
            expected = "CONJECTURE" if tag in ("m68", "m69") else "COMPUTATIONALLY VERIFIED"
            need(r["status"] == expected and (tag not in claims or val == claims[tag]), tag)
        elif "/certificates/" in r["source"]:
            kind, name = r["source"].split("/", 1)
            u = obj((pr if kind == "pr13" else a.parents[2])/name)
            need(parse(u["expression"])[0] == (n, val) and val >= claims[tag], tag)
    print("history", len(hist), "proof pairs", len(lower), "unique", len(claims),
          "records", sum(r["records"] for r in lower))
    return hist


def admit(a, pr, early, work, dest):
    hist = history(a, pr, early, work)
    rows = reconstruct(a)
    panel = work/"panel/panel.json"
    need(digest(panel) == PANEL_SHA and set(t for _, t, *_ in obj(panel)) == set(RANK), "panel")
    c = (work/"independent/cost.bin").read_bytes()
    need(sha256(c).hexdigest() == manifest(a)["runs"]["400m"]["files"]["cost.bin"]["sha256"], "c")
    for r in hist:
        n = int(r["n"])
        if n < len(c):
            need(c[n] == r["value"], r)
    scope = manifest(a)["scope"]["sparse_excluding_leaf"]
    exact = {n for n, r in rows.items() if r.exact is not None}
    need(scope == dict(distinct=len(rows), exact=len(exact), stored_roots=sum(len(r.roots) for r in rows.values()),
                       root_scope=dict(Counter(r.scope for r in rows.values())),
                       above_dense=sum(n > 10**6 for n in rows), above_compact=sum(n >= len(c) for n in rows),
                       exact_above_compact=sum(n >= len(c) for n in exact),
                       factored=sum(n < 2**70 for n in rows)), "manifest scope")
    reasons = {ident(t): "panel/"+t for t in RANK}
    hits = total = missing = 0
    for n, r in rows.items():
        if n < len(c):
            full = set(roots(n, c))
            need(c[n] == r.exact and r.roots <= full, ("overlap", n))
            reasons[n] = "DP"
            hits += 1
            total += len(r.roots)
            missing += int(r.roots < full)
    need((hits, total) == (324, 326), "overlap")
    # Every node has a verified upper tree. A verified optimal parent forces
    # both children of every displayed cost-attaining split to be optimal.
    for n in sorted(rows, reverse=True):
        if n in reasons:
            for _, x, y, _, _ in rows[n].roots:
                for z in (x, y):
                    if z > 1:
                        reasons.setdefault(z, "parent/"+str(n))
    with dest.open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["n", "independent_exact", "basis"])
        for n in sorted(rows):
            reason = reasons.get(n, "protocol" if n in exact else "bounds")
            out.writerow([str(n), rows[n].upper if n in reasons else "", reason])
    print("overlap", hits, total, "strict subsets", missing, "independent exact", len(reasons),
          "above 400M", len(reasons)-hits, "protocol only", len(exact)-len(reasons))
    print("index", digest(dest))


if __name__ == "__main__":
    admit(*(Path(x).resolve() for x in sys.argv[1:]))

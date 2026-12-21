#!/usr/bin/env python3
"""F5 audit: build tampered copies of a lean4export 3.x file (regression tests for checkers).

    python3 -I mutate_export.py EXPORT.ndjson OUTDIR

Writes OUTDIR/<mutation>.ndjson for each mutation below and prints one line per
file with the outcome every checker is expected to give.  The mutation `identity` rewrites the file
unchanged and must reproduce it byte for byte (a check of this script).  Every mutation keeps
the file syntactically valid; only its logical content changes.

  swap-proof   value of F5Audit.audit_E replaced by the proof of F5Audit.targetCx
               (a proof of a different proposition).
  retype       type of F5Audit.audit_E replaced by the constant F5Audit.TargetCx
               (the proof is kept, so the statement no longer matches it).
  drop-lemma   the record of F5Audit.isCx_iff (used by the main proof) is deleted.
  size-two     in F5Audit.Fm.size._f the leaf weight 1 is replaced by 2, i.e. the
               complexity semantics of the statement is changed.
  axiom-cheat  a new axiom F5Audit.cheat : F5Audit.TargetE is declared and
               F5Audit.audit_E is proved by it.
  sorry        F5Audit.audit_E is proved by sorryAx F5Audit.TargetE false
               (sorryAx is declared if the export does not already contain it).

Kernel-only checkers (leanchecker --from-export) have no axiom policy, so they are
expected to ACCEPT axiom-cheat and sorry: those two must be caught by an axiom
whitelist (nanoda), by con-leche/con-ron (which decline non-pinned axioms) and
by f5_scan.py.  Every other mutation must be rejected by every checker.
"""
import json
import sys
from pathlib import Path


class Stream:
    def __init__(self, path):
        self.lines = [json.loads(l) for l in open(path, encoding="utf-8")]
        self.names = {0: ()}
        self.name_id = {(): 0}
        self.max = {"in": 0, "il": 0, "ie": 0}
        for r in self.lines:
            for key in self.max:
                if key in r:
                    self.max[key] = max(self.max[key], r[key])
            if "in" in r:
                s = r.get("str") or r.get("num")
                comp = s["str"] if "str" in r else str(s["i"])
                self.names[r["in"]] = self.names[s["pre"]] + (comp,)
                self.name_id[self.names[r["in"]]] = r["in"]
        self.exprs = {r["ie"]: r for r in self.lines if "ie" in r}

    def nm(self, i):
        return ".".join(self.names[i])

    def decl_index(self, name):
        for idx, r in enumerate(self.lines):
            if "in" in r or "il" in r or "ie" in r or "meta" in r:
                continue
            (k, v), = r.items()
            if k == "inductive":
                if any(self.nm(t["name"]) == name for grp in ("types", "ctors", "recs") for t in v[grp]):
                    return idx
            elif self.nm(v["name"]) == name:
                return idx
        raise SystemExit("no declaration %s" % name)

    def decl(self, name):
        idx = self.decl_index(name)
        (k, v), = self.lines[idx].items()
        return idx, k, v

    def fresh(self, key):
        self.max[key] += 1
        return self.max[key]

    def name_rec(self, dotted, new):
        """Id of a dotted name, always appending fresh name records to `new`.

        An existing record for the same name may lie later in the stream than the
        insertion point, so it is never reused here; renumber() later merges the
        copies, keeping whichever occurs first.
        """
        pre = 0
        for comp in dotted.split("."):
            i = self.fresh("in")
            new.append({"in": i, "str": {"pre": pre, "str": comp}})
            pre = i
        return pre

    def expr_rec(self, node, new):
        i = self.fresh("ie")
        rec = dict(node)
        rec["ie"] = i
        new.append(rec)
        self.exprs[i] = rec
        return i

    def const(self, dotted, new, us=()):
        return self.expr_rec({"const": {"name": self.name_rec(dotted, new), "us": list(us)}}, new)

    def app(self, f, a, new):
        return self.expr_rec({"app": {"fn": f, "arg": a}}, new)

    def rewrite(self, root, pred, make, new):
        """Copy of expression `root` in which every node satisfying pred is replaced by make()."""
        memo = {}

        def go(i):
            if i in memo:
                return memo[i]
            e = self.exprs[i]
            if pred(e):
                memo[i] = make()
                return memo[i]
            out = i
            for key, fields in (("app", ("fn", "arg")), ("lam", ("type", "body")),
                                ("forallE", ("type", "body")), ("letE", ("type", "value", "body")),
                                ("proj", ("struct",))):
                if key in e:
                    sub = {f: go(e[key][f]) for f in fields}
                    if any(sub[f] != e[key][f] for f in fields):
                        node = dict(e[key])
                        node.update(sub)
                        out = self.expr_rec({key: node}, new)
            memo[i] = out
            return out
        return go(root)


def write(lines, path):
    with open(path, "w", encoding="utf-8") as fh:
        for r in lines:
            fh.write(json.dumps(r, separators=(",", ":"), sort_keys=True, ensure_ascii=False) + "\n")


def renumber(lines):
    """Renumber name, level and expression ids in stream order and merge duplicates.

    lean4export numbers each table consecutively in the order the records
    appear and never repeats a record; nanoda insists on both ("back-refs must
    be continuous", "attempted to insert duplicate Expr").  New records are
    inserted just before their first use, so one forward pass that maps old ids
    to fresh consecutive ids, dropping any record equal to an earlier one,
    keeps every reference valid.
    """
    nmap, lmap, emap = {0: 0}, {0: 0}, {}
    nxt = {"in": 1, "il": 1, "ie": 0}
    seen = {"in": {}, "il": {}, "ie": {}}

    def intern(r, key, idmap):
        old = r[key]
        body = {k: v for k, v in r.items() if k != key}
        sig = json.dumps(body, sort_keys=True, ensure_ascii=False)
        if sig in seen[key]:
            idmap[old] = seen[key][sig]
            return False
        idmap[old] = r[key] = seen[key][sig] = nxt[key]
        nxt[key] += 1
        return True
    N = lambda i: nmap[i]
    L = lambda i: lmap[i]
    E = lambda i: emap[i]
    out = []
    for r in lines:
        r = json.loads(json.dumps(r))
        if "in" in r:
            s = r.get("str") or r.get("num")
            s["pre"] = N(s["pre"])
            if not intern(r, "in", nmap):
                continue
        elif "il" in r:
            if "succ" in r:
                r["succ"] = L(r["succ"])
            for op in ("max", "imax"):
                if op in r:
                    r[op] = [L(x) for x in r[op]]
            if "param" in r:
                r["param"] = N(r["param"])
            if not intern(r, "il", lmap):
                continue
        elif "ie" in r:
            if "sort" in r:
                r["sort"] = L(r["sort"])
            if "const" in r:
                r["const"]["name"] = N(r["const"]["name"])
                r["const"]["us"] = [L(u) for u in r["const"]["us"]]
            if "app" in r:
                r["app"] = {"fn": E(r["app"]["fn"]), "arg": E(r["app"]["arg"])}
            for b in ("lam", "forallE", "letE"):
                if b in r:
                    f = r[b]
                    f["name"] = N(f["name"])
                    for x in ("type", "value", "body"):
                        if x in f:
                            f[x] = E(f[x])
            if "proj" in r:
                r["proj"]["typeName"] = N(r["proj"]["typeName"])
                r["proj"]["struct"] = E(r["proj"]["struct"])
            if "mdata" in r:
                raise SystemExit("renumber: mdata records are not supported")
            if not intern(r, "ie", emap):
                continue
        elif "meta" not in r:
            (k, v), = r.items()
            for d in ([v] if k != "inductive" else v["types"] + v["ctors"] + v["recs"]):
                d["name"] = N(d["name"])
                d["levelParams"] = [N(x) for x in d.get("levelParams", [])]
                for x in ("all", "ctors"):
                    if x in d:
                        d[x] = [N(y) for y in d[x]]
                if "induct" in d:
                    d["induct"] = N(d["induct"])
                for x in ("type", "value"):
                    if x in d:
                        d[x] = E(d[x])
                for rule in d.get("rules", []):
                    rule["ctor"] = N(rule["ctor"])
                    rule["rhs"] = E(rule["rhs"])
        out.append(r)
    return out


def mutate(src, kind):
    st = Stream(src)
    lines = st.lines
    if kind == "identity":
        pass
    elif kind == "swap-proof":
        idx, k, v = st.decl("F5Audit.audit_E")
        _, _, other = st.decl("F5Audit.targetCx")
        v["value"] = other["value"]
    elif kind == "retype":
        idx, k, v = st.decl("F5Audit.audit_E")
        new = []
        v["type"] = st.const("F5Audit.TargetCx", new)
        lines[idx:idx] = new
    elif kind == "drop-lemma":
        idx, k, v = st.decl("F5Audit.isCx_iff")
        del lines[idx]
    elif kind == "size-two":
        idx, k, v = st.decl("F5Audit.Fm.size._f")
        new = []
        v["value"] = st.rewrite(v["value"], lambda e: e.get("natVal") == "1",
                                lambda: st.expr_rec({"natVal": "2"}, new), new)
        if not new:
            raise SystemExit("size-two: literal 1 not found")
        lines[idx:idx] = new
    elif kind == "axiom-cheat":
        idx, k, v = st.decl("F5Audit.audit_E")
        new = []
        cheat = st.name_rec("F5Audit.cheat", new)
        new.append({"axiom": {"isUnsafe": False, "levelParams": [], "name": cheat, "type": v["type"]}})
        v["value"] = st.const("F5Audit.cheat", new)
        lines[idx:idx] = new
    elif kind == "sorry":
        idx, k, v = st.decl("F5Audit.audit_E")
        new = []
        have = ("sorryAx",) in st.name_id
        if not have:
            u = st.name_rec("u", new)
            lvl = st.fresh("il")
            new.append({"il": lvl, "param": u})
            sort_u = st.expr_rec({"sort": lvl}, new)
            bool_t = st.const("Bool", new)
            pi_inner = st.expr_rec({"forallE": {"binderInfo": "default", "name": st.name_rec("synthetic", new),
                                                "type": bool_t, "body": st.expr_rec({"bvar": 1}, new)}}, new)
            ty = st.expr_rec({"forallE": {"binderInfo": "default", "name": st.name_rec("α", new),
                                          "type": sort_u, "body": pi_inner}}, new)
            new.append({"axiom": {"isUnsafe": False, "levelParams": [u], "name": st.name_rec("sorryAx", new),
                                  "type": ty}})
        zero = 0  # level id 0 is the zero level
        f = st.expr_rec({"const": {"name": st.name_rec("sorryAx", new), "us": [zero]}}, new)
        v["value"] = st.app(st.app(f, v["type"], new), st.const("Bool.false", new), new)
        lines[idx:idx] = new
    else:
        raise SystemExit("unknown mutation %s" % kind)
    return renumber(lines)


EXPECT = {
    "identity": "byte-identical to the input; accept by all",
    "swap-proof": "reject by all",
    "retype": "reject by all",
    "drop-lemma": "reject by all",
    "size-two": "reject by all",
    "axiom-cheat": "reject by nanoda, con-leche, con-ron, f5_scan; leanchecker --from-export accepts",
    "sorry": "reject by nanoda, con-leche, con-ron, f5_scan; leanchecker --from-export accepts",
}


def main(argv):
    src, out = argv[0], Path(argv[1])
    out.mkdir(parents=True, exist_ok=True)
    kinds = argv[2:] or list(EXPECT)
    for kind in kinds:
        write(mutate(src, kind), out / (kind + ".ndjson"))
        print("%-12s %s" % (kind, EXPECT[kind]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

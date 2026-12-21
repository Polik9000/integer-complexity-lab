#!/usr/bin/env python3
"""F5 audit: independent reader for lean4export 3.x files (no Lean code involved).

Written for the F5 audit without reusing lean-cert/scripts/scan_export.py.

    python3 -I f5_scan.py EXPORT.ndjson --root NAME [--root NAME ...]
        [--allow-axioms a,b,c] [--type-is THM=CONST] [--show NAME ...]
        [--only-init NAME ...]

For the union of the dependency closures of the roots it reports:
  * the number of declarations, by kind;
  * every axiom (must be a subset of --allow-axioms);
  * every declaration not marked safe (unsafe/partial) -> failure;
  * every opaque declaration (listed, not a failure);
  * every theorem/definition whose name contains "sorry" or whose closure
    reaches sorryAx -> failure (sorryAx is an axiom, so also caught above).
--type-is THM=CONST checks that the type of THM is literally the constant CONST.
--show prints the type (and value for definitions) of a declaration as text,
reconstructed only from the export.
--fingerprint NAME prints a structural SHA-256 of the dependency closure of NAME
(types of every declaration, values of definitions and opaques, inductive
layouts and recursor rules; binder names and binder annotations ignored, so it
is invariant under alpha-renaming); --pin NAME=HEX additionally fails unless the
fingerprint equals HEX.
--only-init NAME checks that the closure of NAME (type and value) contains no
constant from the namespaces IntegerComplexity or F5Audit other than NAME's own
F5Audit helpers listed in the closure, i.e. the statement is free of audited code.
Exit code 0 iff every check passes.
"""
import hashlib
import json
import sys
from collections import Counter


class Export:
    def __init__(self, path):
        self.names = {0: ()}
        self.levels = {}
        self.exprs = {}
        self.decls = {}
        self.kind = {}
        self.meta = None
        with open(path, encoding="utf-8") as fh:
            for ln in fh:
                r = json.loads(ln)
                if "meta" in r:
                    self.meta = r["meta"]
                elif "in" in r:
                    s = r.get("str") or r.get("num")
                    comp = s["str"] if "str" in r else str(s["i"])
                    self.names[r["in"]] = self.names[s["pre"]] + (comp,)
                elif "il" in r:
                    self.levels[r["il"]] = r
                elif "ie" in r:
                    self.exprs[r["ie"]] = r
                else:
                    (k, v), = r.items()
                    self._add_decl(k, v)

    def nm(self, i):
        return ".".join(self.names[i])

    def _add_decl(self, k, v):
        if k == "inductive":
            for t in v["types"]:
                self.decls[self.nm(t["name"])] = ("inductType", t)
            for c in v["ctors"]:
                self.decls[self.nm(c["name"])] = ("ctor", c)
            for rc in v["recs"]:
                self.decls[self.nm(rc["name"])] = ("rec", rc)
        else:
            self.decls[self.nm(v["name"])] = (k, v)

    # ---- constants used by an expression (iterative, memoised per call) ----
    def consts(self, root):
        out, seen, todo = set(), set(), [root]
        while todo:
            i = todo.pop()
            if i in seen:
                continue
            seen.add(i)
            e = self.exprs[i]
            if "const" in e:
                out.add(self.nm(e["const"]["name"]))
            elif "app" in e:
                todo += [e["app"]["fn"], e["app"]["arg"]]
            elif "lam" in e:
                todo += [e["lam"]["type"], e["lam"]["body"]]
            elif "forallE" in e:
                todo += [e["forallE"]["type"], e["forallE"]["body"]]
            elif "letE" in e:
                todo += [e["letE"]["type"], e["letE"]["value"], e["letE"]["body"]]
            elif "proj" in e:
                out.add(self.nm(e["proj"]["typeName"]))
                todo.append(e["proj"]["struct"])
            elif "mdata" in e:
                todo.append(e["mdata"]["expr"])
        return out

    def deps(self, name):
        k, v = self.decls[name]
        es = [v["type"]]
        extra = set()
        if k in ("def", "thm", "opaque"):
            es.append(v["value"])
        if k == "inductType":
            extra |= {self.nm(c) for c in v["ctors"]} | {self.nm(a) for a in v["all"]}
        if k == "ctor":
            extra.add(self.nm(v["induct"]))
        if k == "rec":
            extra |= {self.nm(a) for a in v["all"]}
            es += [r["rhs"] for r in v["rules"]]
        s = set(extra)
        for e in es:
            s |= self.consts(e)
        return s

    def closure(self, roots):
        seen, todo = set(), list(roots)
        while todo:
            n = todo.pop()
            if n in seen:
                continue
            if n not in self.decls:
                raise SystemExit("FAIL: %s is referenced but not declared in the export" % n)
            seen.add(n)
            todo += [d for d in self.deps(n) if d not in seen]
        return seen

    # ---- structural fingerprint ----
    def lvl_key(self, i):
        if i == 0:
            return "z"
        r = self.levels[i]
        if "succ" in r:
            return "s(%s)" % self.lvl_key(r["succ"])
        for op in ("max", "imax"):
            if op in r:
                return "%s(%s,%s)" % ((op,) + tuple(self.lvl_key(x) for x in r[op]))
        return "p(%s)" % self.nm(r["param"])

    def expr_hash(self, root, memo):
        """Hash of an expression, computed bottom-up without recursion."""
        stack = [root]
        while stack:
            i = stack[-1]
            if i in memo:
                stack.pop()
                continue
            e = self.exprs[i]
            kids = []
            if "app" in e:
                kids = [e["app"]["fn"], e["app"]["arg"]]
            elif "lam" in e or "forallE" in e:
                f = e.get("lam") or e.get("forallE")
                kids = [f["type"], f["body"]]
            elif "letE" in e:
                kids = [e["letE"]["type"], e["letE"]["value"], e["letE"]["body"]]
            elif "proj" in e:
                kids = [e["proj"]["struct"]]
            elif "mdata" in e:
                kids = [e["mdata"]["expr"]]
            todo = [k for k in kids if k not in memo]
            if todo:
                stack += todo
                continue
            stack.pop()
            if "bvar" in e:
                key = "B%d" % e["bvar"]
            elif "sort" in e:
                key = "S" + self.lvl_key(e["sort"])
            elif "const" in e:
                key = "C%s{%s}" % (self.nm(e["const"]["name"]),
                                   ",".join(self.lvl_key(u) for u in e["const"]["us"]))
            elif "natVal" in e:
                key = "N" + str(e["natVal"])
            elif "strVal" in e:
                key = "T" + json.dumps(e["strVal"])
            elif "app" in e:
                key = "A"
            elif "lam" in e:
                key = "L"
            elif "forallE" in e:
                key = "P"
            elif "letE" in e:
                key = "D"
            elif "proj" in e:
                key = "J%s.%d" % (self.nm(e["proj"]["typeName"]), e["proj"]["idx"])
            elif "mdata" in e:
                memo[i] = memo[kids[0]]
                continue
            else:
                raise SystemExit("FAIL unknown expression node %s" % e)
            memo[i] = hashlib.sha256((key + "|" + "|".join(memo[k] for k in kids)).encode()).hexdigest()
        return memo[root]

    def fingerprint(self, name):
        memo, h = {}, hashlib.sha256()
        for n in sorted(self.closure([name])):
            k, v = self.decls[n]
            parts = [k, n, ",".join(self.nm(x) for x in v.get("levelParams", [])),
                     self.expr_hash(v["type"], memo)]
            if k in ("def", "opaque"):
                parts.append(self.expr_hash(v["value"], memo))
            if k == "def":
                parts.append(v.get("safety", ""))
            if k == "inductType":
                parts += [str(v[x]) for x in ("numParams", "numIndices", "isRec", "isUnsafe")]
                parts += [self.nm(c) for c in v["ctors"]]
            if k == "ctor":
                parts += [str(v[x]) for x in ("cidx", "numParams", "numFields")]
            if k == "rec":
                parts += [str(v[x]) for x in ("numParams", "numIndices", "numMotives", "numMinors", "k")]
                for r in v["rules"]:
                    parts += [self.nm(r["ctor"]), str(r["nfields"]), self.expr_hash(r["rhs"], memo)]
            if k == "quot":
                parts.append(v["kind"])
            h.update(("\x1e".join(parts) + "\x1f").encode())
        return h.hexdigest()

    # ---- printing ----
    INFIX = {"HAdd.hAdd": "+", "HMul.hMul": "*", "HSub.hSub": "-", "HPow.hPow": "^",
             "LE.le": "≤", "LT.lt": "<", "Eq": "=", "Dvd.dvd": "∣", "And": "∧", "Or": "∨", "Iff": "↔"}

    def show(self, i, ctx=(), depth=0):
        e = self.exprs[i]
        if "bvar" in e:
            b = e["bvar"]
            return ctx[-1 - b] if b < len(ctx) else "#%d" % b
        if "sort" in e:
            return "Sort(%s)" % self.lvl(e["sort"])
        if "const" in e:
            return self.nm(e["const"]["name"])
        if "natVal" in e:
            return str(e["natVal"])
        if "strVal" in e:
            return json.dumps(e["strVal"])
        if "forallE" in e or "lam" in e:
            key = "forallE" if "forallE" in e else "lam"
            f = e[key]
            x = self.nm(f["name"]) or "_"
            if x in ctx:
                x = x + "'" * (ctx.count(x) + 1)
            ty = self.show(f["type"], ctx, depth)
            body = self.show(f["body"], ctx + (x,), depth)
            if key == "forallE":
                body_uses = self._uses_bvar0(f["body"])
                if not body_uses:
                    return "(%s → %s)" % (ty, body)
                br = {"implicit": "{}", "instImplicit": "[]", "strictImplicit": "⦃⦄"}.get(f["binderInfo"], "()")
                return "(∀ %s%s : %s%s, %s)" % (br[0], x, ty, br[1], body)
            return "(fun %s : %s => %s)" % (x, ty, body)
        if "letE" in e:
            f = e["letE"]
            x = self.nm(f["name"])
            return "(let %s := %s; %s)" % (x, self.show(f["value"], ctx), self.show(f["body"], ctx + (x,)))
        if "proj" in e:
            p = e["proj"]
            return "%s.%d" % (self.show(p["struct"], ctx), p["idx"] + 1)
        if "app" in e:
            fn, args = i, []
            while "app" in self.exprs[fn]:
                args.append(self.exprs[fn]["app"]["arg"])
                fn = self.exprs[fn]["app"]["fn"]
            args.reverse()
            f = self.exprs[fn]
            head = self.nm(f["const"]["name"]) if "const" in f else None
            sa = [self.show(a, ctx) for a in args]
            if head in self.INFIX and len(args) >= 2:
                return "(%s %s %s)" % (sa[-2], self.INFIX[head], sa[-1])
            if head == "OfNat.ofNat" and len(args) == 3:
                return sa[1]
            if head == "Not" and len(args) == 1:
                return "¬%s" % sa[0]
            if head == "Exists" and len(args) == 2 and "lam" in self.exprs[args[1]]:
                f = self.exprs[args[1]]["lam"]
                x = self.nm(f["name"]) or "_"
                return "(∃ %s : %s, %s)" % (x, self.show(f["type"], ctx), self.show(f["body"], ctx + (x,)))
            if head == "Nat.cast" and len(args) == 3:
                return "↑%s" % sa[2]
            return "(%s %s)" % (self.show(fn, ctx), " ".join(sa))
        return "?"

    def lvl(self, i):
        if i == 0:
            return "0"
        r = self.levels[i]
        if "succ" in r:
            return "%s+1" % self.lvl(r["succ"])
        if "max" in r:
            return "max(%s,%s)" % tuple(self.lvl(x) for x in r["max"])
        if "imax" in r:
            return "imax(%s,%s)" % tuple(self.lvl(x) for x in r["imax"])
        if "param" in r:
            return self.nm(r["param"])
        return "?"

    def _uses_bvar0(self, i, d=0, memo=None):
        if memo is None:
            memo = {}
        key = (i, d)
        if key in memo:
            return memo[key]
        e = self.exprs[i]
        r = False
        if "bvar" in e:
            r = e["bvar"] == d
        elif "app" in e:
            r = self._uses_bvar0(e["app"]["fn"], d, memo) or self._uses_bvar0(e["app"]["arg"], d, memo)
        elif "forallE" in e or "lam" in e:
            f = e.get("forallE") or e.get("lam")
            r = self._uses_bvar0(f["type"], d, memo) or self._uses_bvar0(f["body"], d + 1, memo)
        elif "letE" in e:
            f = e["letE"]
            r = (self._uses_bvar0(f["type"], d, memo) or self._uses_bvar0(f["value"], d, memo)
                 or self._uses_bvar0(f["body"], d + 1, memo))
        elif "proj" in e:
            r = self._uses_bvar0(e["proj"]["struct"], d, memo)
        memo[key] = r
        return r


def main(argv):
    path, roots, allow, type_is, show, only_init, fps = argv[0], [], None, [], [], [], []
    i = 1
    while i < len(argv):
        a = argv[i]
        if a == "--root":
            roots.append(argv[i + 1]); i += 2
        elif a == "--allow-axioms":
            allow = set(x for x in argv[i + 1].split(",") if x); i += 2
        elif a == "--type-is":
            type_is.append(argv[i + 1].split("=")); i += 2
        elif a == "--show":
            show.append(argv[i + 1]); i += 2
        elif a == "--fingerprint":
            fps.append((argv[i + 1], None)); i += 2
        elif a == "--pin":
            fps.append(tuple(argv[i + 1].split("=", 1))); i += 2
        elif a == "--only-init":
            only_init.append(argv[i + 1]); i += 2
        else:
            raise SystemExit("bad argument %s" % a)
    ex = Export(path)
    bad = 0
    print("export: %s, %d names, %d exprs, %d declarations" % (
        ex.meta and ex.meta.get("exporter"), len(ex.names), len(ex.exprs), len(ex.decls)))
    cl = ex.closure(roots)
    kinds = Counter(ex.decls[n][0] for n in cl)
    print("closure of %s: %d declarations %s" % (roots, len(cl), dict(sorted(kinds.items()))))
    axioms = sorted(n for n in cl if ex.decls[n][0] == "axiom")
    print("axioms in closure: %s" % axioms)
    if allow is not None and not set(axioms) <= allow:
        print("FAIL axioms outside %s: %s" % (sorted(allow), sorted(set(axioms) - allow))); bad += 1
    unsafe = []
    for n in cl:
        k, v = ex.decls[n]
        if v.get("isUnsafe") or v.get("safety", "safe") != "safe":
            unsafe.append((n, v.get("safety", "unsafe")))
    if unsafe:
        print("FAIL non-safe declarations: %s" % unsafe[:20]); bad += 1
    else:
        print("non-safe declarations in closure: none")
    opaques = sorted(n for n in cl if ex.decls[n][0] == "opaque")
    print("opaque declarations in closure: %s" % opaques)
    sorries = sorted(n for n in cl if "sorry" in n.lower())
    if sorries:
        print("FAIL sorry-like names: %s" % sorries); bad += 1
    for thm, const in type_is:
        k, v = ex.decls[thm]
        e = ex.exprs[v["type"]]
        got = ex.nm(e["const"]["name"]) if "const" in e else None
        if got == const:
            print("OK   type of %s is the constant %s" % (thm, const))
        else:
            print("FAIL type of %s is %s, expected constant %s" % (thm, ex.show(v["type"]), const)); bad += 1
    for n in only_init:
        sub = ex.closure([n])
        foreign = sorted(m for m in sub if m.startswith("IntegerComplexity."))
        ours = sorted(m for m in sub if m.startswith("F5Audit."))
        if foreign:
            print("FAIL %s depends on audited declarations: %s" % (n, foreign[:10])); bad += 1
        else:
            print("OK   %s: closure of %d declarations, none from IntegerComplexity; own: %s" % (n, len(sub), ours))
    for n, want in fps:
        got = ex.fingerprint(n)
        if want is None:
            print("fingerprint %s %s" % (n, got))
        elif got == want:
            print("OK   fingerprint of %s matches the pin %s" % (n, want))
        else:
            print("FAIL fingerprint of %s is %s, pinned %s" % (n, got, want)); bad += 1
    for n in show:
        k, v = ex.decls[n]
        print("---- %s (%s)\n  type : %s" % (n, k, ex.show(v["type"])))
        if k == "def":
            print("  value: %s" % ex.show(v["value"]))
        if k == "inductType":
            for c in v["ctors"]:
                cn = ex.nm(c)
                print("  ctor %s : %s" % (cn, ex.show(ex.decls[cn][1]["type"])))
    print("f5_scan: %s" % ("OK" if bad == 0 else "FAILED"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

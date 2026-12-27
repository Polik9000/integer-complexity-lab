#!/usr/bin/env python3
"""Print a declaration's type/value from a lean4export NDJSON file with raw
de Bruijn indices (#k), so binder shadowing in pretty printers cannot mislead.
Usage: rawpp.py FILE NAME [type|value] [maxdepth]"""
import json, sys
path, target = sys.argv[1], sys.argv[2]
field = sys.argv[3] if len(sys.argv) > 3 else "value"
maxd = int(sys.argv[4]) if len(sys.argv) > 4 else 40
names = {0: None}; exprs = {}; decl = None
def nm(i):
    parts = []
    while i:
        p = names[i]; parts.append(str(p[1])); i = p[0]
    return ".".join(reversed(parts))
for line in open(path, encoding="utf-8"):
    o = json.loads(line)
    if "in" in o:
        names[o["in"]] = (o["str"]["pre"], o["str"]["str"]) if "str" in o else (o["num"]["pre"], o["num"]["i"])
    elif "ie" in o:
        exprs[o.pop("ie")] = o
    elif "def" in o or "thm" in o or "opaque" in o:
        (k, v), = o.items()
        if nm(v["name"]) == target: decl = v
if decl is None: sys.exit("not found")
def pp(ie, d=0):
    if d > maxd: return "…"
    (t, b), = exprs[ie].items()
    if t == "bvar": return f"#{b}"
    if t == "const": return nm(b["name"])
    if t == "natVal": return b
    if t == "sort": return f"Sort[{b}]"
    if t == "app":
        f, args = ie, []
        while list(exprs[f])[0] == "app":
            args.append(exprs[f]["app"]["arg"]); f = exprs[f]["app"]["fn"]
        return "(" + " ".join([pp(f, d+1)] + [pp(a, d+1) for a in reversed(args)]) + ")"
    if t in ("lam", "forallE"):
        sym = "λ" if t == "lam" else "∀"
        return f"({sym} {nm(b['name'])} : {pp(b['type'], d+1)}, {pp(b['body'], d+1)})"
    if t == "proj": return f"{pp(b['struct'], d+1)}.{b['idx']}"
    return t
print(pp(decl[field]))

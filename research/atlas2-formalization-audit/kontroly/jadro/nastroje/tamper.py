#!/usr/bin/env python3
"""Negative control for external Lean checkers: tamper one declaration in a
lean4export NDJSON (format 3.1.x) file and write a new, well-formed file.

The tampered declaration must be the LAST line of the file (export it alone:
`lean4export Mod -- Name` puts the requested constant after its dependencies).
New expression nodes are hash-consed against the existing ones (the format
forbids duplicates) and inserted right before that last line, so all back
references stay continuous.

Modes:
  nat   : in the declaration's TYPE, replace the k-th (DFS order, default 1st)
          Nat literal n by n+1 (or by --to). Proof is kept unchanged.
  value : replace the declaration's VALUE (proof) by the expression `Sort 0`
          (i.e. `Prop`), which has type `Type`, not the theorem statement.
  swap  : in the declaration's TYPE, swap the last two arguments of the k-th
          (DFS order) application of constant CONST, e.g. `LE.le a b` -> `LE.le b a`;
          the statement stays well-typed but the proof no longer matches it.
Usage: tamper.py IN OUT NAME nat [k] [--to N] [--all] | tamper.py IN OUT NAME value
       tamper.py IN OUT NAME swap CONST [k]
"""
import json, sys

src, dst, target, mode = sys.argv[1:5]
rest = sys.argv[5:]
to_val = None
all_occ = "--all" in rest
if all_occ: rest.remove("--all")
if "--to" in rest:
    i = rest.index("--to"); to_val = rest[i + 1]; del rest[i:i + 2]
occ = int(rest[0]) if rest and rest[0].isdigit() else 1

lines = open(src, encoding="utf-8").read().splitlines()
names = {0: None}
exprs = {}        # ie -> payload dict (without "ie")
key2ie = {}       # canonical payload -> ie
def nm(i):
    parts = []
    while i:
        p = names[i]; parts.append(str(p[1])); i = p[0]
    return ".".join(reversed(parts))
for ln in lines[:-1]:
    o = json.loads(ln)
    if "in" in o:
        names[o["in"]] = (o["str"]["pre"], o["str"]["str"]) if "str" in o else (o["num"]["pre"], o["num"]["i"])
    elif "ie" in o:
        ie = o.pop("ie"); exprs[ie] = o
        key2ie[json.dumps(o, sort_keys=True)] = ie
last = json.loads(lines[-1])
(kind, decl), = last.items()
if kind not in ("thm", "def", "opaque") or nm(decl["name"]) != target:
    sys.exit(f"last line is {kind} {nm(decl.get('name', 0)) if 'name' in decl else '?'}, expected {target}")
new_lines = []
next_ie = max(exprs) + 1 if exprs else 0
def mk(payload):
    global next_ie
    k = json.dumps(payload, sort_keys=True)
    if k in key2ie:
        return key2ie[k]
    ie = next_ie; next_ie += 1
    exprs[ie] = payload; key2ie[k] = ie
    o = dict(payload); o["ie"] = ie
    new_lines.append(json.dumps(o, separators=(",", ":"), ensure_ascii=False))
    return ie

if mode == "nat" and all_occ:
    # find the value of the k-th literal, then replace every literal with that value
    seen = []; vis = set()
    def find(ie):
        if ie in vis or len(seen) >= occ: return
        vis.add(ie)
        (tag, body), = exprs[ie].items()
        if tag == "natVal": seen.append(int(body)); return
        for key in ("fn", "arg", "type", "value", "body", "struct", "expr"):
            if isinstance(body, dict) and key in body: find(body[key])
    find(decl["type"])
    if len(seen) < occ: sys.exit(f"no Nat literal #{occ} in the type of {target}")
    old = seen[occ - 1]; new = int(to_val) if to_val is not None else old + 1
    memo = {}; count = [0]
    def walk_all(ie):
        if ie in memo: return memo[ie]
        (tag, body), = exprs[ie].items()
        r = ie
        if tag == "natVal":
            if int(body) == old: r = mk({"natVal": str(new)}); count[0] += 1
        elif tag in ("app", "lam", "forallE", "letE", "proj", "mdata"):
            nb = dict(body); ch = False
            for key in ("fn", "arg", "type", "value", "body", "struct", "expr"):
                if key in body:
                    v = walk_all(body[key]); ch |= v != body[key]; nb[key] = v
            if ch: r = mk({tag: nb})
        memo[ie] = r; return r
    decl["type"] = walk_all(decl["type"])
    desc = f"all type literals {old} -> {new} ({count[0]} occurrence(s) in the DAG)"
elif mode == "nat":
    counter = [0]
    changed = []
    def walk(ie):
        # returns new ie (rebuilt only along the path to the changed literal)
        if counter[0] >= occ:
            return ie
        e = exprs[ie]
        (tag, body), = e.items()
        if tag == "natVal":
            counter[0] += 1
            if counter[0] == occ:
                old = int(body)
                new = int(to_val) if to_val is not None else old + 1
                changed.append((old, new))
                return mk({"natVal": str(new)})
            return ie
        if tag == "app":
            f = walk(body["fn"]); a = walk(body["arg"])
            if (f, a) == (body["fn"], body["arg"]): return ie
            return mk({"app": {"fn": f, "arg": a}})
        if tag in ("lam", "forallE"):
            t = walk(body["type"]); b = walk(body["body"])
            if (t, b) == (body["type"], body["body"]): return ie
            nb = dict(body); nb["type"] = t; nb["body"] = b
            return mk({tag: nb})
        if tag == "letE":
            t = walk(body["type"]); v = walk(body["value"]); b = walk(body["body"])
            if (t, v, b) == (body["type"], body["value"], body["body"]): return ie
            nb = dict(body); nb.update(type=t, value=v, body=b)
            return mk({tag: nb})
        if tag == "proj":
            s = walk(body["struct"])
            if s == body["struct"]: return ie
            nb = dict(body); nb["struct"] = s
            return mk({tag: nb})
        if tag == "mdata":
            s = walk(body["expr"])
            if s == body["expr"]: return ie
            nb = dict(body); nb["expr"] = s
            return mk({tag: nb})
        return ie
    new_type = walk(decl["type"])
    if not changed:
        sys.exit(f"no Nat literal #{occ} in the type of {target}")
    decl["type"] = new_type
    desc = f"type literal #{occ}: {changed[0][0]} -> {changed[0][1]}"
elif mode == "value":
    if "value" not in decl:
        sys.exit("declaration has no value")
    decl["value"] = mk({"sort": 0})
    desc = "value replaced by Sort 0"
elif mode == "swap":
    # arguments: swap CONST [k]
    args_ = sys.argv[5:]
    const_name = args_[0]
    k = int(args_[1]) if len(args_) > 1 and args_[1].isdigit() else 1
    count = [0]; done = []
    def spine(ie):
        args = []
        while True:
            (tag, body), = exprs[ie].items()
            if tag != "app": return ie, list(reversed(args))
            args.append(body["arg"]); ie = body["fn"]
    def rebuild(head, args):
        cur = head
        for a in args: cur = mk({"app": {"fn": cur, "arg": a}})
        return cur
    def walk_swap(ie):
        if done: return ie
        (tag, body), = exprs[ie].items()
        if tag == "app":
            head, args = spine(ie)
            (htag, hbody), = exprs[head].items()
            if htag == "const" and nm(hbody["name"]) == const_name and len(args) >= 2:
                count[0] += 1
                if count[0] == k:
                    done.append((args[-2], args[-1]))
                    return rebuild(head, args[:-2] + [args[-1], args[-2]])
            new = [walk_swap(a) for a in args]
            return ie if new == args else rebuild(head, new)
        nb = dict(body) if isinstance(body, dict) else body; ch = False
        if tag in ("lam", "forallE", "letE", "proj", "mdata"):
            for key in ("type", "value", "body", "struct", "expr"):
                if key in body:
                    v = walk_swap(body[key]); ch |= v != body[key]; nb[key] = v
        return mk({tag: nb}) if ch else ie
    decl["type"] = walk_swap(decl["type"])
    if not done: sys.exit(f"no occurrence #{k} of {const_name} with >= 2 args in the type")
    desc = f"swapped the last two arguments of occurrence #{k} of {const_name} (expr {done[0][0]} <-> {done[0][1]})"
else:
    sys.exit("unknown mode")

with open(dst, "w", encoding="utf-8") as f:
    for ln in lines[:-1]:
        f.write(ln + "\n")
    for ln in new_lines:
        f.write(ln + "\n")
    f.write(json.dumps({kind: decl}, separators=(",", ":"), ensure_ascii=False) + "\n")
print(f"tampered {target}: {desc}; {len(new_lines)} new expression node(s)")

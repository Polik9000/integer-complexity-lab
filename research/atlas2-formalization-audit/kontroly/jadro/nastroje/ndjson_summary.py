#!/usr/bin/env python3
"""Summarize a lean4export NDJSON (format 3.1.x) file without trusting it.
Prints: format meta, number of declarations per kind, list of axioms, and
whether each requested target name is present (and as which kind).
Usage: ndjson_summary.py FILE [target names...]"""
import json, sys
path = sys.argv[1]
targets = sys.argv[2:]
names = {0: None}
kinds = {}
axioms = []
decl_kind = {}
meta = None
def nm(i):
    parts = []
    while i:
        p = names[i]
        parts.append(p[1])
        i = p[0]
    return ".".join(str(x) for x in reversed(parts))
with open(path, encoding="utf-8") as f:
    for line in f:
        o = json.loads(line)
        if "meta" in o:
            meta = o["meta"]; continue
        if "in" in o:
            if "str" in o: names[o["in"]] = (o["str"]["pre"], o["str"]["str"])
            else: names[o["in"]] = (o["num"]["pre"], o["num"]["i"])
            continue
        if "il" in o or "ie" in o:
            continue
        (k, v), = o.items()
        if k == "inductive":
            for sub, key in (("types", "inductive"), ("ctors", "ctor"), ("recs", "rec")):
                for d in v[sub]:
                    kinds[key] = kinds.get(key, 0) + 1
                    decl_kind[nm(d["name"])] = key
            continue
        kinds[k] = kinds.get(k, 0) + 1
        n = nm(v["name"])
        decl_kind[n] = k
        if k == "axiom":
            axioms.append(n)
        if k in ("def", "opaque") and v.get("safety", "safe") != "safe" or v.get("isUnsafe"):
            print(f"WARNING unsafe/partial declaration: {n}")
print("meta:", json.dumps(meta))
print("declarations:", sum(kinds.values()), json.dumps(kinds, sort_keys=True))
print("axioms:", sorted(axioms))
missing = 0
for t in targets:
    k = decl_kind.get(t)
    print(f"target {t}: {k if k else 'MISSING'}")
    missing += k is None
sys.exit(1 if missing else 0)

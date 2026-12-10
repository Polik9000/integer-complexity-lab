#!/usr/bin/env python3
"""scan_export.py EXPORT.ndjson [--expect-axioms a,b,c] [--target-def NAME N B]
Independent scan of a lean4export 3.x file (no Lean code involved): lists every axiom declaration by name, rejects
any `isUnsafe: true` declaration, and with --target-def checks that NAME is a definition whose value is literally
`IntegerComplexity.LowerBound (OfNat.ofNat Nat N (instOfNatNat N)) (OfNat.ofNat Nat B (instOfNatNat B))`.
Exit 0 iff all checks pass. EXP-0007 (Lean specialist round 2: the nanoda printer error leaves its axiom report empty)."""
import json, sys


def main(argv):
    path = argv[0]
    expect = None
    target = None
    i = 1
    while i < len(argv):
        if argv[i] == "--expect-axioms":
            expect = set(argv[i + 1].split(",")); i += 2
        elif argv[i] == "--target-def":
            target = (argv[i + 1], int(argv[i + 2]), int(argv[i + 3])); i += 4
        else:
            raise SystemExit("bad argument %s" % argv[i])
    names, exprs, decls, bad = {0: ()}, {}, [], 0
    with open(path) as fh:
        for ln in fh:
            r = json.loads(ln)
            if "in" in r:
                s = r.get("str") or r.get("num")
                pre = names[s["pre"]]
                names[r["in"]] = pre + (str(s.get("str", s.get("i"))),)
            elif "ie" in r:
                exprs[r["ie"]] = r
            else:
                decls.append(r)
    nm = lambda i: ".".join(names[i])
    axioms, unsafe = set(), []
    defs = {}
    for d in decls:
        for kind, v in d.items():
            if not isinstance(v, dict):
                continue
            if v.get("isUnsafe") or v.get("safety") == "unsafe":
                unsafe.append(nm(v["name"]) if "name" in v else kind)
            if kind == "axiom":
                axioms.add(nm(v["name"]))
            if kind == "def" and "name" in v:
                defs[nm(v["name"])] = v
    print("axioms in export: %s" % sorted(axioms))
    if unsafe:
        print("FAIL unsafe declarations: %s" % unsafe[:10]); bad += 1
    if expect is not None and axioms != expect:
        print("FAIL axiom set %s, expected exactly %s" % (sorted(axioms), sorted(expect))); bad += 1

    def show(i):
        e = exprs[i]
        if "const" in e:
            return nm(e["const"]["name"])
        if "app" in e:
            return "(%s %s)" % (show(e["app"]["fn"]), show(e["app"]["arg"]))
        if "natVal" in e:
            return str(e["natVal"])
        if "lit" in e:
            v = e["lit"]
            return str(v.get("natVal", v))
        return "?" + ",".join(k for k in e if k != "ie")
    if target:
        t, N, B = target
        if t not in defs:
            print("FAIL %s is not a definition in the export" % t); bad += 1
        else:
            got = show(defs[t]["value"])
            num = lambda n: "((OfNat.ofNat Nat) %d) (instOfNatNat %d))" % (n, n)
            want = "((IntegerComplexity.LowerBound (((OfNat.ofNat Nat) %d) (instOfNatNat %d))) (((OfNat.ofNat Nat) %d) (instOfNatNat %d)))" % (N, N, B, B)
            if got != want:
                print("FAIL %s := %s\n     expected %s" % (t, got, want)); bad += 1
            else:
                print("OK   %s := LowerBound %d %d (read from the export)" % (t, N, B))
    print("scan: %s" % ("OK" if bad == 0 else "FAILED"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Reconcile the pinned catalogues without trusting 'exact' fields or PR status."""
import ast
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile
import time

from core import CV, ROOT, digest, encode, natural, parse, require
from replay import EXP, check_pins, read
from algorithms.expression import to_lean
from certificates.verify import verify

PILOT = "experiments/EXP-0002-exact-mersenne-pilot/results_k20-61.jsonl"
INDEP = "experiments/EXP-0003-independent-verification"
LATE = "experiments/EXP-0008-mersenne-k62plus"
EARLY = "research/sparse-exponents/B-constructions/early.json"


def indexed(path, lo, hi):
    data = read(path)
    require([r["k"] for r in data] == list(range(lo, hi+1)), ("range", path))
    return {r["k"]: r for r in data}


def checked(expression, n, v):
    parse(expression, n, v)
    with tempfile.TemporaryDirectory() as work:
        path = Path(work)/"witness.json"
        path.write_text(encode(dict(id="audit", n=str(n), ones=v, expression=expression)))
        ok, reason = verify(path)
        require(ok, reason)


def lean_example():
    src = (ROOT / "lean/IntegerComplexity/PoC/Examples/M10.lean").read_text()
    part = re.search(r"def e : Expr := (.+)", src)[1]
    tokens = iter(re.findall(r"\.\w+", part))

    def expression():
        token = next(tokens)
        if token == ".one":
            return "1"
        return "(" + expression() + {".mul": "*", ".add": "+"}[token] + expression() + ")"

    s = expression()
    require(to_lean(s) == part, "M10 Lean serialization")
    checked(s, 1023, 22)


def main_catalog(pr, early):
    check_pins(ROOT, "main")
    check_pins(pr, "pr13")
    check_pins(early, "pr15")
    lean_example()
    hist, witnesses = [], []
    pilot = indexed(ROOT/PILOT, 20, 61)
    hq = [indexed(ROOT/INDEP/name, 2, 61) for name in
          ("results_he_k2-61.jsonl", "results_he_naive_k2-61.jsonl")]
    a = json.loads((early/EARLY).read_text())
    require(set(map(int, a)) == set(range(20, 40)), "early coverage")
    tab = (ROOT/"tests/test_exact_single.py").read_text()
    iraids = ast.literal_eval(re.search(r"IRAIDS_A = (\{[^}]*\})", tab)[1])
    late = {**indexed(ROOT/LATE/"results_k40-54.jsonl", 40, 54),
            **indexed(ROOT/LATE/"results.jsonl", 55, 69)}
    saved = (ROOT/"review-packages/RP-0002-mersenne-k62-69/appendix-data.md").read_text()
    appendix = re.findall(r"^([1+*()]{100,})$", saved, re.M)
    require(appendix == [late[k]["ub_expression"] for k in range(62, 70)], "RP-0002")
    for k in range(2, 70):
        n = 2**k-1
        v = late[k]["v_exact"] if k >= 40 else 2*k+iraids[k]
        row = dict(tag=f"m{k}", n=str(n), value=v, source="main",
                   status=CV if k < 68 else "CONJECTURE", check="catalogues only")
        if k <= 61:
            require(hq[0][k]["hqz"] == hq[1][k]["hqz"] == v, ("EXP-0003", k))
            row["he_lines"] = k-1
        if k >= 20 and k <= 61:
            r = pilot[k]
            require((r["exact"], r["A=v-2k"]) == (v, v-2*k) and r["ub_peel"] >= v, k)
            row.update(pilot_line=k-19, peel_reported=r["ub_peel"])
        if 20 <= k < 40:
            witness = a[str(k)]
            source = f"pr15/{EARLY}#{k}"
        elif k >= 40:
            r = late[k]
            require((natural(r["n"]), r["v_he"], r["exact_info"]["exact"],
                     r["ub_expression_ones"], r["ub_verify"]["rc"]) == (n, v, v, v, 0), k)
            witness = r["ub_expression"]
            source = f"main/{LATE}/" + (f"results_k40-54.jsonl:{k-39}" if k < 55
                                        else f"results.jsonl:{k-54}")
            row.update(upper=source, generator=r["commit"])
            if k <= 67:
                info = r["gen_info"]
                require((info["n"], info["U"], info["value"]) == (n, v, v), k)
                require(len(r["verdicts"]) == 4 and all(x is True for x in r["verdicts"].values()), k)
                for name in ("strict", "v2"):
                    require(r[name]["rc"] == 0 and f"||{n}|| > {v-1}" in r[name]["out"]
                            and r["neg_"+name]["rc"] == 1
                            and "not refuted" in r["neg_"+name]["out"], k)
                require(re.fullmatch("[0-9a-f]{64}", r["body_sha256"]), k)
                row.update(body_sha256=r["body_sha256"], records=info["records"],
                           check="historical positive and negative verdicts inspected")
            else:
                require("body_sha256" not in r and "solver-only" in r["phase"], k)
        if k >= 20:
            checked(witness, n, v)
            witnesses.append(dict(tag=f"m{k}", n=str(n), cost=v, expression=witness, source=source))
        hist.append(row)
    for name in ("K20", "K30", "K30F", "K40", "K40F"):
        m = json.loads((ROOT / f"lean-cert/data/kp/{name}/MANIFEST.json").read_text())
        record = m["input"]
        path = ROOT/"lean-cert"/record["path"]
        k = int(name[1:3])
        n, v = 2**k-1, hist[k-2]["value"]
        require((m["statement"], record["target"], record["claim_gt"]) ==
                ({"N": str(n), "B": v}, str(n), v-1), name)
        require(digest(path) == record["sha256"] and
                hashlib.sha256(gzip.decompress(path.read_bytes())).hexdigest() ==
                record["content_sha256"], name)
        hist[k-2].setdefault("lean_inputs", []).append(name)
    for repo, tree, sub, lean in [("main", ROOT, "m61", "M61"),
                                  ("pr13", pr, "exp0009", "Exp0009")]:
        lean_text = (tree / f"lean/IntegerComplexity/Certificates/{lean}.lean").read_text()
        for path in sorted((tree / "certificates" / sub).glob("*.json")):
            r = json.loads(path.read_text())
            n, v = natural(r["n"]), r["ones"]
            require(verify(path)[0] and to_lean(r["expression"]) in lean_text, path)
            checked(r["expression"], n, v)
            tag = "m61" if repo == "main" else r["id"].split("-")[1].lower()
            src = repo + "/" + path.relative_to(tree).as_posix()
            hist.append(dict(tag=tag, n=str(n), value=v, source=src, status=CV,
                             check="upper only, two parsers and Lean term comparison"))
            # Do not redistribute board submissions.
            if repo == "pr13":
                witnesses.append(dict(tag=tag, n=str(n), cost=v, expression=r["expression"], source=src))
    require(len(witnesses) == 61, "witness count")
    return hist, witnesses


def newer(pr, hist, witnesses):
    base = pr / EXP
    files = ("cover-a", "cover-b", "cover-f")
    covered = {r["tag"]: (f, i, r) for f in files
               for i, r in enumerate(read(base/(f+".jsonl"))[1:], 2)}
    tags = {r["tag"]: (r["n"], r["cost"]) for r in witnesses}
    for filename in ("rank", "fermat", "old"):
        rows = read(base / (filename+".jsonl"))
        for i, r in enumerate(rows, 1):
            if "tag" not in r:
                require(i == 1 and (r["width"], r["budgets"]) == (16384, 144), filename)
                continue
            tag, n, v = r["tag"], r["n"], r["v"]
            require(tags[tag] == (str(n), v), tag)
            row = dict(tag=tag, n=str(n), value=v, source=f"pr13/{EXP}/{filename}.jsonl:{i}",
                       status=CV, body_sha256=r["body_sha256"], generator=r["commit"],
                       records=r["records"], check="historical protocol, see lower.jsonl for replay")
            if filename == "old":
                for name in ("strict", "v2"):
                    require(f"||{n}|| > {v-1}" in r[name+"_ok"]["out"] and
                            "not refuted" in r[name+"_bad"]["out"], tag)
            else:
                f, j, s = covered.pop(tag)
                require((s["target"], s["gt"], s["records"]) == (n, v-1, r["records"])
                        and (r["rank_ok"]["target"], r["rank_ok"]["gt"]) == (n, v-1)
                        and "not refuted" in r["rank_bad"]["reason"] and str(n) in s["rejection"], tag)
                row["cover"] = f"{f}.jsonl:{j}"
                if tag == "m67":
                    require(len(r["nonunit"]["scores"]) == 123 and
                            min(r["nonunit"]["scores"]) == s["min_nonunit"] == 141, tag)
            hist.append(row)
    require(not covered, "unmatched cover")
    sys.path.insert(0, str(base))
    import structures
    source = json.loads((base / "structures.json").read_text())
    require(json.loads(encode(structures.fibonacci())) == source["fibonacci"]["data"], "Fibonacci")
    require(structures.elementary() == source["cole"]["data"], "Cole")
    # Use the actual #15 strings in place of solving again for k=20..39.
    seeds = {int(w["tag"][1:]): w["expression"] for w in witnesses[:50]}
    samples = source["exponent"]["data"]["samples"]
    for index, initial in ((1, {}), (2, seeds)):
        costs, how = structures.exponent_costs(max(map(int, samples)), initial)
        for key, values in samples.items():
            k = int(key)
            s = structures.expand(k, how, initial)
            require(values[index] == costs[k] and values[0] == structures.binary_excess(k), k)
            checked(s, 2**k-1, 2*k+costs[k])
            if index == 2 and k >= 70:
                # Store a short recipe, never assume that the expression is optimal.
                steps, j = [], k
                while how[j]:
                    steps.append(how[j])
                    j = j-1 if how[j] == 1 else j//how[j]
                witnesses.append(dict(tag=f"m{k}", n=str(2**k-1), cost=2*k+costs[k],
                                      source=f"pr13/{EXP}/structures.json#exponent.samples.{k}",
                                      start=j, steps=steps[::-1], sha256=hashlib.sha256(s.encode()).hexdigest()))
    require(len(samples) == 135, "exponent samples")


def audit(pr, early, out):
    hist, witnesses = main_catalog(pr, early)
    newer(pr, hist, witnesses)
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in [("history", hist), ("witnesses", witnesses)]:
        path = out / (name+".jsonl")
        with path.open("x") as f:
            for r in rows:
                print(encode(r), file=f)
        print(name, len(rows), digest(path), round(time.process_time(), 3))


if __name__ == "__main__":
    audit(*(Path(x).resolve() for x in sys.argv[1:]))

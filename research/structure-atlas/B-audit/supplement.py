"""Bounded lower certificates for additional non-Mersenne sparse nodes."""
import csv
from functools import cache
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from audit_common import digest, inputs, lines, manifest, need
from check_database import prove
from check_lower_b import CAP
from check_sparse import parse, reconstruct
from cover_bounds import Bounds


@cache
def divisors(n):
    from sympy import factorint
    out = [1]
    for p, e in sorted(factorint(n).items()):
        p, e = int(p), int(e)
        need(1 < p <= n and 1 <= e <= n.bit_length() and prove(p), (n, p))
        out = [v*p**i for v in out for i in range(e+1)]
    need(out[-1] == n, n)
    return [d for d in out if 1 < d and d*d <= n]


def excluded(n, budget, lower):
    """Certify C(n) > budget by lower bounds at the root alone."""
    for d in divisors(n):
        if lower(d)+lower(n//d) <= budget:
            return False
    for x in range(1, min(n//2, 2*CAP[budget]//n)+1):
        if lower(x)+lower(n-x) <= budget:
            return False
    return True


def propose(n, j, lower, limit=16384):
    """Untrusted proposal. Stop at every Mersenne dependency beyond the base."""
    steps = {}
    seen = set()

    def known(x):
        return max(lower(x), steps.get(x, -1)+1)

    def visit(m, k):
        if known(m) > k:
            return True
        if m <= 400000000 or (m & (m+1)) == 0 or len(seen) >= limit:
            return False
        seen.add(m)
        # Try strengthening the smaller factor first if a DP value is unavailable.
        # A failed proposal has no mathematical meaning.
        for d in divisors(m):
            while d > 400000000 and known(d)+known(m//d) <= k:
                if not visit(d, known(d)):
                    break
            if not visit(m//d, k-known(d)):
                return False
        for a in range(1, m//2+1):
            if a*(m-a) > CAP[k]:
                break
            if not visit(m-a, k-known(a)):
                return False
        steps[m] = k
        return True

    if not visit(n, j):
        return None
    steps[n] = j
    return {"target": str(n), "gt": j, "steps": [[str(v), k] for v, k in sorted(steps.items())]}


def verify(proof, n, j, base):
    """Validate all declarations anew in value order. No producer cache or trial limits."""
    if (proof["target"], proof["gt"]) != (str(n), j) or not proof["steps"]:
        return False
    proved = {}
    last = 0

    def lower(x):
        return max(base(x), proved.get(x, 0))

    for key, k in proof["steps"]:
        m = int(key)
        if (str(m) != key or not 400000000 < m <= n or m <= last or (m & (m+1)) == 0
                or type(k) is not int or not 0 <= k <= j <= 144 or not excluded(m, k, lower)):
            return False
        proved[m] = k+1
        last = m
    return last == n and proved[n] == j+1


def upper_checks(a, rows):
    @cache
    def witness(n):
        if n == 1:
            return "1"
        r = rows[n]
        if r.literal is not None:
            return r.literal
        op, x, y, _, _ = min(r.roots)
        return f"({witness(x)}{op}{witness(y)})"

    root = a.parents[2]
    with tempfile.TemporaryDirectory() as directory:
        files = []
        for i, (n, entry) in enumerate(sorted(rows.items())):
            text = witness(n)
            need(parse(text)[0] == (n, entry.upper), ("derived tree", n))
            path = Path(directory)/f"upper{i}.json"
            path.write_text(json.dumps(dict(id=f"s{i}", n=str(n), ones=entry.upper, expression=text)))
            files.append(str(path))
        p = subprocess.run([sys.executable, "-I", "certificates/verify.py", *files],
                           cwd=root, text=True, capture_output=True)
        need(p.returncode == 0, (p.stdout[-200:], p.stderr[-200:]))
        print("upper expressions", len(files))


def run(a, pr, early, work, dest):
    inputs(a, pr, early)
    rows = reconstruct(a)
    upper_checks(a, rows)
    # The first-stage index was checked against the DP, proof panel and trees.
    first = work/"stage1.csv"
    need(digest(first) == "5ff2f9a7b7c6ebe9e4885208b7148bbaaee50456afa44ec8815edf9d6517b0e0", first)
    with first.open() as f:
        start = {int(r["n"]): r["basis"] for r in csv.DictReader(f)}
    need(set(start) == set(rows), "keys")
    c = (work/"independent/cost.bin").read_bytes()
    need(sha256(c).hexdigest() == manifest(a)["runs"]["400m"]["files"]["cost.bin"]["sha256"], "DP")
    sys.path.insert(0, str(pr))
    from algorithms.leading import leading_rows
    b = Bounds(leading_rows(144, 16384), 16384)
    trusted = {n: rows[n].exact for n in start if start[n] not in ("protocol", "bounds")}

    def lower(x):
        if x < len(c):
            return c[x]
        return trusted[x] if x in trusted else b.lower(x)

    # Independent prior bounds only. No unverified entry becomes a premise.
    final = start.copy()
    tried = successes = 0
    certs = []
    for n in sorted(rows):
        if start[n] != "protocol" or (n & (n+1)) == 0:
            continue
        k = rows[n].exact
        tried += 1
        proof = propose(n, k-1, lower)
        if proof is not None:
            certs.append(proof)
        if tried % 20 == 0:
            print("attempted", tried, "certificates", len(certs), flush=True)
        if tried % 5 == 0:
            divisors.cache_clear()
            prove.cache_clear()
    dest_proof = work/"additional.jsonl"
    with dest_proof.open("w") as out:
        for proof in certs:
            print(json.dumps(proof, separators=(",", ":")), file=out)
    divisors.cache_clear()
    prove.cache_clear()
    for proof in lines(dest_proof):
        n = int(proof["target"])
        k = rows[n].exact
        need(final[n] == "protocol" and verify(proof, n, k-1, lower), ("lower rejected", n))
        proof["gt"] = proof["steps"][-1][1] = k
        need(not verify(proof, n, k, lower), ("higher claim accepted", n))
        final[n] = "B-certificate"
        successes += 1
    print("extra proofs", digest(dest_proof), sum(len(p["steps"]) for p in certs), "claims")
    for n in sorted(rows, reverse=True):
        if final[n] != "protocol" and final[n] != "bounds":
            for _, x, y, _, _ in rows[n].roots:
                for z in (x, y):
                    if z > 1 and final[z] == "protocol":
                        final[z] = "parent/"+str(n)
    with dest.open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["n", "independent_exact", "basis"])
        for n in sorted(final):
            ok = final[n] not in ("protocol", "bounds")
            writer.writerow([str(n), rows[n].exact if ok else "", final[n]])
    remaining = list(final.values()).count("protocol")
    print("tried", tried, "certified", successes, "raised rejected", successes,
          "extra children", 253-remaining-successes, "protocol only", remaining)
    print("final index", digest(dest))


if __name__ == "__main__":
    run(*(Path(x).resolve() for x in sys.argv[1:]))

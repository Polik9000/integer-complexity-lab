"""Reconstruct the sparse layer from the release ledger, never from solver labels."""
from functools import cache
import hashlib
from math import gcd, isqrt

from core import (HERE, digest, encode, natural, parse, require, selfridge_floor,
                  validate_factors)
from algorithms.exact_single import factorize
from replay import read
from snapshot import manifest


def mersenne(k):
    return 2**k-1


@cache
def prime(p):
    """Lucas criterion. Factorization and witness search are untrusted."""
    if p < 65536:
        return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))
    qs = verified_factors(p-1)
    return any(pow(a, p-1, p) == 1 and
               all(gcd(pow(a, (p-1)//q, p)-1, p) == 1 for q, _ in qs)
               for a in range(2, 1026))


def verified_factors(n):
    if n >= 2**70:
        return None
    pairs = sorted(factorize(n).items())
    validate_factors(n, pairs, {p for p, _ in pairs if 1 < p <= n and prime(p)})
    return pairs


def fermat(mask):
    return "*".join("(" + "*".join(["(1+1)"]*(1 << i)) + "+1)"
                    for i in range(mask.bit_length()) if (mask >> i) & 1)


def multiply(a, b):
    return "(" + a + ")*(" + b + ")"


def expand(r, seeds):
    k = r["start"]
    s = seeds[k]
    for step in r["steps"]:
        require(step in (1, 2, 3), "step")
        if step == 1:
            s = multiply("1+1", s) + "+1"
            k += 1
        else:
            x = "*".join(["(1+1)"]*k)
            y = x + "+1"
            if step == 3:
                y = multiply(x, y) + "+1"
            s = multiply(s, y)
            k *= step
    require(r["tag"] == f"m{k}" and r["n"] == str(mersenne(k)) and
            r["sha256"] == hashlib.sha256(s.encode()).hexdigest(), "upper recipe")
    return s


def check_lower(rows, history):
    seen = set()
    pins = {}
    archived = {(r["tag"], "legacy" if "/old." in r["source"] else "rank"): r
                for r in history if r["source"].startswith("pr13/experiments/")}
    for r in rows:
        tag, n, v = r["tag"], natural(r["n"]), r["gt"]+1
        key = (tag, r["method"])
        require(key not in seen and pins.setdefault(tag, (n, v)) == (n, v), ("conflict", tag))
        seen.add(key)
        if r["method"] == "rank/cover":
            require(r["raised"].startswith((f"open sum at {n},", f"open product at {n},")),
                    ("negative", tag))
            if tag == "m67":
                require((n, v, r["min_nonunit"]) == (mersenne(67), 140, 141), tag)
            if not r["archived"]:
                require((tag, "rank") not in archived, tag)
                continue
        else:
            require(r["raised"] == "rejected by v2 and strict", tag)
            if r["method"] == "committed/v2+strict":
                continue
        h = archived.pop((tag, r["method"].split("/")[0]))
        require((h["n"], h["value"], h["body_sha256"], h["records"]) ==
                (str(n), v, r["body_sha256"], r["records"]), tag)
    tags = {"p", "q"} | {f"m{k}" for k in range(20, 70)} | {f"f{j}" for j in range(64, 70)}
    required = {(t, "rank/cover") for t in tags}
    required.update((f"m{k}", "committed/v2+strict") for k in (20, 24, 30, 40))
    required.update((t, "legacy/v2+strict") for t in ("p", "q", "m40", "m50"))
    require(seen == required and not archived, "missing proof record")
    for r in history:
        if r["source"] == "main" and r["tag"] in tags:
            require(pins[r["tag"]] == (natural(r["n"]), r["value"]), ("main conflict", r))
    # Nonarchived rank records have no historical body to compare to here.
    # Bind the complete canonical ledger, including their recorded hashes.
    raw = "".join(encode(r) + "\n" for r in rows).encode()
    require(hashlib.sha256(raw).hexdigest() == manifest()["files"]["lower.jsonl"]["sha256"],
            "lower ledger digest")
    return pins


def exact_tree(data, text, n, v, basis):
    """Every occurrence in an optimal tree is optimal by substitution."""
    for x, op, a, b, ca, cb in parse(text, n, v):
        row = data.setdefault(x, dict(exact=True, cost=ca+cb, basis=basis, scope="PARTIAL", roots=set()))
        require(row["exact"] and row["cost"] == ca+cb and b < x, ("incompatible tree", x, basis))
        row["roots"].add((op, a, b, ca, cb))
        if x == n:
            row["basis"] = basis


def reconstruct(rows, pins):
    data = {}
    seeds = {1: "1", 2: "1+1+1"}
    used = set()
    for i, r in enumerate(rows, 1):
        tag, n, v = r["tag"], natural(r["n"]), r["cost"]
        basis = f"witnesses.jsonl:{i} {tag}"
        if "steps" in r:
            text = expand(r, seeds)
            parse(text, n, v)
            require(n not in data and v > selfridge_floor(n), tag)
            data[n] = dict(exact=False, cost=v, basis=basis, scope="UNKNOWN",
                           roots=set(), literal=text)
            continue
        require(pins[tag] == (n, v), ("upper/lower conflict", tag))
        used.add(tag)
        if tag.startswith("m"):
            k = int(tag[1:])
            require(n == mersenne(k), tag)
            seeds.setdefault(k, r["expression"])
        exact_tree(data, r["expression"], n, v, basis + " + lower.jsonl#" + tag)
    require(used == set(pins), "unpaired claims")
    require(pins["m64"] == (mersenne(64), 132), "complement premise")
    for m in range(1, 64):
        # Product over all six bits is M64. All costs must be tight.
        text = fermat(m)
        if m < 63:
            text = multiply(text, fermat(63-m))
        exact_tree(data, text, mersenne(64), 132, f"lower.jsonl#m64 + complement mask {m}")
    p, q = 193707721, 761838257287
    n = mersenne(67)
    require(p*q == n and prime(p) and prime(q) and
            (pins["p"], pins["q"]) == ((p, 58), (q, 84)), "Cole pair")
    require(data[n]["roots"] == {("+", 1, n-1, 1, 139)}, "M67 root")
    data[n]["scope"] = "ALL"
    data[n]["basis"] += " + nonunit replay m67, p, q"
    for n, r in data.items():
        r["roots"] = sorted(r["roots"])
        r["factors"] = verified_factors(n)
        for _, a, b, ca, cb in r["roots"]:
            for operand, cost in [(a, ca), (b, cb)]:
                require((operand == 1 and cost == 1) or
                        (operand in data and data[operand]["exact"] and data[operand]["cost"] == cost),
                        ("incomplete witness DAG", n))
    return data


def load_checked():
    # Digest binding to a reviewed checkout is essential. This is not a new proof replay.
    frozen = manifest()
    for name in ("history.jsonl", "witnesses.jsonl", "lower.jsonl", "inputs.json"):
        require(digest(HERE/name) == frozen["files"][name]["sha256"], ("unsealed data", name))
    pins = check_lower(read(HERE/"lower.jsonl"), read(HERE/"history.jsonl"))
    return reconstruct(read(HERE/"witnesses.jsonl"), pins)

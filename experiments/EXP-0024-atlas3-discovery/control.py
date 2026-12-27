"""Integrity, a small independent unpruned DP, root census and sparse join."""
import csv
import hashlib
import io
import json
import math
import subprocess
import sys
from pathlib import Path

SMALL = "939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f"
FULL = "3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284"
A = "be62968b4f8f72be71a4f5ee2d9fd34628e4d4ab"
B = "c847aec7416d14e6d1ba49b5699003cedb3f62a4"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def verify(path):
    require(path.stat().st_size == 4000000001, "wrong file size")
    h = hashlib.sha256()
    with path.open("rb") as f:
        for end, digest in [(400000001, SMALL), (4000000001, FULL)]:
            while f.tell() < end:
                data = f.read(min(2**22, end-f.tell()))
                require(data, "unexpected EOF")
                h.update(data)
            require(h.hexdigest() == digest, f"hash mismatch through {end-1}")


def independent(n):
    c = [0, 1]
    for x in range(2, n+1):
        best = min(c[i]+c[x-i] for i in range(1, x//2+1))
        for d in range(2, math.isqrt(x)+1):
            if x % d == 0:
                best = min(best, c[d]+c[x//d])
        c.append(best)
    return bytes(c)


def roots(c):
    # For 1 <= x <= n/2, a tight sum needs (x*(n-x))^3 <= 3^C(n).
    cap = [3**i for i in range(max(c)+1)]
    adds = prods = 0
    for n in range(2, len(c)):
        x = 1
        while 2*x <= n and (x*(n-x))**3 <= cap[c[n]]:
            adds += c[x]+c[n-x] == c[n]
            x += 1
    for d in range(2, math.isqrt(len(c)-1)+1):
        for f in range(d, (len(c)-1)//d+1):
            prods += c[d]+c[f] == c[d*f]
    return {"leaf": 1, "sums": adds, "products": prods, "total": 1+adds+prods}


def rows(pin, name, sha):
    raw = subprocess.check_output(["git", "show", f"{pin}:research/structure-atlas/{name}"])
    require(hashlib.sha256(raw).hexdigest() == sha, name)
    records = list(csv.DictReader(io.StringIO(raw.decode())))
    by_n = {r["n"]: r for r in records}
    require(len(records) == len(by_n) == 739, "bad sparse keys")
    return by_n


def sparse(f):
    a = rows(A, "A-data/sparse.csv", "6a2f9d6cded5c8168c5b85dbd76996d1d7688fff54ef0a9a1d3181a40fd61057")
    b = rows(B, "B-audit/sparse-status.csv", "82405efac4b6ab255eafa19f2282365aca6f81d222802de543b6f42aaeb75509")
    require(a.keys() == b.keys(), "two archives differ")
    exact = {}
    overlap = 0
    for key, row in b.items():
        val = row["independent_exact"]
        if not val:
            continue
        require(val == a[key]["c_exact"], "price disagreement")
        n = int(key)
        exact[n] = int(val)
        if n <= 4000000000:
            f.seek(n)
            require(f.read(1) == bytes([int(val)]), "table disagreement")
            overlap += 1
    require(len(exact) == 606, "unexpected coverage")
    pairs = [(n, exact[n]-exact[2*n]) for n in sorted(exact) if 2*n in exact]
    return {"admitted": len(exact), "overlap": overlap, "excluded": len(b)-len(exact),
            "pairs": len(pairs), "strict_doubling_drops": [(n,d) for n,d in pairs if d>0]}


def main(path):
    verify(path)
    with path.open("rb") as f:
        c = f.read(1000001)
        require(c[:10001] == independent(10000), "independent DP")
        r = roots(c)
        require(r["total"] == 4275220, "root census")
        print(json.dumps({"hashes": [SMALL,FULL], "unpruned": 10000,
                          "roots": r, "sparse": sparse(f)}, indent=2))


if __name__ == "__main__":
    main(Path(sys.argv[1]))

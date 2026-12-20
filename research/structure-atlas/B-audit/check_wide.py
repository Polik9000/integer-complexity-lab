"""Verify independent arrays, then compare actual Atlas on-demand queries."""
from collections import Counter
from functools import cache
from hashlib import sha256
from math import isqrt
from pathlib import Path
import sys

from audit_common import CATEGORIES, digest, lines, manifest, need
from reference import evaluate


def roots(n, c):
    """Trial division and a deliberately loose 2*E/n bound (no float)."""
    out = []
    for a in range(2, isqrt(n)+1):
        b, r = divmod(n, a)
        if r == 0 and c[a]+c[b] == c[n]:
            out.append(("*", a, b, c[a], c[b]))
    k = c[n]
    # Even looser than E(k). 3^ceil(k/3) >= 3^(k/3).
    end = min(n//2, 2 * 3**((k+2)//3) // n)
    for a in range(1, end+1):
        b = n-a
        if c[a]+c[b] == k:
            out.append(("+", a, b, c[a], c[b]))
    return out


def describe(n):
    parts = []
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            e += 1
            n //= p
        if e:
            parts.append(f"{p}^{e}")
        p += 1
    if n > 1:
        parts.append(f"{n}^1")
    return "*".join(parts) or "1"


def check(a, folder):
    m = manifest(a)
    c, f = ((folder / name).read_bytes() for name in ("cost.bin", "flags.bin"))
    N = 400_000_000
    need(len(c) == len(f) == N+1 and c[:2] == b"\0\1" and f[:2] == b"\0\0", "seed")
    rows = (folder/"stats").read_text().splitlines()
    fields = ("max_cost", *CATEGORIES, "add", "mul", "plus_one", "required",
              "triple_drop", "defect_lt_one")
    nums = [list(map(int, r.split())) for r in rows if r[0].isdigit()]
    need([v[0] for v in nums] == [10000, 100000, 10**6, 10**7, 10**8, N], nums)
    stats = {v[0]: dict(zip(fields, v[1:], strict=True)) for v in nums}
    for name, run in m["runs"].items():
        end = run["N"]
        for key, data in [("cost.bin", c), ("flags.bin", f)]:
            if key in run["files"]:
                h = sha256(memoryview(data)[:end+1]).hexdigest()
                need(run["files"][key] == {"bytes": end+1, "sha256": h}, (name, key))
        wanted = run.get("statistics") or run["check"]["dense"]
        for key, val in wanted.items():
            if key != "max_roots":
                need(stats[end][key] == val, (name, key))
        print("prefix", name, end)
    v = m["verification"]["R-0101"]["result"]
    exceptions = [list(map(int, r.split()[1:])) for r in rows if r.startswith("exception ")]
    need(exceptions[0] == [int(v["first_exception"]), v["primes"], 63, 63], exceptions)
    need(rows[-1].startswith("primes ") and int(rows[-1].split()[2]) == len(exceptions), rows[-1])
    print(rows[-1], exceptions)
    for key, val in v["mersenne"].items():
        need(c[2**int(key[1:])-1] == val, key)
    smooth = {2**i*3**j: 2*i+3*j for i in range(49) for j in range(20)
              if 1 < 2**i*3**j <= N}
    need(len(smooth) == v["smooth_checked"] and all(c[x] == k for x, k in smooth.items()), "smooth")
    need(all(c[2**i+1] == 2*i+(i not in (3, 9)) for i in range(1, 29)), "2^j+1")
    # Only now load the implementation under test. Costs have already been fixed.
    sys.path.insert(0, str(a))
    import wide
    expected = wide.near_lower(N)
    need(len(expected) == stats[N]["defect_lt_one"] and
         all(c[n] == k and 3**(k-1) < n**3 for n, k in expected.items()), "defect")
    samples = lines(a/"wide-sample.jsonl")
    keys = {1, 2, 3, 4, 10, 11, 1439, 193707721, 353942782, 353942783, N}
    keys.update(expected)
    keys.update(i+j for i in (10**6, 10**7, 10**8, N-1) for j in (-1, 0, 1))
    keys.update(i*i for i in (1001, 9973, 19997, 20000))
    keys.update(int(r["n"]) for r in samples)
    # 32 disjoint windows; extremal costs + one case of every observed flag per window.
    for i in range(32):
        start = 1_000_001 + i * 12_000_000
        stop = start + 4096
        keys.update(fn(range(start, stop), key=c.__getitem__) for fn in (min, max))
        for flag in set(f[start:stop]):
            keys.add(f.index(flag, start, stop))
    # Highly composite inputs increase the chance of a lost tie.
    keys.update((7207200, 73513440, 245044800, 367567200))

    @cache
    def tree(n):
        if n == 1:
            return "1"
        op, x, y, *_ = roots(n, c)[0]
        return f"({tree(x)}{op}{tree(y)})"

    types = Counter()
    seen = {}
    for n in sorted(keys):
        rr = roots(n, c)
        got = wide.single(c, f, n)
        add = any(r[0] == "+" for r in rr)
        mul = any(r[0] == "*" for r in rr)
        one = any(r[:2] == ("+", 1) for r in rr)
        flag = add + 2*mul + 4*one + 8*(one and len(rr) == 1)
        need(flag == f[n] and evaluate(tree(n)) == (n, c[n]), n)
        factors = describe(n)
        need(got == dict(n=str(n), c_exact=c[n], scope_on_demand="LEAF" if n == 1 else "ALL",
                         flags=flag, category=CATEGORIES[flag & 3], factorization=factors,
                         roots=[[op, str(x), str(y), u, v] for op, x, y, u, v in rr],
                         expression=tree(n)), n)
        seen[n] = got
        if n > 10**6:
            types[flag] += 1
            types["roots"] += len(rr)
            types["max"] = max(types["max"], len(rr))
            types["prime"] += factors == f"{n}^1"
            types["delta>=5"] += n**3 <= 3**(c[n]-5)
    for row in samples:
        need(row == dict(seen[int(row["n"])], cost_sha256=digest(folder/"cost.bin")), row["n"])
    print("sample", len(keys), "above 1m", sum(k > 10**6 for k in keys), dict(types))
    print("P", seen[353942783]["roots"], "previous", len(seen[353942782]["roots"]))


if __name__ == "__main__":
    check(*(Path(x).resolve() for x in sys.argv[1:]))

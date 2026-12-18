"""Second checker for EXP-0009. Only one-sided closure is trusted.

No rank theorem, Selfridge table, solver, v2 imports or primality oracle.
The caller supplies untrusted candidate rows R[k]. They are validated as
covers [1, floor[k]] union R[k] by direct containment of every transition.
"""
from bisect import bisect_left
import gzip
import hashlib
import json
from math import gcd, isqrt

SHA = hashlib.sha256(b"\x00\x01").hexdigest()


class Invalid(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise Invalid(message)


class Cover:
    def __init__(self, rows, width):
        require(type(width) is int and width > 0 and len(rows) >= 2, "parameters")
        require(rows[0] == [] and rows[1] == [1], "seed")
        floors = [0]
        first = {}
        for k in range(1, len(rows)):
            row = rows[k]
            require(0 < len(row) <= width and all(type(x) is int and x > 0 for x in row),
                    "row shape")
            require(all(x > y for x, y in zip(row, row[1:])), "descending order")
            f = row[-1]-1 if len(row) == width else 0
            require(f >= floors[-1], "floor order")
            floors.append(f)
            explicit = set(row)
            for x in row:
                first.setdefault(x, k)
            for a in range(1, k//2+1):
                b = k-a
                left, right = rows[a], rows[b]
                # All transitions involving even one hidden operand fall
                # inside the new hidden interval. Check both orientations.
                for bottom, top in [(floors[a], right[0]), (floors[b], left[0])]:
                    if bottom:
                        require(bottom*top <= f and bottom+top <= f, "hidden transition")
                for x in left:
                    if x+right[0] <= f and x*right[0] <= f:
                        break
                    for y in right:
                        if x+y <= f:
                            break
                        if x+y not in explicit:
                            raise Invalid("uncovered sum")
                    for y in right:
                        if x*y <= f:
                            break
                        if x*y not in explicit:
                            raise Invalid("uncovered product")
        self.first, self.floors = first, floors

    def lower(self, n):
        # Even spurious entries can only weaken this bound.
        return min(self.first.get(n, len(self.floors)), bisect_left(self.floors, n))


def unique(fields):
    result = dict(fields)
    require(len(result) == len(fields), "duplicate key")
    return result


def small(n):
    return 2 <= n < 65536 and all(n%d for d in range(2, isqrt(n)+1))


def prove_prime(p, a, qs, known):
    require(type(p) is int and 65536 <= p < 2**70 and type(a) is int and 1 < a < p,
            "prime fields")
    require(type(qs) is list and qs and all(type(q) is int and q in known for q in qs),
            "unknown prime in p-1")
    require(qs == sorted(set(qs)) and pow(a,p-1,p) == 1, "Lucas test")
    left = p-1
    for q in qs:
        require(left%q == 0 and gcd(pow(a,(p-1)//q,p)-1,p) == 1, "order test")
        while left%q == 0:
            left //= q
    require(left == 1, "p-1 incompletely factored")
    known.add(p)


def factors(m, f, known):
    require(type(f) is list and 0 < len(f) <= 70, "factor list")
    ds = [1]
    prev = 1
    rest = m
    for item in f:
        require(type(item) is list and len(item)==2, "factor entry")
        p, e = item
        require(type(p) is int and p > prev and p in known and type(e) is int and 1 <= e <= 70,
                "invalid prime or exponent")
        prev = p
        earlier = ds[:]
        for _ in range(e):
            rest, rem = divmod(rest,p)
            require(rem == 0, "factor mismatch")
            earlier = [x*p for x in earlier]
            ds.extend(earlier)
    require(rest == 1, "factorization incomplete")
    return ds


def verify(path, n, j, cover, extra=False):
    """Only for the sorted, table-free EXP-0009 files, n < 2^70."""
    require(type(n) is int and 2 <= n < 2**70 and type(j) is int and 0 <= j < 145, "pins")
    require(not extra or (n, j) == (2**67-1, 139), "M67 audit pinned")
    proven = {}
    known = {p for p in range(2, 65536) if small(p)}
    last = 1
    done = False
    records = 0

    def lower(x):
        return max(proven.get(x, 0), cover.lower(x))

    with gzip.open(path, "rt", encoding="utf-8") as file:
        header = json.loads(next(file, "null"), object_pairs_hook=unique)
        require(type(header) is dict and header.get("type") == "header"
                and type(header.get("version")) is int and header["version"] == 1
                and header.get("target") == str(n) and type(header.get("claim_gt")) is int
                and header["claim_gt"] == j, "wrong statement")
        table = header["table"]
        require(type(table) is dict and type(table["T"]) is int and table["T"] == 1
                and table["sha256"] == SHA, "nontrivial seed")
        for line in file:
            require(not done, "trailing records")
            r = json.loads(line, object_pairs_hook=unique)
            require(type(r) is dict, "record type")
            if r["type"] == "end":
                require(type(r["records"]) is int and records == r["records"], "record count")
                done = True
                continue
            records += 1
            if r["type"] == "prime":
                prove_prime(r["p"], r["a"], r["q"], known)
                continue
            require(r["type"] == "claim", "unknown record")
            m, b = r["m"], r["j"]
            require(type(m) is int and last < m <= n and type(b) is int and 0 <= b <= j,
                    "claim order or budget")
            last = m
            ds = factors(m, r["f"], known)
            z = 1
            limit = 3**b
            while 2*z <= m and (z*(m-z))**3 <= limit:
                if lower(z)+lower(m-z) <= b:
                    raise Invalid(f"open sum at {m}, x={z}")
                z += 1
            for d in ds:
                if 1 < d and d*d <= m and lower(d)+lower(m//d) <= b:
                    raise Invalid(f"open product at {m}, d={d}")
            proven[m] = b+1
    require(done and last == n and proven[n] == j+1, "target not established")
    result = {"target":n, "gt":j, "records":records, "claims":len(proven)}
    if extra:
        # Root only. Explicitly require the prime pair and their separate bounds.
        p, q = 193707721, 761838257287
        require(p*q == n and p in known and q in known, "Cole pair")
        require((125*(n-125))**3 > 3**140, "range")
        result["min_nonunit"] = min(lower(x)+lower(n-x) for x in range(2,125))
        require(result["min_nonunit"] > 140, "unresolved sum")
    return result

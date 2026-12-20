"""Replay a bounded proof panel. Never invoke the full Mersenne search."""
from bisect import bisect_left
from functools import cache
import gzip
from hashlib import sha256
import json
from math import gcd, isqrt, prod
from pathlib import Path
import sys

from audit_common import inputs, lines, need, obj, unique

M = [20, 24, 30, 40]
RANK = ["p", "q", *(f"f{m}" for m in range(64, 70)), *(f"m{k}" for k in range(20, 41))]
PR13 = "536c5ddab793c271b338a2e0a3aad023664e9319"
EXP = "experiments/EXP-0009-mersenne-rank"
SEED = sha256(b"\0\1").hexdigest()
CAP = [0, 1, 2, 3, 4]
for i in range(5, 146):
    CAP.append(3 * CAP[i-3])


def ident(tag):
    if tag in ("p", "q"):
        return (193707721, 761838257287)[tag == "q"]
    k = int(tag[1:])
    if tag[0] == "m":
        return (1 << k)-1
    need(tag[0] == "f", tag)
    return prod((1 << (1 << i))+1 for i in range(k.bit_length()) if k & (1 << i))


@cache
def small_prime(n):
    return 2 <= n < 65536 and all(n % d for d in range(2, isqrt(n)+1))


def integer(n):
    need(type(n) is int, n)
    return n


def independent(file, n, j, cover=None):
    """Stream induction. Trust only a prevalidated cover (optional) and C(1)."""
    proved = {1: 1}
    primes = set()
    count = claims = last = 0

    def prime(p):
        return integer(p) in primes or small_prime(p)

    def low(x):
        return max(proved.get(x, 0), bisect_left(CAP, x),
                   cover.lower(x) if cover else 0)

    with gzip.open(file, "rt") as f:
        h = json.loads(next(f), object_pairs_hook=unique)
        need(h["type"] == "header" and integer(h["version"]) == 1 and
             h["target"] == str(n) and integer(h["claim_gt"]) == j and
             integer(h["table"]["T"]) == 1 and h["table"]["sha256"] == SEED, "pin")
        for line in f:
            r = json.loads(line, object_pairs_hook=unique)
            if r["type"] == "end":
                need(integer(r["records"]) == count and not f.read(1) and
                     (last, proved.get(last)) == (n, j+1) and b == j, "end")
                return count, claims
            count += 1
            if r["type"] == "prime":
                p, a, qs = integer(r["p"]), integer(r["a"]), r["q"]
                need(65536 <= p < 2**70 and 1 < a < p and pow(a, p-1, p) == 1, "Lucas")
                rem = p-1
                for q in qs:
                    need(prime(q) and rem % q == 0 and
                         gcd(pow(a, (p-1)//q, p)-1, p) == 1, "order")
                    while rem % q == 0:
                        rem //= q
                need(rem == 1, "p-1")
                primes.add(p)
                continue
            need(r["type"] == "claim", "record")
            m, b = integer(r["m"]), integer(r["j"])
            need(1 < m <= n and 0 <= b <= j <= 144 and (not cover or m > last), "domain")
            divisors = [1]
            prev = 1
            for p, e in r["f"]:
                need(prime(p) and p > prev and 1 <= integer(e) <= 70, "prime power")
                prev = p
                divisors = [d*p**i for d in divisors for i in range(e+1)]
            need(divisors[-1] == m, "incomplete factorization")
            for d in divisors:
                if d > 1 and d*d <= m:
                    need(low(d)+low(m//d) > b, ("open product", m, d))
            # x*(m-x) <= E(b), and m-x >= m/2. Test the wider interval.
            for x in range(1, min(m//2, 2*CAP[b]//m)+1):
                need(low(x)+low(m-x) > b, ("open sum", m, x))
            proved[m] = max(proved.get(m, 0), b+1)
            claims += 1
            last = m
    raise ValueError("missing end")


def check_pair(paths, record, meta, cover):
    n, j = int(record["n"]), record["gt"]
    need(n == ident(record["tag"]), "target")
    for inc, (file, spec) in enumerate(zip(paths, meta, strict=True)):
        raw = gzip.decompress(file.read_bytes())
        need(spec == dict(file=file.name, raised=bool(inc), raw_bytes=len(raw),
                          raw_sha256=sha256(raw).hexdigest()), ("raw", file))
        if not inc:
            need(sha256(raw.split(b"\n", 1)[1]).hexdigest() == record["body_sha256"], file)
            count, claims = independent(file, n, j, cover)
            need(count == record["records"] and claims == record.get("claims", claims), file)
        else:
            try:
                independent(file, n, j+1, cover)
            except ValueError as exc:
                why = exc.args[0]
                need(why[:2] in (("open sum", n), ("open product", n)), (file, why))
            else:
                raise ValueError(("raised root accepted", file))
    return count, claims


def run_panel(a, pr, early, work):
    inputs(a, pr, early)
    work.mkdir(parents=True, exist_ok=False)
    sys.path.insert(0, str(a))
    import replay as atlas_replay
    lower = lines(a/"lower.jsonl")
    files = lines(a/"proof-files.jsonl")
    ledger = []
    seed = work/"one.bin"
    for i, k in enumerate(M):
        r = lower[i]
        need(atlas_replay.main_cert(k, r["gt"]+1, work) == r, k)
        path = a.parents[2]/f"lean-cert/data/certs/k{k}.jsonl.gz"
        item = check_pair((path, work/f"k{k}.raised.gz"), r, files[2*i:2*i+2], None)
        ledger.append((r["method"], r["tag"], *item))
        print(ledger[-1], flush=True)

    sys.path[:0] = [str(pr/EXP), str(pr)]
    import run as source
    from algorithms.leading import RankBound, leading_rows
    from certificates.lower.check_cover import Cover, Invalid, verify
    for i, tag in enumerate(["p", "q"], 4):
        path, bad = work/f"{tag}.old.gz", work/f"{tag}.old.bad.gz"
        n, v = source.CASES[tag]
        source.generate(tag, "old", path, PR13)
        source.mutate(path, bad, n, v)
        source.old_checks(tag, path, bad, seed)
        item = check_pair((path, bad), lower[i], files[2*i:2*i+2], None)
        ledger.append((lower[i]["method"], tag, *item))
        print(ledger[-1], flush=True)

    bound = RankBound(144, 16384)
    cover = Cover(leading_rows(144, 16384), 16384)
    for i, r in enumerate(lower):
        tag = r["tag"]
        if tag not in RANK or r["method"] != "rank/cover":
            continue
        path, bad = work/f"{tag}.rank.gz", work/f"{tag}.rank.bad.gz"
        n, j = ident(tag), r["gt"]
        need(source.CASES.setdefault(tag, (n, j+1)) == (n, j+1), tag)
        source.generate(tag, "rank", path, PR13, bound)
        source.mutate(path, bad, n, j+1)
        result = verify(path, n, j, cover)
        need(result == dict(target=n, gt=j, records=r["records"], claims=r["claims"]), tag)
        try:
            verify(bad, n, j+1, cover)
        except Invalid as exc:
            need(str(exc) == r["raised"], tag)
        else:
            raise ValueError(("bad Cover verdict", tag))
        item = check_pair((path, bad), r, files[2*i:2*i+2], cover)
        ledger.append((r["method"], tag, *item))
        print(ledger[-1], flush=True)
    need(len(ledger) == 6 + len(RANK), "missing replay")
    (work/"panel.json").write_text(json.dumps(ledger, indent=1)+"\n")
    print("records", sum(t[2] for t in ledger), "claims", sum(t[3] for t in ledger))


if __name__ == "__main__":
    run_panel(*(Path(x).resolve() for x in sys.argv[1:]))

"""Offline lower-bound audit. Run as a separate process against the pinned PR 13 tree."""
import gzip
import hashlib
import json
from pathlib import Path
import resource
import subprocess
import sys
import time

from snapshot import REVISED_TOOLS, decode, pinned

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PR13 = "536c5ddab793c271b338a2e0a3aad023664e9319"
SEED = hashlib.sha256(bytes([0, 1])).hexdigest()
EXP = "experiments/EXP-0009-mersenne-rank"


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return list(map(decode, path.read_text().splitlines()))


def check_pins(folder, name):
    pins = decode(pinned("inputs.json"))[name]
    for path, digest in pins["files"].items():
        if name == "main" and path == "certificates/verify.py":
            digest = REVISED_TOOLS["../../../certificates/verify.py"]
        require(sha(folder / path) == digest, f"changed input: {name}/{path}")


def main_cert(k, v, work):
    target = 2**k - 1
    path = ROOT / f"lean-cert/data/certs/k{k}.jsonl.gz"
    seed = work / "one.bin"
    seed.write_bytes(bytes([0, 1]))
    bad = work / f"k{k}.raised.gz"
    with gzip.open(path, "rb") as f:
        header = decode(next(f))
        raw = f.read()
    rows = raw.splitlines(keepends=True)
    claim = decode(rows[-2])
    require((header["target"], header["claim_gt"], claim["m"], claim["j"]) ==
            (str(target), v-1, target, v-1), path)
    claim["j"] = header["claim_gt"] = v
    rows[-2] = json.dumps(claim).encode() + b"\n"
    with gzip.open(bad, "wb") as f:
        f.write(json.dumps(header).encode() + b"\n")
        f.writelines(rows)
    strict = ROOT / "research/EXP-0004-independent-proof-audit/tools/check_lower_strict.py"
    for file, j in [(path, v-1), (bad, v)]:
        for args in [
            [ROOT/"certificates/lower/check_lower.py", file, seed, "--target", target,
             "--claim-gt", j, "--table-sha256", SEED],
            [strict, file, seed, target, j, SEED],
        ]:
            p = subprocess.run([sys.executable, "-I", *map(str, args)], text=True,
                               capture_output=True)
            require(p.returncode == int(j == v) and
                    ("not refuted" if j == v else f"||{target}|| > {j}") in p.stdout,
                    (file, p.stdout, p.stderr))
    return dict(tag=f"m{k}", n=str(target), gt=v-1, method="committed/v2+strict",
                body_sha256=hashlib.sha256(raw).hexdigest(), records=len(rows)-1,
                raised="rejected by v2 and strict")


def elapsed():
    r = resource.getrusage(resource.RUSAGE_CHILDREN)
    return round(time.process_time() + r.ru_utime + r.ru_stime, 3)


def replay(pr, work):
    check_pins(ROOT, "main")
    check_pins(pr, "pr13")
    work.mkdir(parents=True, exist_ok=False)
    start = time.monotonic()

    def save(row):
        with (work / "lower.jsonl").open("a") as out:
            print(json.dumps(row, sort_keys=True, separators=(",", ":")), file=out)
        print(row["method"], row["tag"], elapsed(), round(time.monotonic()-start, 3),
              resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss, flush=True)

    for k, v in [(20, 42), (24, 50), (30, 63), (40, 82)]:
        save(main_cert(k, v, work))

    sys.path[:0] = [str(pr / EXP), str(pr)]
    import run as source
    from algorithms.leading import RankBound, leading_rows
    from certificates.lower.check_cover import Cover, Invalid, verify

    base = pr / EXP
    trivial = work / "one.bin"
    for old in read(base / "old.jsonl"):
        tag, n, v = old["tag"], old["n"], old["v"]
        require(source.CASES[tag] == (n, v), tag)
        path, bad = work / f"{tag}.old.gz", work / f"{tag}.old.bad.gz"
        metrics = source.generate(tag, "old", path, PR13)
        digest = source.mutate(path, bad, n, v)
        require((metrics["records"], digest) == (old["records"], old["body_sha256"]), tag)
        source.old_checks(tag, path, bad, trivial)
        save(dict(tag=tag, n=str(n), gt=v-1, method="legacy/v2+strict",
                  body_sha256=digest, records=old["records"], raised="rejected by v2 and strict"))

    archived = {}
    for filename in ["rank", "fermat"]:
        rows = read(base / (filename + ".jsonl"))
        for r in rows[1:]:
            archived[r["tag"]] = r
    require(set(archived) == set(source.CASES), "rank catalogue")
    # These are pins, never evidence for a lower bound.
    for r in read(ROOT / "experiments/EXP-0002-exact-mersenne-pilot/results_k20-61.jsonl"):
        k = r["k"]
        source.CASES.setdefault(f"m{k}", (2**k-1, r["exact"]))
    for r in read(ROOT / "experiments/EXP-0008-mersenne-k62plus/results.jsonl"):
        k = r["k"]
        source.CASES.setdefault(f"m{k}", (2**k-1, r["v_exact"]))
    bound = RankBound(144, 16384)
    cover = Cover(leading_rows(144, 16384), 16384)
    for tag, (n, v) in source.CASES.items():
        path, bad = work / f"{tag}.rank.gz", work / f"{tag}.rank.bad.gz"
        source.generate(tag, "rank", path, PR13, bound)
        digest = source.mutate(path, bad, n, v)
        result = verify(path, n, v-1, cover, extra=tag == "m67")
        if tag in archived:
            r = archived[tag]
            require((r["n"], r["v"], r["body_sha256"], r["records"]) ==
                    (n, v, digest, result["records"]), tag)
        try:
            verify(bad, n, v, cover)
        except Invalid as exc:
            reason = str(exc)
            require(reason.startswith((f"open sum at {n},", f"open product at {n},")), reason)
        else:
            raise ValueError(f"accepted raised root: {tag}")
        require(result.pop("target") == n, tag)
        save(dict(tag=tag, n=str(n), method="rank/cover", body_sha256=digest,
                  archived=tag in archived, raised=reason, **result))


if __name__ == "__main__":
    replay(*(Path(x).resolve() for x in sys.argv[1:]))

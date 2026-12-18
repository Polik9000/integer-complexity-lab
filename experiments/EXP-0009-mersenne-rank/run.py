"""Reproduce EXP-0009 from the repository root. See README for the full command."""
import gzip
import hashlib
import json
import resource
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from algorithms.certificate_emit import CertificateEmitter, open_cert
from algorithms.exact_single import ExactSearch, factorize
from algorithms.exact_table import complexity_table
from algorithms.leading import RankBound, RankSearch
from certificates.lower import check_rank as audit
from upper import CASES, P, Q

STRICT = ROOT / "research/EXP-0004-independent-proof-audit/tools/check_lower_strict.py"
PYTHON = sys.executable
CUTOFF = 1000


class Producer(CertificateEmitter):
    """Reuse the Pratt machinery but avoid factoring a search node twice."""
    def _write(self, rec, count=True):
        if rec["type"] == "header":
            rec["generator"]["code"] = "EXP-0009/run.py + algorithms/leading.py"
        super()._write(rec, count)

    def cached(self, m, j, factors):
        for p, _ in factors:
            self._prime(p)
        self._write({"type": "claim", "m": m, "j": j, "f": factors})


def measure(start):
    t, w = start
    return {"cpu_s": round(time.process_time()-t, 4), "wall_s": round(time.monotonic()-w, 4),
            "rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}


def clock():
    return time.process_time(), time.monotonic()


def command(argv, success=True):
    start = time.monotonic()
    t = resource.getrusage(resource.RUSAGE_CHILDREN)
    r = subprocess.run([PYTHON, *map(str, argv)], capture_output=True, text=True, cwd=ROOT)
    u = resource.getrusage(resource.RUSAGE_CHILDREN)
    if r.returncode != (0 if success else 1):
        raise RuntimeError((argv, r.stdout, r.stderr))
    # ru_maxrss for children is cumulative across subprocesses, not a per-child figure.
    return {"cpu_s": round(u.ru_utime+u.ru_stime-t.ru_utime-t.ru_stime, 4),
            "wall_s": round(time.monotonic()-start, 4), "out": r.stdout.strip()}


def mutate(path, bad, target, v):
    """Raise the pinned statement AND last record. Hash like EXP-0008."""
    h = hashlib.sha256()
    changed = 0
    with gzip.open(path, "rb") as src, gzip.open(bad, "wb", compresslevel=1) as dst:
        header = json.loads(next(src))
        header["claim_gt"] += 1
        dst.write(json.dumps(header).encode()+b"\n")
        for line in src:
            h.update(line)
            if b'"m":'+str(target).encode()+b',' in line:
                r = json.loads(line)
                if r["j"] != v-1:
                    raise ValueError("unexpected claim at target")
                r["j"] = v
                line = json.dumps(r).encode()+b"\n"
                changed += 1
            dst.write(line)
    if changed != 1:
        raise ValueError("expected exactly one target claim")
    return h.hexdigest()


def generate(tag, mode, path, revision, bound=None):
    n, v = CASES[tag]
    t = clock()
    c = complexity_table(CUTOFF)
    args = (open_cert(str(path)), n, v-1, 1, audit.SHA, revision)
    metrics = {}
    if mode == "old":
        em = CertificateEmitter(*args)
        for x in range(2, len(c)):
            em.claim(x, c[x]-1)
        s = ExactSearch(c, emit=em)
        if s.complexity(n, v) != v:
            raise ValueError("old solver disagrees")
    else:
        s = RankSearch(bound, c)
        if s.at_most(n, v-1) != v:
            raise ValueError("lower bound refuted")
        metrics.update(main_calls=s.calls, main_unique=len(s.factors), main_cpu_s=measure(t)["cpu_s"])
        if tag == "m67":
            # Strengthen all non-unit additive splits at budget v (not v-1).
            a = 2
            while (a*(n-a))**3 <= 3**v:
                if c[a] + s.at_most(n-a, v-c[a]) <= v:
                    raise ValueError(f"alternative optimum at {a}")
                a += 1
            metrics["root_last"] = a-1
        metrics.update(sum_visits=s.adds, product_visits=s.mults, unique=len(s.factors),
                       search_s=measure(t)["cpu_s"], rank_lb=bound.lower(n))
        em = Producer(*args)
        for m, j, f in s.claims():
            em.cached(m, j, f)
        if n not in s.factors:
            em.claim(n, v-1)
    em.close()
    metrics.update(calls=s.calls, records=em.records, primes=len(em.primes),
                   bytes=path.stat().st_size, generation=measure(t))
    return metrics


def old_checks(tag, path, bad, table):
    n, v = CASES[tag]
    results = {}
    for key, file, j in [("ok", path, v-1), ("bad", bad, v)]:
        for name, args in [
            ("v2", ["-I", "certificates/lower/check_lower.py", file, table, "--target", n,
                    "--claim-gt", j, "--table-sha256", audit.SHA]),
            ("strict", ["-I", STRICT, file, table, n, j, audit.SHA]),
        ]:
            r = command(args, key == "ok")
            if key == "bad" and "not refuted" not in r["out"]:
                raise ValueError(r)
            results[name+"_"+key] = r
    return results


def ranked_checks(tag, path, bad, ranks):
    n, v = CASES[tag]
    t = clock()
    checker = audit.RankChecker(ranks)
    with gzip.open(path, "rt", encoding="utf-8") as lines:
        if checker.run(lines, audit.SHA, n, v-1) != (n, v-1):
            raise ValueError("wrong conclusion")
    result = {"rank_ok": {**measure(t), "target": n, "gt": v-1}}
    if tag == "m67":
        x = 2
        scores = []
        while 2*x <= n and (x*(n-x))**3 <= 3**v:
            scores.append(checker.LB(x) + checker.LB(n-x))
            x += 1
        if min(scores) <= v:
            raise ValueError("non-unit split not excluded by the checked facts")
        result["nonunit"] = {"first": 2, "last": x-1, "min_lb": min(scores),
                             "lb_at_1": checker.LB(n-1), "scores": scores}
    del checker
    t = clock()
    try:
        audit.check(bad, n, v, ranks)
    except audit.v2.Reject as exc:
        if "not refuted" not in str(exc):
            raise
        result["rank_bad"] = {**measure(t), "reason": str(exc)}
    else:
        raise ValueError("raised claim accepted")
    return result


def compare(bound, ranks):
    # Compare every output value of both DPs, not just the two target lookups.
    union = {}
    cuts = []
    digest = hashlib.sha256()
    for b, row in enumerate(ranks.rows):
        cuts.append(row[0] if len(row) == ranks.width else 0)
        digest.update((str(row)+"\n").encode())
        for x in row:
            union.setdefault(x, b)
    if union != bound.first or cuts != bound.cut:
        raise ValueError("rank mismatch")
    # Row b is exactly the union values with first <= b and x >= cut[b].
    return {"budgets": len(cuts)-1, "distinct": len(union), "row_entries": sum(map(len, ranks.rows)),
            "width": ranks.width, "rows_sha256": digest.hexdigest()}


def run(work, phase, tags, revision):
    work.mkdir(parents=True, exist_ok=True)
    table = work/"one.bin"
    table.write_bytes(audit.TABLE)
    records = work/(phase+".jsonl")
    if records.exists():
        raise FileExistsError("choose a fresh work directory or another phase")

    def record(data):
        line = json.dumps({"commit": revision, **data}, sort_keys=True)
        with records.open("a") as out:
            out.write(line+"\n")
        print(line, flush=True)

    bound = ranks = None
    if phase == "rank":
        t = clock()
        bound = RankBound(audit.BUDGET, audit.WIDTH)
        build = measure(t)
        t = clock()
        ranks = audit.Ranks()
        replay = measure(t)
        record({"build": build, "replay": replay, **compare(bound, ranks)})
    elif phase != "old":
        raise ValueError(phase)
    for tag in tags:
        n, v = CASES[tag]
        path = work/f"{tag}-{phase}.jsonl.gz"
        bad = work/f"{tag}-{phase}.bad.gz"
        result = generate(tag, phase, path, revision, bound)
        result["body_sha256"] = mutate(path, bad, n, v)
        if not tag.startswith("m") or int(tag[1:]) >= 67:
            ub = ROOT/f"certificates/exp0009/EXP0009-{tag.upper()}-UB{v}.json"
            cert = json.loads(ub.read_text())
            if (int(cert["n"]), cert["ones"]) != (n, v):
                raise ValueError("wrong upper bound statement")
            result["upper"] = command(["certificates/verify.py", ub])
        if phase == "old":
            checks = old_checks(tag, path, bad, table)
        else:
            checks = ranked_checks(tag, path, bad, ranks)
        record({"phase": phase, "tag": tag, "n": n, "v": v, **result, **checks})


if __name__ == "__main__":
    start = clock()
    work, phase = Path(sys.argv[1]).resolve(), sys.argv[2]
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    run(work, phase, sys.argv[3:], revision)
    print("phase", phase, measure(start), "children", resource.getrusage(resource.RUSAGE_CHILDREN))

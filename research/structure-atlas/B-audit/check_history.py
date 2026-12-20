"""Recheck the EXP-0005 corpus, Lean input generation and historical fingerprints."""
from hashlib import sha1, sha256
from pathlib import Path
import subprocess
import sys
import tempfile

from audit_common import digest, lines, manifest, need, obj


def command(root, *args):
    return subprocess.run([sys.executable, "-I", *map(str, args)], cwd=root,
                          capture_output=True, text=True, check=True).stdout


def historical(a, work):
    root = a.parents[2]
    gen = manifest(a)["runs"]
    first = (root/"experiments/EXP-0001-m61-benchmark-reproduction/README.md").read_text()
    third = (root/"experiments/EXP-0003-independent-verification/README.md").read_text()
    fourth = (root/"research/EXP-0004-independent-proof-audit/README.md").read_text()
    need(digest(work/"400m/cost.bin") in first, "EXP-0001")
    h = digest(work/"100m/cost.bin")
    need(h == gen["100m"]["files"]["cost.bin"]["sha256"] and h[:8]+"…"+h[-8:] in third,
         "EXP-0003")
    need("4f286d1546ce3d64c988a740dc8542e4a419822a2cd3033e4fd6d65746135752" in third,
         "old gzip reference")
    main = next(r for r in lines(a/"history.jsonl") if r["source"] == "main" and r["tag"] == "m61")
    need(main["records"] == 3068111 and main["body_sha256"] in fourth, "old body reference")
    print("EXP-0001 / 0003 / 0004 fingerprints reconciled")


def corpus(a, work):
    root = a.parents[2]
    expected = manifest(a)["verification"]["EXP-0005"]
    base = root/"experiments/EXP-0005-checker-hardening"
    files = base/"corpus"
    data = files/"tables/t2000.bin"
    h = digest(data)
    need(h == expected["prefix_sha256"] and data.read_bytes() ==
         (work/"1m/cost.bin").read_bytes()[:2001], "seed table")
    result = command(root, base/"run_corpus.py", "--tables", *sorted((files/"tables").glob("*.bin")),
                     work/"100m/cost.bin", "--certs", files).splitlines()
    passed = {Path(s.split("  ")[1]).name for s in result if s.startswith("ACCEPT  ")}
    need(passed == {"baseline.jsonl", "gz_ok.jsonl.gz", "header_reserialised.jsonl",
                    "trivial_claim_ok.jsonl"} and len(result) == 39 and
         sum(s.startswith("REJECT  ") for s in result) == 35, "EXP-0005")
    for name in sorted(passed):
        f = files/"impl"/name
        n, j = (3**20, 1) if name.startswith("trivial") else (2**21-1, 43)
        need(f"||{n}|| > {j}" in command(root, "certificates/lower/check_lower.py", f, data,
                                        "--target", n, "--claim-gt", j, "--table-sha256", h), name)
        strict = "research/EXP-0004-independent-proof-audit/tools/check_lower_strict.py"
        need(f"||{n}|| > {j}" in command(root, strict, f, data, n, j, h), name)
    print("EXP-0005", len(result), "inputs, 35 rejects, 4 accepted with both pins")


def generated(a, index=None):
    """Use a full checkout, or compare to a tab-separated Git blob inventory."""
    sys.path.insert(0, str(a))
    import bindings
    expected = manifest(a)["verification"]["python_lean_inputs"]
    ids = None
    if index is not None:
        ids = {s.split("\t")[1]: s.split("\t")[0] for s in index.read_text().splitlines()}
    with tempfile.TemporaryDirectory() as d:
        table = bindings.generate(Path(d))
        for filename, h in table.items():
            raw = (Path(d)/filename).read_bytes()
            if ids is None:
                need(raw == (a.parents[2]/"lean-cert"/filename).read_bytes(), filename)
            else:
                oid = sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
                need(oid == ids[filename], filename)
            need(sha256(raw).hexdigest() == h, h)
        aggregate = sha256(bindings.encode(table).encode()).hexdigest()
        need(expected == dict(count=len(table), sha256=aggregate), "Lean inputs")
        print("Lean input files", len(table), aggregate)


def run(a, work, index=None):
    historical(a, work)
    corpus(a, work)
    generated(a, index)


if __name__ == "__main__":
    run(*(Path(x).resolve() for x in sys.argv[1:]))

"""Replay the scoped E checks from local Git objects or a byte-identical export."""
import argparse
from hashlib import sha256
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
LAB = Path("research/sparse-exponents")
A, B, D = (LAB / name for name in ("A-literature", "B-constructions", "D-referee"))
PY = [sys.executable, "-I", "-B"]
NODE = ["node", "--single-threaded", "--max-old-space-size=256", A / "replay.mjs"]
ROWS = "05aa0e56950a8ca53236b29bee671406ba7159bfd230625a7acca78dc46d8ae9"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def extract(root, export):
    # Check every blob before executing any program from the supplied snapshots.
    manifest = (HERE / "inputs.txt").read_text(encoding="ascii").splitlines()
    for entry in manifest:
        ref, expected, path = entry.split()
        raw = ((export / path).read_bytes() if export else
               subprocess.check_output(["git", "show", f"{ref}:{path}"]))
        actual = subprocess.check_output(["git", "hash-object", "--stdin"], input=raw)
        require(actual.decode().strip() == expected, ("wrong blob", path))
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)
        if target.suffix in (".json", ".jsonl"):
            folder = "base" if path.startswith("experiments/") else "B"
            flat = root / "inputs" / folder / target.name
            flat.parent.mkdir(parents=True, exist_ok=True)
            flat.write_bytes(raw)
    print("verified blobs", len(manifest), flush=True)


def replay(root):
    def run(*cmd, **kwargs):
        return subprocess.run(cmd, cwd=root, check=True, **kwargs)

    run(*PY, HERE / "verify.py")
    run(*PY, HERE / "regression.py", A / "certificate.py")
    run(*PY, D / "audit_a.py", "--write", "csv")
    run(*PY, A / "certificate.py", "--emit", "a.csv")
    raw = (root / "a.csv").read_bytes()
    require(raw == (root / "csv/canonical.csv").read_bytes(), "A / D2 mismatch")
    run(*NODE, input=raw)
    bad = subprocess.run(NODE, cwd=root, capture_output=True,
                         input=(root / "csv/wide.csv").read_bytes())
    require(bad.returncode != 0 and b"assert(-28668n <= h && h <= 45987n)" in bad.stderr,
            "wrong Node rejection")
    run(*PY, A / "audit.py", "a.csv")

    # The original B modules import siblings by name, so keep their directory.
    py_b = [sys.executable, "-E", "-s", "-B"]
    subprocess.run([*py_b, "-m", "unittest", "-v"], cwd=root / B, check=True)
    for script, args, data in [("construct.py", ["rows.csv"], "summary.json"),
                               ("transfer.py", [], "projection.json")]:
        result = run(*py_b, B / script, *args, stdout=subprocess.PIPE)
        require(result.stdout == (root / B / data).read_bytes(), ("B mismatch", data))
    require(sha256((root / "rows.csv").read_bytes()).hexdigest() == ROWS, "B rows")
    run(*PY, D / "audit_barrier.py")
    run(*PY, D / "audit_b.py", "inputs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path, help="directory with the pinned paths")
    opt = parser.parse_args()
    start, cpu = time.monotonic(), time.process_time()
    with tempfile.TemporaryDirectory() as tmp:
        extract(Path(tmp), opt.export)
        replay(Path(tmp))
    children = resource.getrusage(resource.RUSAGE_CHILDREN)
    used = time.process_time() - cpu + children.ru_utime + children.ru_stime
    print("PASS wall_s %.4f cpu_s %.4f max_child_rss_Linux_KiB %d" %
          (time.monotonic()-start, used, children.ru_maxrss))

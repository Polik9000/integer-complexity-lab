"""Reproduce D2 §3.2 and exercise the real CLI before and after the patch.

Run from the repository root with A's Git object available, or supply an
export of the pinned certificate.py. Only a temporary copy is modified.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

A = "5209806eee480e0d86f4a0b855612caebd8df7e5"
SOURCE = "research/sparse-exponents/A-literature/certificate.py"
ORIGINAL = "220b044078dbc16d66b9d17cf0abc557f71aefa7b66e38f926326bae639b5bf3"
CANONICAL = "e3e8e0d67356f1aacda1e4719d6e2b322ce439df897ea4279b02f2a7f4d29caa"
WIDE = "70537d45cfe6d2fec3333df06e84839da5391580ec9744cac39a7898dfaa2d38"


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def exercise(root, original):
    require(sha256(original).hexdigest() == ORIGINAL, "wrong input revision")
    source = root / SOURCE
    source.parent.mkdir(parents=True)
    source.write_bytes(original)

    def cli(mode, name, rejection=None):
        out = subprocess.run([sys.executable, "-I", SOURCE, mode, name],
                             cwd=root, text=True, capture_output=True, timeout=60)
        if rejection is not None:
            require(out.returncode != 0 and out.stderr.rstrip().endswith(
                "ValueError: " + rejection), (name, out.returncode, out.stderr))
            return
        require(out.returncode == 0, (name, out.stderr))
        return json.loads(out.stdout)

    cli("--emit", "original.csv")
    raw = (root / "original.csv").read_bytes()
    require(sha256(raw).hexdigest() == CANONICAL, "canonical CSV")
    lines = raw.splitlines(keepends=True)
    require(len(lines) == 20160 and lines[23] == b"2808,2\n", "state 23")
    low = min(int(line.split(b",")[0]) for line in lines)

    def mutant(span):
        rows = lines.copy()
        rows[23] = f"{low + span},2\n".encode("ascii")
        name = f"span-{span}.csv"
        (root / name).write_bytes(b"".join(rows))
        return name

    wide = mutant(1031476)
    require(sha256((root / wide).read_bytes()).hexdigest() == WIDE, "D2 mutation")
    require(cli("--check", wide)["csv_sha256"] == WIDE, "original failed to reproduce")
    print("Before patch: D2 mutation accepted")

    patch = Path(__file__).resolve().with_name("fix-certificate.patch")
    subprocess.run(["git", "apply", "--no-index", str(patch)], cwd=root, check=True)
    cli("--emit", "patched.csv")
    require((root / "patched.csv").read_bytes() == raw, "generator changed")
    result = cli("--check", "patched.csv")
    require(result["csv_sha256"] == CANONICAL and result["rejected_controls"] == 5,
            "canonical certificate or embedded controls")
    cli("--check", wide, "potential span")
    cli("--check", mutant(80000), "potential span")
    cli("--check", mutant(79999))
    # Absolute height is immaterial. A width-only check must accept this.
    (root / "shift.csv").write_bytes(b"".join(
        str(int(u) + 10**6).encode("ascii") + b"," + p
        for u, p in (line.split(b",") for line in lines)))
    cli("--check", "shift.csv")
    print("After patch: unchanged CSV, 5 controls, 74655/79999/shift accepted,"
          " 80000/1031476 rejected for potential span")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("export", type=Path, nargs="?", help="pinned A certificate.py")
    opt = parser.parse_args()
    data = (opt.export.read_bytes() if opt.export else
            subprocess.check_output(["git", "show", f"{A}:{SOURCE}"]))
    with tempfile.TemporaryDirectory() as tmp:
        exercise(Path(tmp), data)

"""Reproduce the tracked Python-generated Lean inputs. No invocation of Lean."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from core import ROOT, digest, encode, require
from replay import check_pins


def generate(work):
    base = ROOT / "lean-cert"
    check_pins(ROOT, "main")
    for item in ("lean-toolchain", "lake-manifest.json"):
        shutil.copyfile(base/item, work/item)
    (work / "data/certs").mkdir(parents=True)
    (work / "ICLCert/Data").mkdir(parents=True)

    def invoke(script, *args):
        subprocess.run([sys.executable, "-I", base/"scripts"/script, *args], cwd=work, check=True)

    for k in (20, 24, 30, 40):
        cert = f"data/certs/k{k}.jsonl.gz"
        shutil.copyfile(base/cert, work/cert)
        invoke("gen_lean_data.py", "text", cert, f"data/k{k}", "1")
        if k != 40:
            invoke("gen_lean_data.py", "terms", cert, f"ICLCert/Data/K{k}.lean", f"K{k}")
    for tag in ("K20", "K30", "K30F", "K40", "K40F"):
        rel = Path("data/kp")/tag/"MANIFEST.json"
        m = json.loads((base/rel).read_text())
        invoke("gen_kpilot.py", *m["arguments"])
        require((base/rel).read_bytes() == (work/rel).read_bytes(), tag)
    paths = sorted(p for p in work.rglob("*")
                   if p.is_file() and p.relative_to(work).parts[0] in ("data", "ICLCert")
                   and p.parent != work/"data/certs")
    return {p.relative_to(work).as_posix(): digest(p) for p in paths}


def compare(work):
    table = generate(work)
    for name, value in table.items():
        require(value == digest(ROOT/"lean-cert"/name), name)
    return dict(count=len(table), sha256=sha256(encode(table).encode()).hexdigest())


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        print(encode(compare(Path(d))))

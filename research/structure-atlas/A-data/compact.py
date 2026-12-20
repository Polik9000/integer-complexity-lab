"""Generate and independently check the large byte-only layer."""
import json
import mmap
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from atlas import build_table, encode, measure, metadata, require
from core import HERE, parse
from algorithms.exact_table import optimal_expression

EXPECTED = {
    100_000_000: "34dbc4da4f105ff7cc01942a6d7b491efba5bceee44bbad87fb0540e461b38f6",
    400_000_000: "939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f",
}


def run_check(cost, flags):
    with tempfile.TemporaryDirectory() as work:
        exe = Path(work)/"validate"
        subprocess.run(["gcc", "-O3", "-Wall", "-Wextra", "-Werror", "-std=gnu11",
                        HERE / "compact.c", "-o", exe], check=True)
        return json.loads(subprocess.check_output([exe, cost, flags]))


def make(out, n):
    t = time.monotonic()
    out.mkdir(parents=True)
    file, flags = out/"cost.bin", out/"flags.bin"
    info = {"N": n, "cost": build_table(n, file), "built": measure(t)}
    info["statistics"] = run_check(file, flags)
    info["files"] = {p.name: metadata(p) for p in (file, flags)}
    if n in EXPECTED:
        require(info["files"]["cost.bin"]["sha256"] == EXPECTED[n], "historical digest")
    checkpoints = {1: 1, 11: 8, 1439: 26, 193707721: 58, 353942782: 63, 353942783: 63}
    for k in range(1, n.bit_length()):
        checkpoints[2**k] = 2*k
    with file.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as c:
        controls = {}
        for m, v in sorted(checkpoints.items()):
            if m <= n:
                require(c[m] == v, ("reference", m))
                expr = optimal_expression(m, c)
                parse(expr, m, v)
                controls[str(m)] = [v, expr]
        (out/"controls.json").write_text(encode(controls)+"\n")
    info["files"]["controls.json"] = metadata(out/"controls.json")
    info["controls"] = len(controls)
    info["total"] = measure(t)
    (out/"run.json").write_text(encode(info)+"\n")
    return info


if __name__ == "__main__":
    print(encode(make(Path(sys.argv[1]), int(sys.argv[2]))))

"""CSV index of all archived values above 1. Optional cross-check against a compact run."""
import csv
import json
import mmap
from pathlib import Path
import sys

from archive import load_checked
from atlas import metadata
from core import encode, require, selfridge_floor, splits


def export(data, out):
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["n", "c_exact", "upper_bound", "lower_bound", "root_scope",
                     "known_roots", "basis"])
    for n, r in sorted(data.items()):
        u = r["cost"]
        writer.writerow([str(n), u if r["exact"] else None, u,
                         u if r["exact"] else selfridge_floor(n), r["scope"],
                         len(r["roots"]), r["basis"]])


def compare(data, c):
    tally = {"keys": 0, "roots": 0, "exact": 0}
    for n, r in data.items():
        if n >= len(c):
            continue
        require(c[n] <= r["cost"] and (not r["exact"] or c[n] == r["cost"]), n)
        require(r["factors"] is not None, n)
        complete = set(splits(n, c, r["factors"]))
        known = set(r["roots"])
        require(known <= complete and (r["scope"] != "ALL" or known == complete), n)
        tally["keys"] += 1
        tally["roots"] += len(known)
        tally["exact"] += int(r["exact"])
    return tally


def cross(data, folder):
    run = json.loads((folder/"run.json").read_text())
    path = folder / "cost.bin"
    require(metadata(path) == run["files"]["cost.bin"], "cost")
    with path.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as c:
        require(run["N"]+1 == len(c), "size")
        return dict(compare(data, c), N=run["N"], cost_sha256=run["files"]["cost.bin"]["sha256"])


if __name__ == "__main__":
    if len(sys.argv) == 1:
        export(load_checked(), sys.stdout)
    elif len(sys.argv) == 2:
        print(encode(cross(load_checked(), Path(sys.argv[1]))))
    else:
        sys.exit("Usage: sparse.py [compact-or-dense-directory]")

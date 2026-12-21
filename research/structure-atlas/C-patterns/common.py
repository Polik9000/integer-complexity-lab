"""Public entry points gate their inputs here before analysis."""

import csv
import hashlib
import importlib
import os
import sys
from pathlib import Path

W, A, B = (Path(os.environ[key]).resolve() for key in ("W", "A", "B"))
DISC, WDISC = 200_000, 10_000_000


def need(ok, what):
    if not ok:
        raise ValueError(what)


def pinned(path, sha):
    need(hashlib.sha256(path.read_bytes()).hexdigest() == sha, path.name)


def gate(*folders):
    pinned(B / "preflight.py", "3906fd88323dc2c5e30f6490252eab0bde78c2e020384ae8d364de0d45280508")
    pinned(
        B / "audit_common.py", "2bc8186bd5320499503876a88cd89da0ee8ecd914648035753bd4d3d9788248a"
    )
    sys.path.insert(0, str(B))
    pf = importlib.import_module("preflight")
    m = pf.manifest(A)
    for name in folders:
        n = {"1m": 1_000_000, "400m": 400_000_000}[name]
        run = m["runs"][name]
        need(run["N"] == n and not run.get("archive"), name)
        if name == "1m":
            need(run["seed"] == 20261220, "seed")
        pf.fixed(A, W / name)


def admitted():
    gate()
    status = B / "sparse-status.csv"
    pinned(status, "82405efac4b6ab255eafa19f2282365aca6f81d222802de543b6f42aaeb75509")

    def index(path):
        with path.open() as f:
            rows = list(csv.DictReader(f))
        keys = [r["n"] for r in rows]
        need(len(keys) == len(set(keys)) == 739, "size or duplicates")
        need(all(str(int(n)) == n and int(n) > 1 for n in keys), "key form")
        return dict(zip(keys, rows))

    src, mask = index(A / "sparse.csv"), index(status)
    need(src.keys() == mask.keys(), "join")
    out = {}
    for key, row in mask.items():
        p = row["independent_exact"]
        if p:
            need(p == src[key]["c_exact"] == str(int(p)), ("price", key))
            out[int(key)] = int(p)
    need(len(out) == 606 and sum(n > 400_000_000 for n in out) == 282, "admissions")
    return out


def weight(x, b=3):
    s = 0
    while x:
        x, r = divmod(x, b)
        s += r
    return s

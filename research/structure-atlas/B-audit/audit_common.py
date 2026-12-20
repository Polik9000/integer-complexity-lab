"""Frozen inputs for Atlas B2. Arguments use the A-data directory, not repo root."""
from hashlib import sha256
import json
from pathlib import Path
import sys

BASE = "3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8"
A_SHA = "70d0c6226ec4da40e581334ff473f6e300f90d73"
MANIFEST = "73dba8f1e84ccd843c425e55f65933cd68d667c31302ff3f34d33c5fb9e75bbb"
B1_ROWS = "efa3fb56d43b4df43ffc9c9503ec3d7697c753970d94ad691993f4ae445b8fa1"
CATEGORIES = ("leaf", "add-only", "mul-only", "both")


def need(test, detail):
    if not test:
        raise ValueError(detail)


def digest(path):
    h = sha256()
    with path.open("rb") as f:
        for buf in iter(lambda: f.read(1 << 20), b""):
            h.update(buf)
    return h.hexdigest()


def unique(items):
    result = dict(items)
    need(len(result) == len(items), "duplicate JSON key")
    return result


def obj(path):
    return json.loads(path.read_text(), object_pairs_hook=unique)


def lines(path):
    return [json.loads(s, object_pairs_hook=unique) for s in path.read_text().splitlines()]


def manifest(a):
    path = a / "MANIFEST.json"
    need(digest(path) == MANIFEST, path)
    m = obj(path)
    need(m["revisions"]["main"] == BASE, "base")
    for name, spec in m["files"].items():
        file = a / name
        need(file.stat().st_size == spec["bytes"] and digest(file) == spec["sha256"], name)
        if "rows" in spec:
            need(len(file.read_bytes().splitlines()) == spec["rows"] + name.endswith(".csv"), name)
    return m


def inputs(a, pr13, pr15):
    manifest(a)
    for name, directory in [("main", a.parents[2]), ("pr13", pr13), ("pr15", pr15)]:
        entry = obj(a / "inputs.json")[name]
        for rel, h in entry["files"].items():
            need(digest(directory / rel) == h, (name, rel))
        print(name, entry["commit"], len(entry["files"]))


if __name__ == "__main__":
    inputs(*(Path(p).resolve() for p in sys.argv[1:]))

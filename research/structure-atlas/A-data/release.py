"""Verify tracked files and optional regenerated directories against the release manifest."""
import argparse
import io
import json
from pathlib import Path

from archive import load_checked
from atlas import metadata
from core import HERE, require
from sparse import export


def inspect(out, expected):
    info = json.loads((out/"run.json").read_text())
    for key in ("N", "archive", "seed", "cost", "check", "controls", "statistics"):
        require(info.get(key) == expected.get(key), (out, key))
    for name, spec in expected["files"].items():
        require(info["files"][name] == spec and metadata(out/name) == spec, (out, name))
    return len(expected["files"])


def verify(dirs):
    manifest = json.loads((HERE / "MANIFEST.json").read_text())
    for name, spec in manifest["files"].items():
        file = HERE / name
        require(metadata(file) == {key: spec[key] for key in ("bytes", "sha256")}, name)
        if "rows" in spec:
            n = len(file.read_bytes().splitlines()) - int(file.suffix == ".csv")
            require(n == spec["rows"], name)
    check = io.StringIO()
    export(load_checked(), check)
    require(check.getvalue().encode() == (HERE/"sparse.csv").read_bytes(), "sparse.csv")
    print("tracked files:", len(manifest["files"]))
    for d in dirs:
        require(d.name in manifest["runs"], ("use a run name from MANIFEST.json", d))
        print(d.name, "generated files:", inspect(d, manifest["runs"][d.name]))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directories", type=Path, nargs="*")
    verify(p.parse_args().directories)

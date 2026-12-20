"""Verify tracked files and optional regenerated directories against the release manifest."""
import argparse
import io
from pathlib import Path

from archive import load_checked
from core import HERE, digest, require
from snapshot import REVISED_TOOLS, manifest, match, metadata, preflight
from sparse import export


def inspect(out, expected):
    info = preflight(out)
    match(info, expected)
    return len(info["files"])


def verify(dirs):
    frozen = manifest()
    for name, spec in frozen["files"].items():
        if name in REVISED_TOOLS:
            continue
        file = HERE / name
        require(metadata(file) == {key: spec[key] for key in ("bytes", "sha256")}, name)
        if "rows" in spec:
            n = len(file.read_bytes().splitlines()) - int(file.suffix == ".csv")
            require(n == spec["rows"], name)
    for name, expected in REVISED_TOOLS.items():
        require(name.endswith(".py") and digest(HERE / name) == expected, name)
    check = io.StringIO()
    export(load_checked(), check)
    require(check.getvalue().encode() == (HERE/"sparse.csv").read_bytes(), "sparse.csv")
    print("original files:", len(frozen["files"].keys() - REVISED_TOOLS.keys()),
          "revised tools and tests:", len(REVISED_TOOLS))
    for d in dirs:
        require(d.name in frozen["runs"], ("use a run name from MANIFEST.json", d))
        print(d.name, "generated files:", inspect(d, frozen["runs"][d.name]))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directories", type=Path, nargs="*")
    verify(p.parse_args().directories)

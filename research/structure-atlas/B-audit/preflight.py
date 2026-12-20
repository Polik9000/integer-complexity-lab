"""Check a closed, read-only snapshot of a named Atlas A run against the frozen release."""
import json
from pathlib import Path
import sys

from audit_common import digest, manifest, need, obj


def fixed(a, folder):
    """Proposed preflight for a local copy of a published run, before any query."""
    trusted = manifest(a)["runs"][folder.name]
    local = obj(folder/"run.json")
    for field in ("N", "archive", "seed", "cost", "check", "controls", "statistics", "files"):
        need(json.dumps(local.get(field), sort_keys=True) ==
             json.dumps(trusted.get(field), sort_keys=True), ("run", field))
    for name, spec in trusted["files"].items():
        f = folder/name
        need(f.stat().st_size == spec["bytes"] and digest(f) == spec["sha256"], name)
    for ext in ("-wal", "-shm", "-journal"):
        need(not (folder/("atlas.sqlite"+ext)).exists(), "use a closed snapshot")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit("usage: preflight.py A-data RUN [RUN ...]")
    for name in sys.argv[2:]:
        fixed(Path(sys.argv[1]).resolve(), Path(name).resolve())
        print("verified", name)

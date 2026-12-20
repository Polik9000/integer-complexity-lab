"""Destructive negative controls in a temporary directory only."""

import importlib
import json
import tempfile
from pathlib import Path

from common import A, W, gate

gate("1m", "400m")
pf = importlib.import_module("preflight")
with tempfile.TemporaryDirectory() as tmp:
    dst = Path(tmp) / "1m"
    dst.mkdir()
    original = W / "1m"
    run = (original / "run.json").read_text()
    for name in ("cost.bin", "atlas.sqlite"):
        (dst / name).symlink_to(original / name)

    def rejected(label):
        try:
            pf.fixed(A, dst)
        except ValueError:
            print("rejected", label)
            return
        raise AssertionError(label)

    def reset():
        (dst / "run.json").write_text(run)

    reset()
    pf.fixed(A, dst)
    altered = json.loads(run)
    altered["N"] += 1
    (dst / "run.json").write_text(json.dumps(altered))
    rejected("N")
    (dst / "run.json").write_text('{"N":1000000,' + run.lstrip()[1:])
    rejected("duplicate key")
    reset()
    sidecar = dst / "atlas.sqlite-wal"
    sidecar.touch()
    rejected("sidecar")
    sidecar.unlink()
    cost = dst / "cost.bin"
    cost.unlink()
    bad = bytearray((original / "cost.bin").read_bytes())
    bad[4] = 5
    cost.write_bytes(bad)
    rejected("one byte")
    altered = json.loads(run)
    altered["files"]["cost.bin"]["sha256"] = pf.digest(cost)
    (dst / "run.json").write_text(json.dumps(altered))
    rejected("renewed local digest")

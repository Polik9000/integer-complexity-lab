"""Generate (or compare to) the C manifest from the verified release."""

import hashlib
import json
from pathlib import Path

from common import A, B, admitted, gate

gate("1m", "400m")
admitted()
release = json.loads((A / "MANIFEST.json").read_text())


def spec(path):
    body = path.read_bytes()
    return {"bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}


paths = sorted(
    p
    for pattern in ("*.py", "*.cpp", "*.sh", "*.md", "tests/*.py", "data/*")
    for p in Path(".").glob(pattern)
    if p.is_file()
)
result = {
    "schema": "icl-atlas-c/1",
    "pins": {
        "main": "3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8",
        "A": "70d0c6226ec4da40e581334ff473f6e300f90d73",
        "B": "c847aec7416d14e6d1ba49b5699003cedb3f62a4",
        "first": "a429f7243caa02ec9a89611f56c5cb917c60a949",
        "lock": "7e7f6e03a083743d9b3bb4122437b2b2280c2c0e",
        "first_held_out": "a9f3952d4af706ac526c3d8a1f002f3bf33c470b",
        "core_analysis": "cca98d36b44ea06a7b3804b69e649f0d36459fd0",
    },
    "A_manifest": spec(A / "MANIFEST.json"),
    "A_sparse": spec(A / "sparse.csv"),
    "B_dependencies": {
        p: spec(B / p)
        for p in (
            "audit_common.py",
            "preflight.py",
            "sparse-status.csv",
            "CORRECTIONS.md",
            "AUDITED-RANGES.md",
        )
    },
    "A_outputs": {
        name: {k: release["runs"][name][k] for k in ("N", "files")} for name in ("1m", "400m")
    },
    "A_dense_seed": 20261220,
    "C_seed": None,
    "discovery_end": {"roots": 200000, "flags_and_prices": 10000000},
    "sparse_counts": {"keys": 739, "admitted": 606, "admitted_above_400m": 282},
    "analysis_files": {str(p): spec(p) for p in paths},
}
print(json.dumps(result, sort_keys=True, indent=2))

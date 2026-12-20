"""Validation against Atlas A at 70d0c6226ec4da40e581334ff473f6e300f90d73.

The reviewed checkout supplies this trust anchor. Keep replay's imports isolated
from the main algorithms until it has selected the historical source tree.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MANIFEST_SHA256 = "73dba8f1e84ccd843c425e55f65933cd68d667c31302ff3f34d33c5fb9e75bbb"
REVISED_TOOLS = {
    "../../../certificates/verify.py": "2032797936c213cd4b50a4cc755381c17d30c1cd218b578db222a0866e5092a9",
    "archive.py": "70de165ba1dbaae3b33e1501b8fcef3e3c2ef4f056743cd622b2f43212f5afb4",
    "atlas.py": "7e1b318d6aafa254ab9db55b1916285c26a4fbe3f119c824f0543d39122febed",
    "controls.py": "53961d426d19348cf7f47a57e2024a022dcb634d9cb44e1d668649eed19a72d4",
    "inventory.py": "428294f4b517c9c9aa1661dbdc129fb80f36cdc2b5f145319c84ecb5793cf1e0",
    "release.py": "f63ccef0049f6fac798ee5d16b2e07e6db6718d682ceed90c834d9da130bcbf2",
    "replay.py": "94157f96fd2c1cf971249125e998a297613d8e9137d66a117baa20d1ad00b1cd",
    "sparse.py": "a23839c749247464db00ef0d7a2e61f1e20cfd86c3e77a8dcc9509cb292ba67a",
    "wide.py": "307386618fdefaf193917aa0ea70492f6085ca9dcb563ca548e2e9645a61ab1f",
    "../../../tests/test_atlas_corrections.py": "6278cc38307a4578c9d7bbce47841d488a89489121ebea2d47a93fcef77b2a6d",
}
SQL = frozenset(("cost.bin", "atlas.sqlite"))
COMPACT = frozenset(("cost.bin", "flags.bin", "controls.json"))
FIELDS = {"N", "archive", "seed", "cost", "check", "controls", "statistics", "files"}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def invalid(token):
    raise ValueError(f"invalid JSON number {token}")


def decode(raw):
    return json.loads(raw, object_pairs_hook=unique, parse_constant=invalid)


def manifest():
    raw = (HERE / "MANIFEST.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != MANIFEST_SHA256:
        raise ValueError("unrecognized Atlas A manifest")
    return decode(raw)


def pinned(name):
    raw = (HERE / name).read_bytes()
    if hashlib.sha256(raw).hexdigest() != manifest()["files"][name]["sha256"]:
        raise ValueError(f"unsealed data: {name}")
    return raw


def metadata(path):
    from core import digest
    return {"bytes": path.stat().st_size, "sha256": digest(path)}


def closed(out):
    for suffix in ("-wal", "-shm", "-journal"):
        sidecar = out / ("atlas.sqlite" + suffix)
        if sidecar.exists() or sidecar.is_symlink():
            raise ValueError("use a closed SQLite snapshot")


def same(actual, expected):
    # JSON equality must distinguish booleans, integers and floating-point values.
    return json.dumps(actual, sort_keys=True, allow_nan=False) == json.dumps(
        expected, sort_keys=True, allow_nan=False)


def match(info, expected):
    for key in sorted(FIELDS):
        if (key in info) != (key in expected) or not same(info.get(key), expected.get(key)):
            raise ValueError(f"run mismatch: {key}")


def preflight(out, kind=None, *, local=False):
    """Check all bytes before use. Local SQL builds additionally need check_data."""
    expected = manifest()["runs"].get(out.name)
    if expected is None and not (local and kind == SQL):
        raise ValueError(f"unknown release run: {out.name}")
    info = decode((out / "run.json").read_bytes())
    if not isinstance(info, dict) or set(info) - FIELDS - {"built", "total", "sqlite"}:
        raise ValueError("invalid run metadata")
    if expected is not None:
        match(info, expected)
    files = info.get("files")
    if not isinstance(files, dict) or (kind is not None and set(files) != kind):
        raise ValueError("wrong run kind")
    # Only published file names or the two fixed names of a local SQL build.
    closed(out)
    for name, spec in files.items():
        path = out / name
        if path.is_symlink() or not same(metadata(path), spec):
            raise ValueError(f"file mismatch: {name}")
    return info

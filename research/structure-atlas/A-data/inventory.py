"""Verify the mapping from the proof ledger to all original and raised files."""
import gzip
import hashlib
from pathlib import Path
import sys

from core import ROOT, encode, require
from replay import SEED, read
from snapshot import decode, pinned


def paths(folder, r):
    tag = r["tag"]
    if r["method"] == "committed/v2+strict":
        k = tag[1:]
        return (ROOT / f"lean-cert/data/certs/k{k}.jsonl.gz", folder / f"k{k}.raised.gz")
    kind = "rank" if r["method"] == "rank/cover" else "old"
    return folder / f"{tag}.{kind}.gz", folder / f"{tag}.{kind}.bad.gz"


def inventory(folder):
    require((folder/"lower.jsonl").read_bytes() == pinned("lower.jsonl"),
            "not the released ledger")
    require((folder/"one.bin").read_bytes() == bytes([0, 1]), "seed")
    for r in read(folder/"lower.jsonl"):
        for raised, path in enumerate(paths(folder, r)):
            raw = gzip.decompress(path.read_bytes())
            header, data = raw.split(b"\n", 1)
            h = decode(header)
            require((h["target"], h["claim_gt"], h["table"]["sha256"]) ==
                    (r["n"], r["gt"]+raised, SEED), path)
            require(data.count(b"\n") == r["records"]+1, path)
            end = data.rsplit(b"\n", 3)
            claim = decode(end[-3])
            require((claim["m"], claim["j"]) == (int(r["n"]), r["gt"]+raised), path)
            if not raised:
                require(hashlib.sha256(data).hexdigest() == r["body_sha256"], path)
                original = (h, claim, hashlib.sha256(b"\n".join(end[:-3])).digest(), end[-2])
                h["claim_gt"] += 1
                claim["j"] += 1
            else:
                require((h, claim, hashlib.sha256(b"\n".join(end[:-3])).digest(), end[-2]) == original, path)
            yield dict(file=path.name, raised=bool(raised), raw_bytes=len(raw),
                       raw_sha256=hashlib.sha256(raw).hexdigest())


if __name__ == "__main__":
    for item in inventory(Path(sys.argv[1])):
        print(encode(item))

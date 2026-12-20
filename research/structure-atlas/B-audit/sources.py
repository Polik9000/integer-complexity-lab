"""Make small, immutable comparison targets from external material (see SOURCES.md)."""
import argparse
import hashlib
import json
from pathlib import Path
import re

SCOPE = {
    # sequence: (start, number of terms)
    "A005245": (1, 79), "A195101": (1, 64), "A210659": (1, 87),
    "A213923": (1, 78), "A005520": (1, 33), "A005421": (1, 33),
    "A244743": (0, 6), "Ekhad": (1, 8000),
}
# Git LFS metadata, independent of the extracted sequence entries.
# (size, sha256 of b-file bytes, trailing blank lines after the last row)
B_FILES = {
    "A005245": (78877, "85c2a85b9cc8e2d390f85357bd439e3b6d0e12705fe2d9fae41ea6d54625f0ab", 6),
    "A195101": (101881, "ad8ee10e670e6a87c3a42804757ecd1793aa8244aa9f54345005425a531494cb", 0),
    "A210659": (68895, "e29f4bf9589f9074dfad7897002497493130e9e7439c8bfdfb004758dc333d95", 0),
    "A213923": (78910, "9aa30dfac9776cfdf85ec7642f7f714566731c918bcf2ff14d91351548ec3f2b", 22),
}
LOCK = Path(__file__).with_name("sources.json")


def encode(offset, terms):
    return "".join(f"{i} {v}\n" for i, v in enumerate(terms, offset)).encode("ascii")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def extract(directory):
    samples = {}
    for key, (start, count) in SCOPE.items():
        if key == "Ekhad":
            text = (directory / "oArithFormulas1").read_text(encoding="ascii")
            part = text.split("sequence of minimal lengths", 1)[1]
            raw = part.split("[", 1)[1].split("]", 1)[0]
            terms = [int(x) for x in raw.split(",")]
            if len(terms) != 8000 or any(v < 1 or v % 2 == 0 for v in terms):
                raise ValueError("unexpected lengths block")
        else:
            text = (directory / f"{key}.seq").read_text(encoding="utf-8")
            offset = re.search(rf"^%O {key} (\d+),", text, re.M)
            if not offset or int(offset[1]) != start:
                raise ValueError(f"{key} offset mismatch")
            raw = "".join(re.findall(rf"^%[STU] {key} (.+)$", text, re.M))
            terms = [int(x) for x in raw.split(",")]
        if len(terms) < count:
            raise ValueError(f"short extract {key}")
        samples[key] = terms[:count]
    return samples


def fingerprints(samples):
    return {key: dict(start=start, count=count, sha256=digest(encode(start, samples[key])))
            for key, (start, count) in SCOPE.items()}


def check(samples, directory=None):
    if fingerprints(samples) != json.loads(LOCK.read_text(encoding="ascii")):
        raise ValueError("mismatch with frozen external sequence digests")
    if directory is not None:
        for key, actual in extract(directory).items():
            if actual != samples[key]:
                raise ValueError(f"external terms disagree for {key}")


def check_b_files(series):
    for key, (size, sha256, extra) in B_FILES.items():
        values = series[key][:10000]
        candidate = encode(1, values) + b"\n" * extra
        if len(values) != 10000 or len(candidate) != size or digest(candidate) != sha256:
            raise ValueError(f"b-file fingerprint mismatch for {key}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    print(json.dumps(fingerprints(extract(parser.parse_args().directory)), indent=2, sort_keys=True))

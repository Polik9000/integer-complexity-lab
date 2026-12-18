"""EXP-0009. Exact rational checks for the power saving in H-0004.

Forward propagation, using only the two legal extensions q -> p*q+r.
A nonminimal upper-cost vector would suffice. The measured histogram is
compared independently with the reverse recurrence in structures.json.
"""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import subprocess
import time


def forward(a, b):
    """Minimum cost to append each residue in base 2**a * 3**b."""
    if min(a, b) < 0 or 2*a + 4*b >= 255:
        raise ValueError("outside single-byte range")
    states = {(0, 0): bytearray([0])}
    for size in range(a+b):
        new = {}
        for (i, j), row in states.items():
            for p, h, k in [(2, i+1, j), (3, i, j+1)]:
                if h > a or k > b:
                    continue
                dest = new.setdefault((h, k), bytearray([255]) * (p*len(row)))
                for t, u in enumerate(row):
                    if u == 255:
                        raise ValueError("missing residue")
                    pos = p*t
                    value = u+p-1
                    for r in range(p):
                        if value+r < dest[pos+r]:
                            dest[pos+r] = value+r
        states = new
    result = states[a, b]
    if 255 in result:
        raise ValueError("unfilled digit")
    return result


def verify():
    d = 2**16 * 3**3
    costs = forward(16, 3)
    hist = Counter(costs)
    archive = json.loads(Path(__file__).with_name("structures.json").read_text())
    back = next(row for row in archive["blocks"]["data"] if row["base"] == d)
    if len(costs) != d or {str(k): v for k, v in hist.items()} != back["hist"]:
        raise ValueError("histogram mismatch")
    z, u = Fraction(6, 5), Fraction(7, 8)
    mean = sum(v*z**k for k, v in hist.items()) / d
    checks = {
        "D^293 > 2^6080": d**293 > 2**6080,
        "D*M^300 < (6/5)^9120": d*mean**300 < z**9120,
        "4*(15/16)^600 < (7/8)^279": 4*((1+u)/2)**600 < u**279,
    }
    if not all(checks.values()):
        raise ValueError("moment inequalities failed")
    return {"D": d, "sum": sum(costs), "vector_sha256": hashlib.sha256(costs).hexdigest(),
            "histogram": dict(sorted(hist.items())), "moment": str(mean), "checks": checks}


if __name__ == "__main__":
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=Path(__file__).parent,
                                       text=True).strip()
    t, w = time.process_time(), time.monotonic()
    report = verify()
    report.update(commit=revision, cpu_s=round(time.process_time()-t, 4),
                  wall_s=round(time.monotonic()-w, 4),
                  rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    print(json.dumps(report, indent=2))

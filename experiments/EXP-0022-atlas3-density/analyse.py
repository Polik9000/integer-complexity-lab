"""Compute sharp finite bounds using only two marginal histograms, then check pairs."""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from edges import Q

N = 4_000_000_000


def bounds(f, g, q=Q):
    """Minimum and maximum strictly downward mass at each source level."""
    low, high, flux = Counter(), Counter(), Counter()
    for a in range(q):
        surplus = 0
        for k in sorted((p for p in set(f) | set(g) if p % q == a), reverse=True):
            surplus += f[k] - g[k]
            if surplus < 0:
                raise ValueError("not a downward coupling")
            flux[k] = surplus
            low[k], high[k] = max(f[k] - g[k], 0), min(f[k], surplus)
        if surplus:
            raise ValueError("unequal masses within residue class")
    return low, high, flux


def read_cells(path):
    out = defaultdict(lambda: defaultdict(Counter))
    with open(path, newline="") as stream:
        for record in csv.DictReader(stream):
            row = {k: int(v) for k, v in record.items()}
            key = row.pop("b"), row.pop("h"), row.pop("coprime")
            k = row.pop("k")
            for pop in (key, (*key[:2], 2)):
                for name, value in row.items():
                    out[pop][name][k] += value
    return out


def analyse(cells, dest):
    # coprime = 2 combines both strata before taking the bounds.
    old = Path(__file__).resolve().parents[1] / "EXP-0021-T0058-tightness-hazard/stats.jsonl"
    archive = {}
    for line in old.read_text().splitlines():
        obj = json.loads(line)
        if obj.get("S") == 2:
            archive[obj["b"]] = obj
    checks = 0
    with (dest / "windows.csv").open("w") as w, (dest / "relative.csv").open("w") as z:
        ww, zz = csv.writer(w, lineterminator="\n"), csv.writer(z, lineterminator="\n")
        ww.writerow("b h coprime complete n low hit high amount first at_risk".split())
        zz.writerow("b h start20 end20 n low hit high flux first at_risk".split())
        for (b, h, cop), a in sorted(cells.items()):
            f, g = a["before"], a["after"]
            low, high, flux = bounds(f, g)
            assert sum(a["amount"].values()) == sum(flux.values())
            assert all(low[k] <= a["hit"][k] <= high[k] for k in f)
            full = int(3**h * (2**(b + 1)-1) <= N)
            size = sum(f.values())
            hit = sum(a["hit"].values())
            ww.writerow([b, h, cop, full, size, sum(low.values()), hit, sum(high.values()),
                         sum(a["amount"].values()), sum(a["first"].values()),
                         sum(a["at_risk"].values())])
            if cop == h == 1 and b in archive:
                ref = archive[b]
                assert (size, hit) == (ref["cnt"], ref["f1"])
                for d, total, found in ref["bins"]:
                    assert sum(f[k] for k in range(d*Q, (d+1)*Q)) == total
                    assert sum(a["hit"][k] for k in range(d*Q, (d+1)*Q)) == found
                checks += 1
            if cop != 1 or not full or b < 18 or h > 3:
                continue
            # Integer bin origin nearest the binned mean using ties upward.
            centre = (2 * sum(k * v for k, v in f.items()) + size) // (2*size)
            for start in range(-80, 81, 5):
                keys = range(centre+start, centre+start+5)
                totals = [sum(t[k] for k in keys) for t in
                          (f, low, a["hit"], high, flux, a["first"], a["at_risk"])]
                if totals[0]:
                    zz.writerow([b, h, start, start+5, *totals])
    assert checks == len(archive) and checks > 0
    print("EXP-0021 blocks matching all archived totals and integer bins:", checks)


if __name__ == "__main__":
    analyse(read_cells(sys.argv[1]), Path(sys.argv[2]))

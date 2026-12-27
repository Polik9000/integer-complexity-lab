"""Unpaired histograms at 0, ..., h on a fixed population. See DISTRIBUTIONS §4."""
import csv
import sys
from collections import Counter
from pathlib import Path

from analyse import bounds, read_cells, Q, N


def history_bounds(marginals, q):
    """Minimum and maximum ever-decreased counts by initial level."""
    minimum = marginals[0].copy()
    for a, b in zip(marginals, marginals[1:]):
        bounds(a, b, q)  # checks feasibility of this pair
        minimum &= b
    low = marginals[0] - minimum
    _, high, _ = bounds(marginals[0], marginals[-1], q)
    return low, high


def analyse(raw_path, fine_path, outfile):
    raw, fine = read_cells(raw_path), read_cells(fine_path)
    assert raw.keys() == fine.keys()
    with Path(outfile).open("w") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow("b h coprime n hit raw_end raw_all raw_max fine_end fine_all fine_max".split())
        for key in sorted(raw):
            b, h, c = key
            if (2**(b + 1)-1)*3**h > N:
                continue
            n = sum(raw[key]["before"].values())
            hit = sum(raw[key]["hit"].values())
            if not n:
                continue
            row = [b, h, c, n, hit]
            for data, q in [(raw, 1), (fine, Q)]:
                assert sum(data[key]["hit"].values()) == hit
                hist = [data[key]["before"]]
                assert sum(hist[0].values()) == n
                for j in range(1, h+1):
                    assert data[b, j, c]["before"] == hist[0]
                    hist.append(data[b, j, c]["after"])
                endpoint, high, _ = bounds(hist[0], hist[-1], q)
                lo, hi = history_bounds(hist, q)
                assert high == hi
                for level in hist[0]:
                    assert endpoint[level] <= lo[level] <= data[key]["hit"][level] <= hi[level]
                row.extend([sum(endpoint.values()), sum(lo.values()), sum(hi.values())])
            writer.writerow(row)


if __name__ == "__main__":
    analyse(*sys.argv[1:])

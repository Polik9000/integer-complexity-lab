"""B's own one-sided cover validation. Candidate rows carry no correctness assumption."""
from bisect import bisect_left, bisect_right
from pathlib import Path
import sys

from audit_common import inputs, lines, need
from check_lower_b import RANK, ident, independent


class Bounds:
    def __init__(self, candidates, width):
        need(type(width) is int and width > 0 and candidates[:2] == [[], [1]], "cover seed")
        ordered = [[]]
        self.top = [0]
        self.first = {}
        # C(x) <= k implies x belongs to layer k after padding with unit products.
        for k, row in enumerate(candidates[1:], 1):
            values = sorted(row)
            explicit = set(values)
            need(0 < len(values) == len(explicit) <= width and
                 all(type(v) is int and v > 0 for v in values), "layer")
            ceiling = 0 if len(row) < width else min(values)-1
            need(ceiling >= self.top[-1], "interval order")
            for s in range(1, k//2+1):
                t = k-s
                l, r = ordered[s], ordered[t]
                for hidden, maximum in [(self.top[s], r[-1]), (self.top[t], l[-1])]:
                    need(not hidden or max(hidden+maximum, hidden*maximum) <= ceiling, "hidden")
                # Independently solve the strict inequalities for the smaller row's
                # index range, then test only results outside the new interval.
                for multiply in (False, True):
                    left_cut = ceiling//r[-1] if multiply else ceiling-r[-1]
                    for i in range(bisect_right(l, left_cut), len(l)):
                        x = l[i]
                        right_cut = ceiling//x if multiply else ceiling-x
                        for j in range(bisect_right(r, right_cut), len(r)):
                            z = x*r[j] if multiply else x+r[j]
                            if z not in explicit:
                                raise ValueError(("uncovered", k, s, x, r[j]))
            self.top.append(ceiling)
            ordered.append(values)
            for x in values:
                self.first.setdefault(x, k)

    def lower(self, n):
        return min(bisect_left(self.top, n), self.first.get(n, len(self.top)))


def run(a, pr, early, work):
    inputs(a, pr, early)
    sys.path.insert(0, str(pr))
    from algorithms.leading import leading_rows
    b = Bounds(leading_rows(144, 16384), 16384)
    count = records = 0
    for r in lines(a/"lower.jsonl"):
        tag = r["tag"]
        if r["method"] != "rank/cover" or tag not in RANK:
            continue
        n = ident(tag)
        j = r["gt"]
        path = work/"panel"/(tag+".rank.gz")
        need(independent(path, n, j, b) == (r["records"], r["claims"]), tag)
        try:
            independent(work/"panel"/(tag+".rank.bad.gz"), n, j+1, b)
        except ValueError as exc:
            need(exc.args[0][:2] in (("open sum", n), ("open product", n)), tag)
        else:
            raise ValueError(("accepted raised root", tag))
        count += 1
        records += r["records"]
    need(count == len(RANK), "panel length")
    print("B cover", len(b.top)-1, len(b.first), count, records)
    # Export bounds for the recorded sparse values only. This generates no proofs
    # by search and never probes or optimizes a Mersenne target.
    import csv
    with (a/"sparse.csv").open() as f, (work/"bounds.tsv").open("w") as out:
        for row in csv.DictReader(f):
            if row["c_exact"]:
                n, k = int(row["n"]), int(row["c_exact"])
                lower = b.lower(n)
                need(lower <= k, ("lower beats tree", n))
                print(n, lower, sep="\t", file=out)


if __name__ == "__main__":
    run(*(Path(x).resolve() for x in sys.argv[1:]))

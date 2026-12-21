"""Descriptive validation of size, valuation and multiplicity composition."""

import json
import sqlite3
from collections import Counter, defaultdict

from common import DISC, W, gate, need


def main():
    gate("1m")
    con = sqlite3.connect((W / "1m/atlas.sqlite").as_uri() + "?mode=ro&immutable=1", uri=True)
    by = defaultdict(Counter)
    for n, omega, v2, v3, v5, v7, cat, forced in con.execute(
        "SELECT n,omega_total,v2,v3,v5,v7,category,plus_one_required FROM features WHERE n<>'1'"
    ):
        n = int(n)
        phase = int(n > DISC)
        # Compare within the same bit length and same number of prime factors.
        for p, v in ((2, v2), (3, v3), (5, v5), (7, v7)):
            by[(phase, n.bit_length(), omega, p, min(v, 3))].update(
                {"N": 1, cat: 1, "forced": forced}
            )
    con.close()
    result = {}
    for phase in (0, 1):
        for p in (2, 3, 5, 7):
            totals = Counter()
            # Standardize each group to the same stratum
            # weights. Use all observations within each group for its mean.
            from fractions import Fraction

            weighted = [Fraction() for _ in range(4)]
            for L in range(2, 21):
                for om in range(1, 21):
                    rows = [by[(phase, L, om, p, v)] for v in range(4)]
                    for v, row in enumerate(rows):
                        totals[f"v{v}"] += row["N"]
                    x, y = rows[1], rows[2] + rows[3]
                    w = min(x["N"], y["N"])
                    if not w:
                        continue
                    totals.update(
                        {"strata": 1, "weight": w, "v1_used": x["N"], "v2plus_used": y["N"]}
                    )
                    for i, (tag, row) in enumerate(
                        [("forced", x), ("forced", y), ("mul-only", x), ("mul-only", y)]
                    ):
                        weighted[i] += Fraction(w * row[tag], row["N"])
            need(sum(totals[f"v{i}"] for i in range(4)) == [199999, 800000][phase], "strata")
            result[f"{phase}-{p}"] = [
                totals,
                [int(z * 1000000 / totals["weight"]) for z in weighted],
            ]
    return result


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, indent=1))

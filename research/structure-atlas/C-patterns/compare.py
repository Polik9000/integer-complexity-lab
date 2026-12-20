"""Non-learned baselines for affine prices. Constant parameters <= 80."""

import json
import sys
from collections import Counter

from affine import cases, make
from common import DISC, WDISC, W, gate, weight

if __name__ == "__main__":
    lo, hi, folder = {
        "train": (2, DISC, "1m"),
        "test": (DISC + 1, 1_000_000, "1m"),
        "wide-low": (1_000_001, WDISC, "400m"),
        "wide-high": (WDISC + 1, 400_000_000, "400m"),
    }[sys.argv[1]]
    gate(folder)
    with (W / folder / "cost.bin").open("rb") as f:
        c = f.read(hi + 1)
    dp = make(c, [0, 0, *c[2:74]])
    result = Counter()
    keys = set()
    for a, b, k, n in cases(hi):
        if n < lo:
            continue
        keys.add(n)
        base = 3 * k + (0 if a == 1 else c[a])
        result["N"] += 1
        for label, price in (
            ("sum", base + c[b]),
            ("ternary", base + weight(b)),
            ("offset", 3 * k + dp(a, b)[0]),
        ):
            result[label] += price == c[n]
            result[label + "Excess"] += price - c[n]
    result["distinct"] = len(keys)
    print(json.dumps(result, sort_keys=True))

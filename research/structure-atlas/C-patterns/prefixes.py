"""Prime and composite finite prefixes, with independent checks against joint.txt."""

import csv
import io
import subprocess
import tempfile
from collections import Counter
from math import isqrt
from pathlib import Path

from common import W, gate, need

gate("400m")
with tempfile.TemporaryDirectory() as work:
    exe = Path(work) / "prefixes"
    subprocess.run(
        ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror", "prefixes.cpp", "-o", exe],
        check=True,
    )
    records = subprocess.check_output([exe, W / "400m/cost.bin"], text=True)

expected = {}
for row in Path("data/joint.txt").read_text().splitlines():
    last, total, count, *_ = map(int, row.split())
    if last:
        expected[last, total] = count
observed = Counter()
by_depth = {}
kinds = {}
with (W / "400m/cost.bin").open("rb") as costs:
    for row in list(csv.reader(io.StringIO(records)))[1:]:
        pattern = row[0]
        prime, eligible, hits, n, two, flat, last = map(int, row[1:])
        depth = len(pattern)
        need(pattern.isdigit() and pattern[-1] != "0", "pattern")
        need(0 <= flat <= two <= hits <= eligible and 0 <= last <= hits, "counts")
        need(prime in (0, 1) and prime not in kinds.setdefault(pattern, set()), "kind")
        kinds[pattern].add(prime)
        denom = by_depth.setdefault(depth, {})
        need(denom.setdefault(prime, eligible) == eligible, "denominator")
        observed[depth, sum(map(int, pattern))] += last
        if not hits:
            need(n == 0, "missing")
            continue
        need(n >= 2 and n % 3 and n * 3**depth <= 400_000_000, "seed")
        need(prime == all(n % d for d in range(2, isqrt(n) + 1)), "trial division")
        price = []
        for j in range(depth + 1):
            costs.seek(n * 3**j)
            price.append(costs.read(1)[0])
        need([a + 3 - b for a, b in zip(price, price[1:])] == list(map(int, pattern)), "prefix")
for depth, denom in by_depth.items():
    limit = 400_000_000 // 3**depth
    need(sum(denom.values()) == limit - limit // 3 - 1, "eligible")
need(all(v == {0, 1} for v in kinds.values()), "both strata")
need(observed == Counter(expected), "joint histogram")
print(records, end="")

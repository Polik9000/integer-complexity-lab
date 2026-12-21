"""A post-test extension motivated by Altman, Section 2.4."""

import subprocess
import tempfile
from pathlib import Path

from common import W, gate, need

gate("400m")
with tempfile.TemporaryDirectory() as work:
    exe = Path(work) / "joint"
    subprocess.run(
        ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-Werror", "joint.cpp", "-o", exe],
        check=True,
    )
    records = subprocess.check_output([exe, W / "400m/cost.bin"], text=True)
total = 0
for row in records.splitlines():
    last, g, size, n, *vals = map(int, row.split())
    need(last == max([0] + [j for j in range(1, len(vals)) if vals[j] < vals[j - 1]]), "last")
    need(vals[0] - vals[-1] == g, "saving")
    total += size
need(total == 88_888_888, "population")
print(records, end="")

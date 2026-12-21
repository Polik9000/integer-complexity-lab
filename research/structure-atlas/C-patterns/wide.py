"""Wide pass. The C++ process receives a prefix limit via the phase name."""

import json
import subprocess
import sys
import tempfile
from collections import Counter
from math import isqrt
from pathlib import Path

from common import WDISC, W, gate, need
from panel import panel


def splits(n, c):
    # All products by trial division. For a tight sum, (a(n-a))^3 <= 3^C(n).
    high = 3 ** c[n]
    plus = []
    x = 1
    while x <= n // 2 and (x * (n - x)) ** 3 <= high:
        if c[x] + c[n - x] == c[n]:
            plus.append(x)
        x += 1
    return plus, [x for x in range(2, isqrt(n) + 1) if n % x == 0 and c[x] + c[n // x] == c[n]]


def flags(adds, muls):
    return int(bool(adds)) + 2 * bool(muls) + 4 * (1 in adds) + 8 * (adds == [1] and not muls)


def selected(lo, hi, c, f, strict, raw):
    exceptions, examples, families = [], [], []
    for line in raw.splitlines():
        if line.startswith("exception "):
            exceptions.append(int(line.split()[1]))
    for n in exceptions:
        a, m = splits(n, c)
        need(flags(a, m) == f[n], n)
        examples.append([n, c[n], f[n], a, m])
    # Denominator for square savings comprises n>=2 with n^2 in this interval.
    square = Counter()
    witnesses = {}
    for x in range(max(2, isqrt(lo - 1) + 1), isqrt(hi) + 1):
        save = 2 * c[x] - c[x * x]
        square[save] += 1
        witnesses.setdefault(save, x)
    for a, b in [(73, 79), (230, 0), (1, 2)]:
        k = 0 if a == 230 else 1
        while a * 3**k + b <= hi:
            n = a * 3**k + b
            if n >= lo:
                plus, mul = splits(n, c)
                need(flags(plus, mul) == f[n], n)
                vals = []
                y = n
                while y <= hi:
                    vals.append(c[y] - 3 * len(vals))
                    y *= 3
                if a == 230:
                    price = [c[x] + c[n // x] for x in (2, 5, 10)]
                else:
                    price = None
                # Equality of increment-only and ordinary prices follows by
                # strong induction up to the first strictly non-unit key.
                inc = c[n] if not strict or n < strict else None
                families.append([a, b, k, n, c[n], f[n], plus, mul, vals, price, inc])
            k += 1
    return dict(exceptions=examples, square=square, witnesses=witnesses, families=families)


def near(lo, hi, c, f):
    out = []
    for base in (2, 3, 5, 7, 10):
        p = base
        j = 1
        while p - 4 <= hi:
            if lo <= p - 4 and p + 4 <= hi:
                out.append([base, j, p, list(c[p - 4 : p + 5]), list(f[p - 4 : p + 5])])
            p *= base
            j += 1
    mixed = []
    p = 2
    while p <= hi:
        q = 3
        while p * q <= hi:
            n = p * q
            if n >= lo:
                mixed.append([p, q, n, c[p] + c[q] - c[n], f[n]])
            q *= 3
        p *= 2
    return dict(windows=out, mixed=mixed)


if __name__ == "__main__":
    phase = sys.argv[1]
    lo, hi = {"low": (2, WDISC), "high": (WDISC + 1, 400_000_000)}[phase]
    gate("400m")
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "wide"
        subprocess.run(
            ["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror", "-O3", "wide.cpp", "-o", exe],
            check=True,
        )
        raw = subprocess.check_output([exe, W / "400m", phase], text=True)
    Path(f"data/wide-{phase}.txt").write_text(raw)
    with (W / "400m/cost.bin").open("rb") as fp:
        c = fp.read(hi + 1)
    with (W / "400m/flags.bin").open("rb") as fp:
        f = fp.read(hi + 1)
    strict = next(int(r.split()[1]) for r in raw.splitlines() if r.startswith("firstStrict "))
    if phase == "high":
        need(not any((v & 7) == 1 for v in f[2 : WDISC + 1]), "earlier strict exception")
    for key, obj in [
        ("selected", selected(lo, hi, c, f, strict, raw)),
        ("near", near(lo, hi, c, f)),
        ("grid", panel(c, f, lo, hi)),
    ]:
        Path(f"data/{key}-{phase}.json").write_text(
            json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n"
        )

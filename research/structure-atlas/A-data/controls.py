"""Independent finite checks for the historical controls in R-0100, R-0101 and R-0200."""
from math import isqrt
from pathlib import Path
import json
import mmap
import sys
import time

from atlas import measure, metadata, prime_set
from core import HERE, encode, natural, require
from replay import read


def primes_to(top, block=1 << 20):
    small = sorted(prime_set(isqrt(top)))
    for lo in range(2, top+1, block):
        end = min(lo+block, top+1)
        mark = bytearray(b"\1")*(end-lo)
        for p in small:
            first = max(p*p, ((lo+p-1)//p)*p)
            if first < end:
                mark[first-lo::p] = bytes(1+(end-1-first)//p)
        i = mark.find(1)
        while i >= 0:
            yield lo+i
            i = mark.find(1, i+1)


def verify(c, flags):
    target = 353942783
    require(len(c) == len(flags) and len(c) > target, "need the large table")
    count = 0
    last = 0
    for p in primes_to(target):
        count += 1
        last = p
        require((c[p] == c[p-1]+1) == (p < target) == bool(flags[p] & 4), p)
    require(last == target and c[last] == c[last-1] == 63, "R-0101")
    smooth = {}
    for a in range(49):
        n = 2**a
        j = 0
        while n < len(c):
            if n > 1:
                require(c[n] == 2*a+3*j, ("smooth", n))
                smooth[n] = c[n]
            n *= 3
            j += 1
    # Compare historical claims only after the independent table is available.
    small = {}
    for r in read(HERE / "history.jsonl"):
        n = natural(r["n"])
        if r["source"] == "main" and n < len(c):
            require(r["value"] == c[n], ("M", n))
            small[r["tag"]] = c[n]
    return dict(last_prime=str(last), primes=count, first_exception=str(target),
                smooth_checked=len(smooth), mersenne=small)


def run(folder):
    start = time.monotonic()
    info = json.loads((folder/"run.json").read_text())
    for name in ("cost.bin", "flags.bin"):
        require(metadata(folder/name) == info["files"][name], name)
    with (folder/"cost.bin").open("rb") as f, (folder/"flags.bin").open("rb") as g, \
            mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as c, \
            mmap.mmap(g.fileno(), 0, access=mmap.ACCESS_READ) as flags:
        r = verify(c, flags)
    return dict(result=r, total=measure(start), cost_sha256=info["files"]["cost.bin"]["sha256"])


if __name__ == "__main__":
    print(encode(run(Path(sys.argv[1]))))

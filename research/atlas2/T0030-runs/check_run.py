"""Independent check of the longest certified-unstable run found by runs.c (T0030).

Usage: python3 check_run.py <cost.bin of R-0303>
"""
import sys
import numpy as np

C = np.memmap(sys.argv[1], dtype=np.uint8, mode="r")
NMAX = len(C) - 1


def drop(n):
    """Least j with C(3^j n) < C(n) + 3j and 3^j n <= NMAX, else 0."""
    m, j = n, 0
    while m * 3 <= NMAX:
        m *= 3
        j += 1
        if int(C[m]) < int(C[n]) + 3 * j:
            return j
    return 0


s = 169866667
run = [drop(s + i) for i in range(22)]
assert all(run), run
print("run of 22 certified-unstable numbers from", s, "first-drop steps", run)
print("neighbours: drop(s-1) =", drop(s - 1), " drop(s+22) =", drop(s + 22))
print("C(509600000) =", int(C[509600000]))

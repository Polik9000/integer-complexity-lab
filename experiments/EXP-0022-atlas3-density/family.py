"""Finite analogue of COUNT.md. All binary ternary masks, including crowded ones."""
import csv
import mmap
import sys
from collections import Counter


def family(table, writer):
    writer.writerow("L W min_gap r masks sharp tight first".split())
    L = 1
    while 321 * (3**L + (3**L - 1)//2) < len(table):
        for W in sorted({max(1, L//4), (L+1)//2, L}):
            for gap in (1, 3):
                counts = Counter()
                for mask in range(1, 1 << W, 2):
                    p = [i for i in range(W) if mask >> i & 1]
                    if any(y-x < gap for x, y in zip(p, p[1:])):
                        continue
                    r = len(p)
                    h = 3**L + sum(3**i for i in p)
                    n = 107*h
                    sharp = table[n] == 3*L+r+16
                    tight = table[n] == table[h]+16
                    first = table[3*n] < table[n]+3
                    assert table[n] <= table[h]+16 <= 3*L+r+16
                    assert not sharp or tight
                    assert not tight or first
                    counts[r, 0] += 1
                    counts[r, 1] += sharp
                    counts[r, 2] += tight
                    counts[r, 3] += first
                for r in range(1, W+1):
                    if counts[r, 0]:
                        writer.writerow([L, W, gap, r, *[counts[r, j] for j in range(4)]])
        L += 1


if __name__ == "__main__":
    with open(sys.argv[1], "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as table:
        family(table, csv.writer(sys.stdout, lineterminator="\n"))

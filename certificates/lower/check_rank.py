#!/usr/bin/env python3
"""EXP-0009. Extend v2 by a recomputed lower bound only. No imports from algorithms.

Pins the trivial table and fixes the rank parameters independently of the input.
Usage: python3 -I certificates/lower/check_rank.py FILE.gz --target N --claim-gt J
"""
import argparse
import gzip
import hashlib
import sys
from bisect import bisect_left
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import check_lower as v2
else:
    from . import check_lower as v2

TABLE = bytes([0, 1])
SHA = hashlib.sha256(TABLE).hexdigest()
BUDGET = 144
WIDTH = 16384


def binary_rows(budget, width):
    """Top K distinct reachable values (ascending) using both ordinary binary splits."""
    if budget < 1 or width < 1:
        raise ValueError("positive budget and width required")
    rows = [[], [1]]
    for b in range(2, budget+1):
        # If row b-3 is full, multiply its K distinct values by 3.
        # Nothing strictly smaller than these K products can be needed.
        threshold = 1
        if b >= 4 and len(rows[b-3]) == width:
            threshold = 3 * rows[b-3][0]
        hits = set()
        for i in range(1, 1+b//2):
            left, right = rows[i], rows[b-i]
            for x in reversed(left):
                if x + right[-1] < threshold:
                    break
                for y in reversed(right):
                    z = x + y
                    if z < threshold:
                        break
                    hits.add(z)
            for x in reversed(left):
                if x * right[-1] < threshold:
                    break
                for y in reversed(right):
                    z = x * y
                    if z < threshold:
                        break
                    hits.add(z)
        rows.append(sorted(hits)[-width:])
    return rows


class Ranks:
    def __init__(self, budget=BUDGET, width=WIDTH):
        self.rows = binary_rows(budget, width)
        self.width = width
        self.maxima = [0] + [r[-1] for r in self.rows[1:]]

    def lower(self, n):
        # Skip budgets whose absolute maximum is too small. On a partial
        # row every value is known, even below its smallest entry.
        j = bisect_left(self.maxima, n)
        while j < len(self.rows):
            row = self.rows[j]
            if len(row) == self.width and n < row[0]:
                break
            i = bisect_left(row, n)
            if i < len(row) and row[i] == n:
                break
            j += 1
        return j


class RankChecker(v2.Checker):
    def __init__(self, ranks):
        super().__init__(TABLE)
        self.ranks = ranks

    def LB(self, v):
        return max(super().LB(v), self.ranks.lower(v))


def check(path, n, j, ranks):
    with gzip.open(path, "rt", encoding="utf-8") as lines:
        return RankChecker(ranks).run(lines, SHA, n, j)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--target", type=int, required=True)
    parser.add_argument("--claim-gt", type=int, required=True)
    args = parser.parse_args()
    try:
        n, j = check(args.file, args.target, args.claim_gt, Ranks())
    except (v2.Reject, OSError, EOFError, UnicodeError) as err:
        sys.exit(f"REJECTED: {err}")
    print(f"ACCEPTED: ||{n}|| > {j} (rank {WIDTH}, budget {BUDGET}, table {SHA})")

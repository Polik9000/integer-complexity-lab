"""Small regressions independent of the full atlas. Run from C-patterns."""

import os
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
for key in ("A", "B", "W"):
    os.environ.setdefault(key, str(HERE / "absent"))
from affine import make, restricted_costs, strip
from bounds import lower
from common import weight
from sparse import subsets, value
from wide import flags, splits


def brute(nmax):
    costs = [0, 1]
    roots = [None, None]
    for n in range(2, nmax + 1):
        a = [(costs[u] + costs[n - u], u) for u in range(1, n // 2 + 1)]
        m = [(costs[u] + costs[n // u], u) for u in range(2, n) if u * u <= n and n % u == 0]
        best = min(a + m)[0]
        costs.append(best)
        roots.append(tuple([x for k, x in row if k == best] for row in (a, m)))
    return costs, roots


class LocalChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c, cls.r = brute(2000)
        cls.inc = restricted_costs(2000)

    def test_all_ties(self):
        for n in range(2, 2001):
            self.assertEqual(self.r[n], splits(n, self.c))
        self.assertEqual(self.r[245], ([1, 2], [5, 7]))
        self.assertEqual(self.r[230], ([], [2, 5]))
        self.assertEqual(self.r[513], ([], [3, 9, 19]))

    def test_literal_lower(self):
        self.assertEqual(lower(25), (9, 10))
        for n in range(1, 2001):
            old, new = lower(n)
            self.assertLessEqual(old, new)
            self.assertLessEqual(new, self.c[n])
            self.assertLess(2 ** ((weight(n) ** 32).bit_length() - 1), weight(n) ** 32 + 1)

    def test_constrained(self):
        self.assertEqual(self.c, self.inc)
        self.assertEqual(flags(*self.r[11]), 5)
        self.assertEqual(flags(*self.r[10]), 7)
        self.assertEqual(flags(*self.r[17]), 13)
        self.assertEqual(flags([6], []), 1)
        self.assertEqual(flags([6], [3]), 3)

    def test_offsets(self):
        base = [0, 0, *self.c[2:107]]
        d = make(self.c, base)
        i = make(self.inc, base, True)
        self.assertEqual(strip(18), (2, 2))
        self.assertEqual(d(1, 2), (2, (("+", 1), ("+", 2))))
        self.assertEqual(d(73, 79), (19, (("+", 6),)))
        self.assertEqual(i(73, 79)[0], 20)
        self.assertEqual(d(73, 237)[0], 19)
        self.assertEqual(i(73, 237)[0], 20)
        for a in (1, 5, 7, 23, 71):
            for b in range(1, a if a > 1 else 121):
                self.assertEqual(d(a, b)[0], base[a] + weight(b))
                self.assertEqual(i(a, b)[0], base[a] + weight(b))

    def test_insertion_threshold(self):
        # Post-test diagnostic. Altman 8.2 supplies the stable costs below
        # 107 except at 1. Compute F itself, independently of E equation (4).
        f = make(self.c, [0, 0, *self.c[2:107]])
        mismatches, nonconstant_matches = [], []
        count = 0
        for a in range(5, 107):
            if any(a % d == 0 for d in range(2, a)):
                continue
            for t in range(2, a):
                for h in range(1, 5):
                    b, rem = divmod(a + t, 3**h)
                    if rem or b % 3 == 0:
                        continue
                    count += 1
                    observed, predicted = [], []
                    j = 0
                    while b * 3**j <= 640:
                        observed.append(f(a, b * 3**j)[0] - self.c[a])
                        bound = weight(b)
                        if j >= h:
                            bound = min(bound, 1 + self.c[t])
                        predicted.append(bound)
                        j += 1
                    if observed != predicted:
                        mismatches.append((a, t, h, observed, predicted))
                    elif predicted[0] != predicted[-1]:
                        nonconstant_matches.append((a, t, h))
        self.assertEqual(count, 407)
        self.assertEqual(mismatches, [(79, 53, 1, [6, 6, 4], [6, 6, 6])])
        self.assertEqual(nonconstant_matches, [(67, 2, 1), (73, 2, 1), (103, 2, 1)])

    def test_masks(self):
        for m in range(1, 70):
            pairs = list(subsets(m))
            self.assertEqual(len(set(pairs)), 2 ** (m.bit_count() - 1) - 1)
            for x, y in pairs:
                self.assertEqual(value(x) * value(y), value(m))
        self.assertEqual(value(15), 65535)


if __name__ == "__main__":
    unittest.main()

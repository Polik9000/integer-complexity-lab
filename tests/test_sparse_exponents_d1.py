"""Reproduce the D1 audit with unittest or pytest, even without the other PRs."""

import runpy
import unittest
from collections import Counter
from functools import cache
from fractions import Fraction
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
audit = runpy.run_path(str(ROOT / "research/sparse-exponents/F-d1-audit/verify.py"))
check = audit["check"]
M = 20160
PRICES = {2: 1, 3: 2, 5: 3, 7: 4}


class Witness(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.v = audit["reconstruct"]()

    def test_d1(self):
        report = check(self.v)
        self.assertEqual(report["states"], M)
        self.assertEqual(report["counts"], {2: 15466, 3: 2876, 5: 1343, 7: 475})
        self.assertEqual(report["range"], (-2790721, 4668900, 7459621))
        self.assertEqual(report["rounded"], (-719, -636, 20000))
        self.assertEqual(report["max_raw"], -636)
        self.assertEqual(report["max_direct"], -636)
        self.assertEqual([self.v[i] for i in (20000, 10000, 20080)], [-1142916, -1322720, -308384])
        self.assertEqual(report["vector_sha256"],
                         "dd1a01d78493f6a5f631cb5eb42087c87ef26d096b45fc96aa408aa257209be4")

    def test_strict_span(self):
        v = self.v.copy()
        v[23] = min(v) + 7_999_999
        self.assertEqual(check(v)["range"][2], 7_999_999)
        v[23] += 1
        with self.assertRaisesRegex(ValueError, "^span$"):
            check(v)

    def test_inclusive_drift(self):
        v = self.v.copy()
        v[20000] -= 136
        self.assertEqual(check(v)["max_raw"], -500)
        v[20000] -= 1
        with self.assertRaisesRegex(ValueError, "^drift 20000$"):
            check(v)
        with self.assertRaisesRegex(ValueError, "^drift 1$"):
            check([0] * M)

    def test_transfers(self):
        bad, mean = audit["budgets"]()
        self.assertEqual(bad, Fraction(40108020401, 10**20))
        self.assertEqual(mean, Fraction(-299839550150542962357, 10**20))

    def test_old_a_potential_at_state_five(self):
        # E, PROOF section 2. The old potential alone fails even with a new action.
        h = [0] * M
        logs = {d: (d**13300).bit_length() - 1 for d in PRICES}
        for _ in range(29):
            avg = {d: [sum(h[q::M//d]) // d for q in range(M // d)] for d in PRICES}
            h = [min(10000 * (a + s % d) - logs[d] + avg[d][s // d]
                     for d, a in PRICES.items()) for s in range(M)]
        self.assertEqual((min(h), max(h), h[5]), (-28668, 45987, -17192))
        gaps = []
        for d, a in PRICES.items():
            total = sum(h[(5 + j * M) // d] for j in range(d))
            value = d * (10000 * (a + 5 % d) - h[5]) + total
            gaps.append(value - ((d**(13280 * d)).bit_length() - 1))
        self.assertEqual(gaps, [17023, 57242, 66, 297788])


class SmallChecks(unittest.TestCase):
    """Auxiliary data in BLIND sections 3 and 7, independent of the drift proof."""

    def test_small_optima_by_leaf_count(self):
        # Every optimal tree has optimal subtrees. Operands never exceed the root.
        limit = 2**13 - 1
        layers = [set(), {1}]
        seen = {1}
        for cost in range(2, 29):
            values = set()
            for left in range(1, cost // 2 + 1):
                for a in layers[left]:
                    for b in layers[cost - left]:
                        if a + b <= limit:
                            values.add(a + b)
                        if a * b <= limit:
                            values.add(a * b)
            layers.append(values - seen)
            seen.update(values)
        prices = [next(i for i, layer in enumerate(layers) if 2**k - 1 in layer)
                  for k in range(2, 14)]
        self.assertEqual(prices, [3, 6, 8, 11, 12, 15, 17, 19, 22, 25, 25, 28])

    def test_base_96_and_comparisons(self):
        @cache
        def digit(base, x):
            if base == 1:
                return 0
            return min(PRICES[d] + x % d + digit(base // d, x // d)
                       for d in (2, 3) if base % d == 0)

        costs = [digit(96, x) for x in range(96)]
        self.assertEqual(Counter(costs), dict(enumerate((1, 11, 28, 30, 17, 7, 1, 1), 7)))
        self.assertEqual(sum(costs), 945)
        self.assertLess(2**105, 96**16)
        self.assertLess(27**100, 4**100 * 2**299)

    def test_layers_forward(self):
        # Push prices from prefixes to larger indices, including all remainders.
        end = 2**18
        for radices, expected in (((2, 3), [0, 0, 0, 23, 199, 1582]),
                                  ((2, 3, 5, 7), [0, 0, 0, 29, 261, 2248])):
            g = [end] * end
            g[1:4] = [-1, -1, 0]
            for q in range(1, end // 2):
                for d in radices:
                    for k in range(q * d, min(end, (q + 1) * d)):
                        g[k] = min(g[k], g[q] + PRICES[d] + k % d)
            for r, count in enumerate(expected, 1):
                gains = Counter(4 * r - 4 - g[k] for k in range(2**(3*r-1), 2**(3*r))
                                if k.bit_count() == r)
                self.assertGreaterEqual(min(gains), 0)
                self.assertEqual(gains.total(), comb(3*r - 1, r - 1))
                self.assertEqual(gains.total() - gains[0], count)
        self.assertEqual(gains, {0: 3940, 1: 1797, 2: 451})
        self.assertLess(g[15], 4)
        self.assertEqual((g[47], g[513], g[2565]), (7, 8, 11))


if __name__ == "__main__":
    unittest.main()

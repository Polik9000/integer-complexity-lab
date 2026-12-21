"""Finite bookkeeping tests for PATTERNS.md, independent of atlas data.

No complexity oracle. The exponents in these tests are for digit spacing
only. We never infer stability, a price, or the absence of future drops by
testing a finite prefix.
"""

from itertools import product
from unittest import TestCase


def weight(x):
    # Independent of the formula counting carries in the construction.
    result = 0
    while x:
        x, chunk = divmod(x, 3**32)
        while chunk:
            chunk, digit = divmod(chunk, 3)
            result += digit
    return result


def drops(pairs):
    return [step for wait, size in pairs for step in [0] * (wait - 1) + [size]]


def insert(old, wait, size):
    # Evaluate running minima of the model *ordinary* prices in (4),
    # starting at price zero. Only price differences matter here.
    result = [0] * (wait - 1) + [size]
    price = minimum = 0
    for saving in old:
        price += 3 - saving
        result.append(max(0, minimum - price))
        minimum = min(minimum, price)
    return result


class TrajectoryChecks(TestCase):
    def test_running_minima(self):
        self.assertEqual(insert([0, 0, 13], 2, 1), [0, 1, 0, 0, 4])
        # Without the strict surplus condition a drop can disappear.
        self.assertEqual(insert([0, 6, 2, 5], 1, 7), [7, 0, 0, 0, 1])
        choices = list(product((1, 2, 4), (1, 3, 5)))
        for length in range(1, 5):
            for pairs in product(choices, repeat=length):
                model = []
                for index in reversed(range(length)):
                    wait, size = pairs[index]
                    model = insert(model, wait, size + 3 * index * wait)
                self.assertEqual(model, drops(pairs))

    def test_digit_construction(self):
        # Use actual integers, with full carry propagation and right shifts.
        seen = set()
        for pairs in (
            [(1, 1)],
            [(2, 1), (3, 4)],
            [(4, 7), (1, 2), (3, 11)],
            [(1, 1), (2, 5), (1, 1), (1, 1)],
        ):
            for m in (180, 181, 182):
                q = 1 + sum(h + 3 for h, _ in pairs)
                start = (2 ** len(pairs) + 2) * m
                top = start + m + 1
                a = 3**top + (3**q - 1) // 2 + 3**start * ((3**m - 1) // 2)
                total_weight = m + q + 1
                model = []
                for index in reversed(range(len(pairs))):
                    h, desired = pairs[index]
                    g = desired + 3 * index * h
                    self.assertEqual(weight(a), total_weight)
                    self.assertEqual(a % 3**q, (3**q - 1) // 2 + int(bool(model)))
                    q -= h + 3
                    value = total_weight - sum(model) - g - 2 * h
                    eps = next(e for e in range(3) if (value - 2 * e) % 3 == 0)
                    seen.add(eps)
                    z = (value - 2 * eps) // 3
                    r = 3**h - (a % 3**h) + (0, 2, 5)[eps] * 3 ** (h + q)
                    self.assertEqual((a // 3**z) % 3, 0)
                    self.assertLess(r, 3**z)
                    b, rem = divmod(a + 3**z + r, 3**h)
                    self.assertEqual(rem, 0)
                    self.assertEqual(b % 3, 2)
                    s = weight(b)
                    self.assertEqual(s, total_weight + 1 + weight(r) - 2 * (h + eps))
                    self.assertEqual(s - 1 - (3 * z + weight(r)) - sum(model), g)
                    model = insert(model, h, g)
                    k = top + 1
                    top += k
                    a = a * 3**k + b
                    total_weight += s
                self.assertEqual(weight(a), total_weight)
                self.assertEqual(model, drops(pairs))
        self.assertEqual(seen, {0, 1, 2})

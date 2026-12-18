"""Small direct cross-checks, independent of the full 120-step run."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
import unittest

import construct as c
from transfer import advance, bridge_ratio, harmonic, shorten


class TransferTest(unittest.TestCase):
    def test_short_suffixes(self):
        # Recompute actual costs on each chosen prefix. Do not truncate at merges.
        best = c.solver(c.anchors())
        for n in (262, 268, 274, 1030, 1042, 2085):
            self.assertEqual(best(n).excess, c.binary(n))
            for depth in (1, 2, 3):
                for bits in product((0, 1), repeat=5):
                    q = n
                    a = [best(q // 3**j).excess for j in range(depth+1)]

                    def state():
                        gaps = tuple(a[j+1]+2+(q//3**j)%3-a[j] for j in range(depth))
                        return q % 3**depth, gaps

                    key = state()
                    for bit in bits:
                        key = advance(*key, bit)
                        q = 2*q + bit
                        for j in reversed(range(depth+1)):
                            t = q // 3**j
                            a[j] += 1 + t%2
                            if j < depth:
                                a[j] = min(a[j], a[j+1]+2+t%3)
                        if a[0] < c.binary(q):
                            self.assertIsNone(key)
                            break
                        self.assertEqual(key, state())

    def test_same_residue(self):
        f = c.solver(c.anchors())
        for n, gap, saving in [(1030, 0, 2), (1042, 1, 0)]:
            self.assertEqual((n.bit_length(), n.bit_count(), n % 3), (11, 3, 1))
            self.assertEqual(f(n).excess, c.binary(n))
            self.assertEqual(f(n//3).excess+3-c.binary(n), gap)
            self.assertEqual(c.binary(2*n+1)-f(2*n+1).excess, saving)

    def test_projection_and_tail(self):
        s = Counter({(16, (0, 1, 2)): 2, (7, (0, 1)): 1, (4, (1, 0)): 1})
        self.assertEqual(shorten(s, 9, 3, 3), {(7, (0, 1)): 3, (1, (1,)): 1})
        self.assertEqual(harmonic(s, 9), Fraction(1, 4))
        for d in range(5):
            def risk(e):
                return 1 - Fraction(1, 2**(e+1))

            for t in range(3):
                total = Fraction()
                for x in (0, 1):
                    out = advance(t, (d,), x)
                    if out is not None:
                        total += Fraction(2-x, 3)*risk(out[1][0])
                self.assertEqual(total, risk(d))

    def test_slice_ratio(self):
        for a in range(1, 7):
            last = None
            for r in range(a, 21):
                actual = max(Fraction(comb(3*r-3*a, r-h)*3**(3*a-1),
                                      comb(3*r-1, r-1)*2**(3*a-h))
                             for h in range(1, min(r, 3*a)+1))
                self.assertEqual(bridge_ratio(r, a), actual)
                if last is not None:
                    self.assertLess(actual, last)
                last = actual


if __name__ == "__main__":
    unittest.main()

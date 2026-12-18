"""Finite controls for Lemma 2. These checks do not replace the proof."""
from collections import Counter
from fractions import Fraction
from itertools import product
import unittest

import construct as c


def valuation(x):
    return (x & -x).bit_length() - 1


class BarrierTest(unittest.TestCase):
    def test_seed_requirements(self):
        starts = c.START | c.anchors()
        self.assertEqual(len(starts), 52)
        for s, expr in starts.items():
            excess = expr.count("1") - 2*s
            self.assertGreaterEqual(excess, s.bit_length()-4)
            if s.bit_count() == 1:
                self.assertEqual(excess, c.binary(s))

    def test_constants(self):
        self.assertLess(5001**5001, 4*5000**5001)
        self.assertLess(4*15000, 2**16)
        self.assertLess(2*17**13, 18**13)
        self.assertLess(2*3**8*4, 4**8)
        self.assertLessEqual(17-Fraction(4998, 16*13), -7)
        for j in range(1, 101):
            self.assertEqual(valuation(3**j - 1), 1 if j % 2 else 2+valuation(j))

    def test_carries(self):
        # Exhaust short words ending in a ternary step. Fix its radix pattern
        # and ternary digits, then evaluate all binary choices at once.
        cases = 0
        for word in product("2abc", repeat=4):
            for last in "abc":
                template = word + (last,)
                a = template.count("2")
                js = [sum(ch != "2" for ch in template[i+1:])
                      for i in reversed(range(len(template))) if template[i] == "2"]
                ys = ["abc".index(v) for v in reversed(template) if v != "2"]
                offset = sum(y*3**j * 2**sum(i <= j for i in js) for j, y in enumerate(ys))
                for length in range(a+1):
                    mask = 2**length-1
                    seen, predictable = {}, {}
                    fibers = Counter()
                    for z in range(2**length):
                        n = 3
                        digits = iter(reversed([(z >> i) & 1 for i in range(a)]))
                        for ch in template:
                            n = 2*n+next(digits) if ch == "2" else 3*n+"abc".index(ch)
                        w = n & mask
                        expected = offset + sum((z & (1 << i))*3**j for i, j in enumerate(js))
                        self.assertEqual(w, expected & mask)
                        self.assertNotIn(w, seen)
                        seen[w] = z
                        for i in range(length):
                            key = (i, w % 2**i)
                            flip = ((w ^ z) >> i) & 1
                            self.assertEqual(flip, predictable.setdefault(key, flip))
                        fibers[(w-z) & mask] += 1
                    bound = 2**sum(valuation(3**j-1) for j in set(js[:length]))
                    self.assertLessEqual(max(fibers.values()), bound)
                    # p=1/3 on the input bits. Independent check of the exponential moment.
                    rho, mu = Fraction(3, 4), Fraction(17, 18)
                    moment = sum(2**(length-w.bit_count()) *
                                 rho**(z.bit_count()-w.bit_count()) /
                                 mu**((w ^ z).bit_count()) for w, z in seen.items())
                    self.assertEqual(moment, 3**length)
                    cases += 1
        self.assertEqual(cases, 1536)


if __name__ == "__main__":
    unittest.main()

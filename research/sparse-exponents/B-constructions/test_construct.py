"""Run via python3 -m unittest or pytest in this directory."""
import unittest
from itertools import product

import construct as c


class ConstructionTest(unittest.TestCase):
    def test_sizes(self):
        for r, count in {1: 1, 2: 5, **c.EXPECTED}.items():
            actual = c.layer(r)
            self.assertEqual(len(actual), count)
            self.assertEqual(actual, [k for k in range(1 << (3*r-1), 1 << (3*r))
                                      if k.bit_count() == r])

    def test_digits(self):
        for s in (2, 3):
            initial = 3 if s == 2 else 6
            for u, v in product("01abc", repeat=2):
                k, price = s, initial
                for ch in [u, v]:
                    p, d = {"0": (2, 0), "1": (2, 1), "a": (3, 0),
                            "b": (3, 1), "c": (3, 2)}[ch]
                    price += (p-1)*(2*k + 1) + 3*d
                    k = p*k + d
                tree = c.replay(k, price, s, u+v, c.START, expand=True)
                self.assertEqual(tree.count("1"), price)

    def test_minima_in_grammar(self):
        old = c.anchors()
        for seeds, expected in [({}, [11, 33, 84, 526]), (old, [11, 33, 82, 525])]:
            solve = c.solver(seeds)
            for k, price in zip([5, 15, 40, 259], expected):
                path = solve(k)
                self.assertEqual(2*k + path.excess, price)
                c.replay(k, price, path.start, path.steps, c.START | seeds, expand=True)

    def test_initial_increments(self):
        cost = {k: expr.count("1") - 2*k for k, expr in c.anchors().items()}
        self.assertTrue(all(cost[k+1] <= cost[k]+1 for k in range(20, 69)))
        self.assertEqual(cost[69], c.binary(69))

    def test_tampering(self):
        # 2 -> 6 -> 7 -> 8 uses two copies of P(2) and two increments.
        c.replay(8, 19, 2, "c", c.START, expand=True)
        for args in [(8, 15, 2, "c"), (8, 19, 2, "b"), (7, 19, 2, "c"),
                     (8, 19, 2, "2"), (8, 19, 4, "0")]:
            with self.assertRaises(ValueError):
                c.replay(*args, c.START)
        for expr in ("1+1*1", "3", "1+1+1+1", "(1+1+1", "1+1+1-1"):
            with self.assertRaises(ValueError):
                c.check_tree(expr, 2, 3)


if __name__ == "__main__":
    unittest.main()

"""Small offline regression and adversarial tests. Full comparison in replay.py."""
import io
import json
import unittest

from by_leaves import first_occurrences
from depth import min_depth
from reference import Root, Row, check_observation, evaluate, expression, facts, solve, tight


class ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = solve(150)
        cls.c = {n: row.cost for n, row in cls.t.items()}

    def profile(self, n):
        row = self.t[n]
        return check_observation(self.t, n, row.cost, row.roots, complete=True)

    def test_domain(self):
        for bad in (0, -1, True, 1.0, "4"):
            with self.assertRaises(ValueError):
                solve(bad)
        with self.assertRaises(ValueError):
            first_occurrences(0)

    def test_leaf(self):
        self.assertEqual(solve(1), {1: Row(1, (), 1)})
        self.assertEqual(evaluate(expression(self.t, 1)), (1, 1))
        self.assertEqual(self.profile(1), dict(category="leaf", can_add=False,
                         can_multiply=False, can_add_one=False, must_add_one=False,
                         n_add=0, n_mul=0, n_roots=0))
        with self.assertRaises(ValueError):
            facts(1, (Root("*", 1, 1),), exhaustive=True)

    def test_both_ten(self):
        self.assertEqual(self.t[10], Row(7, (Root("+", 1, 9), Root("*", 2, 5)), 40))
        self.assertEqual(self.profile(10), dict(category="both", can_add=True,
                         can_multiply=True, can_add_one=True, must_add_one=False,
                         n_add=1, n_mul=1, n_roots=2))
        a, b = [expression(self.t, 10, r) for r in self.t[10].roots]
        self.assertNotEqual(a, b)
        self.assertEqual(evaluate(a), (10, 7))
        self.assertEqual(evaluate(b), (10, 7))
        self.assertEqual(check_observation(self.t, 10, 7, reversed(self.t[10].roots),
                                           complete=True), self.profile(10))

    def test_equality_and_operator(self):
        self.assertEqual(self.t[4], Row(4, (Root("+", 1, 3), Root("+", 2, 2),
                                           Root("*", 2, 2)), 6))
        self.assertEqual(self.t[9], Row(6, (Root("*", 3, 3),), 4))
        self.assertEqual(self.t[12].roots, (Root("*", 2, 6), Root("*", 3, 4)))

    def test_prime_and_composite(self):
        self.assertTrue(self.profile(2)["must_add_one"])
        self.assertEqual(self.t[5].roots, (Root("+", 1, 4), Root("+", 2, 3)))
        self.assertFalse(self.profile(5)["must_add_one"])
        self.assertEqual(self.profile(6)["category"], "mul")
        self.assertEqual(self.t[46].roots, (Root("+", 1, 45),))
        self.assertFalse(tight(46, Root("*", 2, 23), self.c))

    def test_wrong_threshold_really_loses_a_root(self):
        for n, a in [(4, 2), (5, 2), (11, 2)]:
            k = self.c[n]
            self.assertIn(Root("+", a, n-a), self.t[n].roots)
            self.assertTrue(3 ** (k-1) < (a * (n-a)) ** 3 <= 3 ** k)
        # Here both child bounds saturate, but the parent is cheaper as a product.
        self.assertEqual((3 * 3)**3, 3**(2*self.c[3]))
        self.assertGreater((3 * 3)**3, 3**self.c[6])
        self.assertFalse(tight(6, Root("+", 3, 3), self.c))

    def test_threshold_is_not_sufficient(self):
        self.assertLessEqual((1 * 5)**3, 3**self.c[6])
        self.assertFalse(tight(6, Root("+", 1, 5), self.c))
        self.assertTrue(tight(10, Root("*", 2, 5), self.c))

    def test_partial_is_not_negative(self):
        one, product = self.t[10].roots
        a = check_observation(self.t, 10, 7, [one], complete=False)
        self.assertTrue(a["can_add_one"])
        for k in ("category", "can_multiply", "must_add_one", "n_add", "n_mul", "n_roots"):
            self.assertIsNone(a[k])
        p = check_observation(self.t, 10, 7, [product], complete=False)
        self.assertIsNone(p["can_add_one"])
        self.assertFalse(p["must_add_one"])
        self.assertTrue(p["can_multiply"])
        self.assertTrue(all(v is None for v in check_observation(
            self.t, 10, 7, [], complete=False).values()))
        self.assertIsNone(tight(10, product, {2: 2, 10: 7}))
        self.assertIsNone(tight(10, product, {2: 2, 5: 5}))

    def test_reject_mutations(self):
        a, b = self.t[10].roots
        for roots in ([], [a], [b], [a, b, b], [a, Root("*", 5, 2)],
                      [a, Root("*", 1, 10)], [a, b, Root("+", 2, 8)],
                      [a, Root("*", 2, 4)], [Root("+", True, 9), b],
                      [a, Root("*", 2, 5.0)], [a, Root("-", 2, 5)]):
            with self.subTest(roots=roots), self.assertRaises(ValueError):
                check_observation(self.t, 10, 7, roots, complete=True)
        for n, cost, roots, complete in [(10, 8, [], False), (10, 7, [b, b], False),
                                          (10, 7, [a], "False"), (151, 3, [], False),
                                          (6, 5, [Root("+", 1, 5)], False)]:
            with self.subTest(n=n), self.assertRaises(ValueError):
                check_observation(self.t, n, cost, roots, complete=complete)

    def test_structure_is_not_a_unique_reconstruction(self):
        self.assertEqual(len(self.t[8].roots), 1)
        self.assertEqual(self.t[8].trees, 12)
        x = "(1+1)"
        witnesses = {f"({x}*{expression(self.t, 4, r)})" for r in self.t[4].roots}
        self.assertEqual(len(witnesses), 3)
        self.assertTrue(all(evaluate(w) == (8, 6) for w in witnesses))
        self.assertEqual(evaluate("(1*1)"), (1, 2))  # valid, not optimal

    def test_strict_syntax(self):
        for s in ("", "(", "1)", "(11+)", "11", "(1)", "1+1", "(1-1)", "(1*2)",
                  "(1**1)", "(1+1)1", "1\n", "(1+1+1)", "(1 + 1)", "x", "0"):
            with self.subTest(s=s), self.assertRaises(ValueError):
                evaluate(s)

    def test_small_cost_check(self):
        f = first_occurrences(14)
        self.assertEqual(f.keys() & self.t.keys(), {n for n in self.t if self.t[n].cost <= 14})
        for n, row in self.t.items():
            if row.cost <= 14:
                self.assertEqual(f[n], (row.cost, set(row.roots), row.trees))

    def test_depth_with_flattening(self):
        self.assertEqual(min_depth(self.t)[:10], [0, 1, 1, 1, 1, 2, 3, 2, 2, 2])

    def test_json(self):
        from reference import write_rows
        out = io.StringIO()
        write_rows(solve(10), out)
        rows = [json.loads(line) for line in out.getvalue().splitlines()]
        self.assertEqual([r["n"] for r in rows], list(range(1, 11)))
        self.assertEqual(rows[-1]["roots"], [["+", 1, 9], ["*", 2, 5]])
        self.assertEqual(evaluate(rows[-1]["expression"]), (10, 7))


if __name__ == "__main__":
    unittest.main()

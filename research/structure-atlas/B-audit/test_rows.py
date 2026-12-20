import io
import json
import unittest

from check_rows import check
from reference import solve, write_rows


class OutputTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        out = io.StringIO()
        write_rows(solve(12), out)
        cls.lines = out.getvalue().splitlines()

    def test_correct(self):
        self.assertEqual(check(self.lines, 12), 17)
        self.assertEqual(check(self.lines[:1], 1), 0)

    def test_interval(self):
        for bad in (self.lines[:-1], self.lines + self.lines[:1],
                    self.lines[:1] + self.lines, self.lines[::-1]):
            with self.assertRaises(ValueError):
                check(bad, 12)

    def test_corruption(self):
        for field, value in [("n", 11), ("cost", 6), ("cost", 8), ("cost", 7.0),
                             ("ordered_trees", 2), ("can_add", 1), ("can_add_one", None),
                             ("expression", "1"), ("n_mul", 0), ("extra", True)]:
            row = json.loads(self.lines[9])
            row[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                check(self.lines[:9] + [json.dumps(row)], 10)
        with self.assertRaises(ValueError):
            check(['{"cost":1,' + self.lines[0][1:]], 1)

    def test_consistent_but_incomplete(self):
        # Keep a valid optimal expression, falsify all dependent metadata to agree.
        for n, count in [(4, 5), (10, 8)]:
            row = json.loads(self.lines[n-1])
            row["roots"].pop()
            row.update(can_multiply=False, category="add", n_mul=0,
                       must_add_one=(n == 10), n_roots=len(row["roots"]),
                       ordered_trees=count)
            with self.subTest(n=n), self.assertRaises(ValueError):
                check(self.lines[:n-1] + [json.dumps(row)], n)

    def test_inflated_cost_even_when_some_split_attains_it(self):
        # 6 = 1+5 costs 6 but 2*3 beats it.
        row = json.loads(self.lines[5])
        row["cost"] = 6
        with self.assertRaisesRegex(ValueError, "beaten price"):
            check(self.lines[:5] + [json.dumps(row)], 6)

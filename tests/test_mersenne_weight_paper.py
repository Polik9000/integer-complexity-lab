"""Run the manuscript's reproduction package (papers/mersenne-binary-weight/code)."""

import runpy
import unittest
from pathlib import Path

CODE = Path(__file__).resolve().parents[1] / "papers/mersenne-binary-weight/code"


class Package(unittest.TestCase):
    def test_trees(self):
        self.assertEqual(runpy.run_path(str(CODE / "trees.py"))["main"](), 0)

    def test_certificate(self):
        mod = runpy.run_path(str(CODE / "verify_drift.py"))
        v = mod["generate"]()
        self.assertEqual(mod["digest"](v), mod["F_DIGEST"])
        report = mod["check"](v)
        self.assertEqual(report["states"], 20160)
        self.assertEqual(report["oscillation"], "7459621/1000000")
        self.assertEqual(len(mod["controls"](v)), 4)
        mod["budget"]()


if __name__ == "__main__":
    unittest.main()

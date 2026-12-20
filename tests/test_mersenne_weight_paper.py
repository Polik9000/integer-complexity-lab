"""Run the manuscript's reproduction package (papers/mersenne-binary-weight/code)."""

import runpy
import subprocess
import sys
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
        # Numbers quoted in the proof of Lemma 4.1.
        self.assertEqual(report["right_hand_sides"],
                         {2: 2656000, 3: 6314490, 5: 15417602, 7: 26097171})
        self.assertEqual(report["states_with_exactly_1_2_3_4_admissible_primes"],
                         [15290, 4639, 231, 0])
        self.assertEqual(report["smallest_admissible_prime_counts"],
                         {2: 15841, 3: 2659, 5: 1217, 7: 443})
        self.assertEqual(report["smallest_slack_below_margin"], ["38", 1590, 2])
        self.assertEqual(report["min_max"], [-2790721, 4668900])
        ex = mod["example"](v)
        self.assertEqual((ex["v(s)"], ex["successors"], ex["v(successors)"]),
                         (-229948, [795, 10875], [-86734, 281762]))
        self.assertEqual(ex["drift_times_S"], "-538")
        mod["budget"]()

    def test_trees_under_optimisation(self):
        # Run trees.py as a separate process with -O: asserts would be stripped,
        # explicit checks must still run and print the same count.
        out = subprocess.run([sys.executable, "-I", "-O", str(CODE / "trees.py")],
                             capture_output=True, text=True, check=True).stdout
        self.assertIn("PASS: 197956 checks (195120 remainder-transfer comparisons)", out)

    def test_trees_checks_are_not_asserts(self):
        mod = runpy.run_path(str(CODE / "trees.py"))
        with self.assertRaises(mod["CheckFailed"]):
            mod["need"](False, "deliberate failure")
        self.assertNotIn("assert ", (CODE / "trees.py").read_text())


if __name__ == "__main__":
    unittest.main()

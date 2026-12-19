"""Regression test for the A certificate checker (D2 §3.2, E patch, H integration).

Before the fix, `certificate.py --check` accepted a potential whose span was
>= 8 * SCALE. The telescoping bound in BLOCK (3) needs span < 8, so such a CSV
must be rejected. Here the patched checker must:
  * reproduce the canonical CSV and accept it with 5 rejected controls;
  * reject the D2 mutation (state 23 raised to span 1031476) and span 80000;
  * accept span 79999 and a constant shift (only the width matters).
"""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "research/sparse-exponents/A-literature/certificate.py"
CANONICAL = "e3e8e0d67356f1aacda1e4719d6e2b322ce439df897ea4279b02f2a7f4d29caa"
WIDE = "70537d45cfe6d2fec3333df06e84839da5391580ec9744cac39a7898dfaa2d38"


def run(*args):
    return subprocess.run([sys.executable, "-I", str(SCRIPT), *args],
                          text=True, capture_output=True, timeout=300)


class SpanCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        out = run("--emit", str(cls.dir / "canonical.csv"))
        assert out.returncode == 0, out.stderr
        cls.report = json.loads(out.stdout)
        cls.raw = (cls.dir / "canonical.csv").read_bytes()
        cls.lines = cls.raw.splitlines(keepends=True)
        cls.low = min(int(line.split(b",")[0]) for line in cls.lines)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def write(self, name, rows):
        path = self.dir / name
        path.write_bytes(b"".join(rows))
        return path

    def mutant(self, span):
        rows = list(self.lines)
        rows[23] = f"{self.low + span},2\n".encode("ascii")
        return self.write(f"span-{span}.csv", rows)

    def test_canonical_unchanged_and_accepted(self):
        self.assertEqual(hashlib.sha256(self.raw).hexdigest(), CANONICAL)
        self.assertEqual(len(self.lines), 20160)
        self.assertEqual(self.lines[23], b"2808,2\n")
        self.assertEqual(self.report["rejected_controls"], 5)
        out = run("--check", str(self.dir / "canonical.csv"))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout)["rejected_controls"], 5)

    def test_d2_mutation_rejected(self):
        path = self.mutant(1031476)
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), WIDE)
        out = run("--check", str(path))
        self.assertNotEqual(out.returncode, 0)
        self.assertTrue(out.stderr.rstrip().endswith("ValueError: potential span"),
                        out.stderr)

    def test_span_boundary(self):
        bad = run("--check", str(self.mutant(80000)))
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("potential span", bad.stderr)
        good = run("--check", str(self.mutant(79999)))
        self.assertEqual(good.returncode, 0, good.stderr)

    def test_shift_invariant(self):
        rows = [str(int(u) + 10**6).encode("ascii") + b"," + p
                for u, p in (line.split(b",", 1) for line in self.lines)]
        out = run("--check", str(self.write("shift.csv", rows)))
        self.assertEqual(out.returncode, 0, out.stderr)


if __name__ == "__main__":
    unittest.main()

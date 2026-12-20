import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sources
from reference import solve
from replay import published_witnesses, verify


class ExternalEvidenceTests(unittest.TestCase):
    def test_paper_witnesses(self):
        # The small upper-bound expressions only require C(2), C(3), C(6).
        # The other checks in this routine cover the cited small examples.
        self.assertEqual(published_witnesses(solve(4838)),
                         {"353942783": 63, "10278600694": 72})

    def test_small_summary(self):
        data = verify(solve(10), 10)
        self.assertEqual(data["sum_pairs"], 25)
        self.assertEqual(data["factor_pairs"], 5)
        self.assertEqual(data["wrong_exponent_first"], [(4, 2), (5, 2)])
        self.assertEqual(data["solid_only_lost"], 2)

    def test_sample_offset_and_short_input(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(
                sources.SCOPE, {"A005245": (1, 3)}, clear=True):
            path = Path(tmp) / "A005245.seq"
            for offset, raw in [(0, "1,2,3"), (1, "1,2")]:
                path.write_text(f"%S A005245 {raw}\n%O A005245 {offset},2\n")
                with self.assertRaises(ValueError):
                    sources.extract(path.parent)
            path.write_text("%S A005245 1,2,\n%T A005245 3\n%O A005245 1,2\n")
            self.assertEqual(sources.extract(path.parent)["A005245"], [1, 2, 3])

    def test_digest_rejects_mutation_and_short_series(self):
        good = list(range(10000))
        blob = sources.encode(1, good) + b"\n"
        with patch.dict(sources.B_FILES, {"test": (len(blob), sources.digest(blob), 1)},
                        clear=True):
            sources.check_b_files({"test": good})
            for bad in (good[:-1], [1]+good[1:]):
                with self.assertRaises(ValueError):
                    sources.check_b_files({"test": bad})


if __name__ == "__main__":
    unittest.main()

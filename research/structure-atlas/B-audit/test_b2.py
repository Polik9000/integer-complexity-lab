"""Fast local fixtures. No A checkout, corpus, new search or network needed."""
from decimal import Decimal
import gzip
import json
from pathlib import Path
import tempfile
import unittest

from audit_common import unique
from check_database import facts, nearest
from check_lower_b import CAP, SEED, ident, independent
from check_sparse import Entry, fermat, parse
from check_wide import roots
from cover_bounds import Bounds
from reference import solve
from supplement import propose, verify


class BlindCrossChecks(unittest.TestCase):
    def test_loose_interval(self):
        ref = solve(300)
        c = [0]+[ref[n].cost for n in range(1, 301)]
        for n in range(1, 301):
            self.assertEqual({q[:3] for q in roots(n, c)}, set(ref[n].roots))

    def test_partition_cutoff(self):
        # Exhaustive value-set recurrence for small numbers of leaves.
        rows = [set(), {1}]
        for i in range(2, 15):
            values = {t for j in range(1, i) for x in rows[j] for y in rows[i-j]
                      for t in (x+y, x*y)}
            self.assertEqual(max(values), CAP[i])
            rows.append(values)
        c = Bounds([sorted(row) for row in rows], 1000)
        for k, row in enumerate(rows):
            for x in row:
                self.assertEqual(c.lower(x), next(i for i, s in enumerate(rows) if x in s))

    def test_unsound_layers(self):
        # A spurious 4 at k=3 hides [1,3]. That is harmless for a one-sided cover.
        self.assertEqual(Bounds([[], [1], [2], [4]], 1).lower(4), 3)
        for rows, size in [([[], [1], [1]], 5), ([[], [1], [2], [2]], 1),
                           ([[], [1], [1, 2], [1, 2]], 4)]:
            with self.assertRaises(ValueError):
                Bounds(rows, size)

    def test_partial(self):
        self.assertEqual(facts("PARTIAL", {("+", 1, 9, 1, 6)}),
                         (None, 1, None, None, None, 1, None))
        self.assertEqual(facts("UNKNOWN", set()), (None,)*7)
        with self.assertRaises(ValueError):
            facts("UNKNOWN", {("+", 1, 9, 1, 6)})
        with self.assertRaises(ValueError):
            Entry(3, "bounds", "UNKNOWN").bounds(3)

    def test_trees(self):
        ans, nodes = parse("1+1*1+1")
        self.assertEqual((ans, len(nodes)), ((3, 4), 3))
        self.assertEqual(nodes[0][1][0], "*")
        for bad in ("", "(", "*", "12", "11", "(1)1", "1^1", "1*()", "1+1)", "1$"):
            with self.assertRaises(ValueError):
                parse(bad)
        self.assertEqual(parse(fermat(63))[0], (ident("m64"), 132))

    def test_log(self):
        self.assertEqual(nearest([], 1), Decimal("1"))
        self.assertEqual(nearest([(3, 18)], 54), Decimal("0"))
        self.assertEqual(nearest([(2, 1), (5, 1)], 7), Decimal("0.712290177"))

    def test_stream(self):
        records = [dict(type="header", version=1, target="4", claim_gt=3,
                        table=dict(T=1, sha256=SEED)),
                   dict(type="claim", m=4, j=3, f=[[2, 2]]), dict(type="end", records=1)]
        with tempfile.TemporaryDirectory() as d:
            file = Path(d)/"sample.gz"

            def store():
                file.write_bytes(gzip.compress("".join(json.dumps(r)+"\n" for r in records).encode()))

            store()
            self.assertEqual(independent(file, 4, 3), (1, 1))
            records[0]["claim_gt"] = records[1]["j"] = 4
            store()
            with self.assertRaisesRegex(ValueError, "open product"):
                independent(file, 4, 4)
            records[1]["f"] = [[2.0, 2]]
            store()
            with self.assertRaises(ValueError):
                independent(file, 4, 4)
            with self.assertRaises(ValueError):
                json.loads('{"m":4,"m":3}', object_pairs_hook=unique)

    def test_no_large_mersenne_expansion(self):
        n = ident("m63")
        self.assertIsNone(propose(n, 100, lambda x: 1))
        self.assertFalse(verify({"target": str(n), "gt": 100, "steps": [[str(n), 100]]},
                                n, 100, lambda x: 1))


if __name__ == "__main__":
    unittest.main()

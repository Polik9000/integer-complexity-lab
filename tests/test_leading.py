"""Finite DP oracle, two different enumerations, search and adversarial certificate checks."""
import gzip
import json
from pathlib import Path
import random

import pytest

from algorithms.leading import RankBound, RankSearch, leading_rows
from algorithms.exact_table import complexity_table
from certificates.lower import check_rank as audit
from tests.test_exact_single import IRAIDS_A


def full_rows(budget):
    rows = [set(), {1}]
    for b in range(2, budget+1):
        row = set()
        for i in range(1, b):
            for a in rows[i]:
                for c in rows[b-i]:
                    row.update((a+c, a*c))
        rows.append(row)
    return rows


@pytest.mark.parametrize("width", [1, 2, 3, 7, 27, 128, 4096])
def test_both_ranks_and_boundaries(width):
    full = full_rows(19)
    expected = [sorted(row, reverse=True)[:width] for row in full]
    assert leading_rows(19, width) == expected
    assert audit.binary_rows(19, width) == [row[::-1] for row in expected]
    r = RankBound(19, width)
    witness = audit.Ranks(19, width)
    for n in range(1, 1001):
        exact = next((b for b, row in enumerate(full) if n in row), 20)
        assert r.lower(n) == witness.lower(n) <= exact
        if n in r.first:
            assert r.first[n] == exact


def test_search_at_and_below_budget():
    table = complexity_table(30000)
    rng = random.Random(901)
    for width in [1, 11, 64]:
        s = RankSearch(RankBound(32, width), table[:51])
        for n in [1, 6, 8, 39, 51, 1439, 29999] + rng.sample(range(51, 30001), 500):
            v = table[n]
            for b in (v-2, v-1, v+1, v-1, v):
                assert s.at_most(n, b) == min(v, b+1)
        assert s.calls > 0


def test_iraids_table():
    s = RankSearch(RankBound(85, 128), complexity_table(1000))
    for k, a in IRAIDS_A.items():
        v = 2*k + a
        assert s.at_most(2**k-1, v) == v


def test_reject_out_of_scope():
    s = RankSearch(RankBound(2, 1), [0, 1])
    with pytest.raises(ValueError):
        s.at_most(35, 18)
    with pytest.raises(ValueError):
        s.at_most(10**25, 30)
    for build in (audit.binary_rows, leading_rows):
        with pytest.raises(ValueError):
            build(5, 0)


def test_checker_exhaustive_root_controls(tmp_path):
    from algorithms.certificate_emit import CertificateEmitter, open_cert
    path = tmp_path / "test.gz"
    c = complexity_table(1000)
    ranks = audit.Ranks(32, 7)
    s = RankSearch(RankBound(32, 7), c[:21])
    n, v = 997, c[997]
    assert s.at_most(n, v-1) == v
    out = CertificateEmitter(open_cert(str(path)), n, v-1, 1, audit.SHA)
    for m, j, _ in s.claims():
        out.claim(m, j)
    out.close()
    assert audit.check(path, n, v-1, ranks) == (n, v-1)
    with pytest.raises(audit.v2.Reject):
        audit.check(path, n+1, v-1, ranks)
    with gzip.open(path, "rt") as file:
        data = [json.loads(line) for line in file]
    assert data[-2]["m"] == n
    for change in ("float", "missing", "raise"):
        copy = json.loads(json.dumps(data))
        if change == "float":
            copy[-2]["f"][0][0] = 997.0
        elif change == "missing":
            del copy[-2]
            copy[-1]["records"] -= 1
        else:
            copy[-2]["j"] += 1
            copy[0]["claim_gt"] += 1
        with gzip.open(path, "wt") as file:
            file.writelines(json.dumps(row)+"\n" for row in copy)
        with pytest.raises(audit.v2.Reject):
            audit.check(path, n, v-int(change != "raise"), ranks)


def test_new_witness_targets():
    certs = Path(__file__).resolve().parents[1] / "certificates/exp0009"
    values = {int(cert["n"]): cert["ones"] for path in certs.glob("*.json")
              if (cert := json.loads(path.read_text()))}
    assert values == {193707721: 58, 761838257287: 84, 2**67-1: 140,
                      2**68-1: 141, 2**69-1: 144,
                      **{(2**64+1)*f: v for f, v in zip((1, 3, 5, 15, 17, 51),
                                                        (129, 132, 134, 137, 138, 141))}}

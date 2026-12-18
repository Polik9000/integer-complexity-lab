"""One-sided coverage, independent Lucas checks and mutations."""
import gzip
import json

import pytest

from algorithms.certificate_emit import CertificateEmitter, open_cert
from algorithms.leading import RankBound, RankSearch, leading_rows
from algorithms.exact_table import complexity_table
from certificates.lower import check_cover as c
from tests.test_leading import full_rows


def test_containment_and_corruption():
    for width in (1, 2, 42, 500):
        rows = leading_rows(18, width)
        cover = c.Cover(rows, width)
        for k, values in enumerate(full_rows(18)):
            assert all(cover.lower(n) <= k for n in values)
        rows[9][0] -= 1
        with pytest.raises(c.Invalid):
            c.Cover(rows, width)
    # A spurious entry in a partial final row is safe.
    rows = [[], [1], [2,1], [7,3,2,1]]
    assert c.Cover(rows, 5).lower(7) == 3
    with pytest.raises(c.Invalid, match="uncovered"):
        c.Cover([[], [1], [2,1], [7,2,1]], 5)


def test_lucas_validation():
    known = {2}
    with pytest.raises(c.Invalid):
        c.prove_prime(65537, 2, [2], known)
    c.prove_prime(65537, 3, [2], known)
    assert c.factors(131074, [[2,1],[65537,1]], known) == [1,2,65537,131074]
    with pytest.raises(c.Invalid):
        c.factors(131074, [[2,1],[65537.0,1]], known)
    with pytest.raises(c.Invalid):
        c.factors(131074, [[2,1]], known)
    with pytest.raises(c.Invalid):
        c.prove_prime(65539, 3, [2], known)


def test_sorted_claims_and_mutants(tmp_path):
    n = 997
    table = complexity_table(n)
    v = table[n]
    cover = c.Cover(leading_rows(32, 7), 7)
    s = RankSearch(RankBound(32, 7), table[:21])
    assert s.at_most(n, v-1) == v
    path = tmp_path / "c.gz"
    em = CertificateEmitter(open_cert(str(path)), n, v-1, 1, c.SHA)
    for m, j, _ in s.claims():
        em.claim(m,j)
    em.close()
    assert c.verify(path, n, v-1, cover)["target"] == n
    with pytest.raises(c.Invalid):
        c.verify(path, n+1, v-1, cover)
    with gzip.open(path, "rt") as src:
        body = [json.loads(line) for line in src]
    for mutation in ("raise", "truncate", "count", "zero", "fake", "order"):
        data = json.loads(json.dumps(body))
        if mutation == "raise":
            data[0]["claim_gt"] += 1
            data[-2]["j"] += 1
        elif mutation == "truncate":
            data.pop()
        elif mutation == "count":
            data[-1]["records"] += 1
        elif mutation == "zero":
            data[-2]["m"] = 0
        elif mutation == "fake":
            data[-2]["f"] = [[996,1]]
        else:
            data[-3], data[-2] = data[-2], data[-3]
        with gzip.open(path, "wt") as dst:
            dst.writelines(json.dumps(row)+"\n" for row in data)
        with pytest.raises(c.Invalid):
            c.verify(path, n, v-int(mutation != "raise"), cover)

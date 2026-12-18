"""Oracles for EXP-0009's exploratory calculations."""
from itertools import permutations
from pathlib import Path
import sys

from tests.test_leading import full_rows
from tests.test_exact_single import IRAIDS_A

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"experiments/EXP-0009-mersenne-rank"))
import structures as st
import density
from upper import binary, fermat_expression, make
sys.path.pop(0)


def test_cole_and_witnesses():
    data = st.elementary()
    assert data["classes_mod536"] == [1,135]
    assert data["ll_residue"] != 0
    for tag in ("p", "q", "m67", "m68", "m69"):
        cert = make(tag)
        assert st.checked(cert["expression"], int(cert["n"])) == cert["ones"]


def test_modular_maxima():
    full = full_rows(17)
    for q in (1, 2, 8, 9, 27, 134):
        for row, values in zip(st.residue_rows(q, 17), full):
            expected = {}
            for v in values:
                expected[v%q] = max(expected.get(v%q, 0), v)
            assert row == expected


def test_sequences():
    f, l = st.sequences(10000)
    for n in range(1,10001):
        z = st.greedy(n, f, 2)
        assert sum(f[i] for i in z) == n
        assert all(i-j > 1 for i,j in zip(z,z[1:]))
        assert sum(l[i] for i in st.greedy(n, l, 0)) == n
    for i in range(2,len(f)):
        for j in range(2,i):
            if (i+j)%2 == 0:
                m,d = (i+j)//2, (i-j)//2
                assert f[i]+f[j] == (f[d]*l[m] if d%2 else l[d]*f[m])
    rows = st.fibonacci()["cases"]
    assert len(rows[67]["indices"]) == 24
    assert rows[67]["direct_lb"] == 1488
    for k,row in rows.items():
        assert row["paired_ub"] <= row["direct_ub"]
        if k in IRAIDS_A:
            assert min(row["paired_ub"], row["lucas_ub"]) >= 2*k + IRAIDS_A[k]


def test_exponent_trees():
    g, how = st.exponent_costs(128)
    for k in range(2,129):
        assert st.checked(binary(k), 2**k-1) == 2*k+st.binary_excess(k)
        assert st.checked(st.expand(k, how, {}), 2**k-1) == 2*k+g[k]
        assert g[k] <= st.binary_excess(k)
        if k in IRAIDS_A:
            assert g[k] >= IRAIDS_A[k]


def test_base96_by_all_six_orders():
    costs, _ = st.cost_block(5,1)
    def cost(n, factors):
        v = 0
        for p in factors:
            v += p-1 + n%p
            n //= p
        return v
    orders = set(permutations((2,2,2,2,2,3)))
    assert list(costs) == [min(cost(n,order) for order in orders) for n in range(96)]
    assert sum(costs) == 945
    assert 2**105 < 96**16   # 945/96 < 1.5 log2(96)


def test_costs_forward_and_backward():
    for a in range(7):
        for b in range(4):
            assert density.forward(a, b) == st.cost_block(a, b)[0]
    assert 4*15**600 * 8**279 < 16**600 * 7**279
    assert (2**16 * 3**3)**293 > 2**6080


def test_fermat_masks_and_complements():
    for mask in range(1, 70):
        # Expansion by distributivity, using all binary submasks.
        n = sum(1 << x for x in range(mask+1) if x & mask == x)
        assert st.checked(fermat_expression(mask), n) == 2*mask + mask.bit_count()
        if mask < 63:
            other = st.evaluate(fermat_expression(63 ^ mask))
            assert n * other.value == 2**64 - 1
            assert 2*mask + mask.bit_count() + other.ones == 132
        if mask >= 64:
            assert make(f"f{mask}")["n"] == str(n)

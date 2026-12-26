"""T0059: unit checks of the basic sets used by research/atlas2/T0059-H0010-bounded-defect/build_cover.py
(Altman 2015, arXiv:1310.2894v2: B_alpha of Def. 2.5, T_alpha of Def. 2.8, the solid numbers b with
||b|| < level * alpha + 3 log_3 2 of the proof of Thm 4.10), for alpha = 99/100.

Each set is compared with a second computation written here from the definitions: a plain O(n^2) dynamic program
for ||n||, float comparisons with an explicit margin check, and brute-force definitions.  The coverage test
cover_check.py cannot see errors in T_alpha, in the B element 244 or in the level-4 solid b = 6 (T0059 red team),
so these tests are their direct check.  The expected lists were also obtained by the red team's independent
reimplementation (research/atlas2/T0059-H0010-bounded-defect/red-team/).
"""
import importlib.util
import math
import os

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
BC = os.path.join(HERE, '..', 'research', 'atlas2', 'T0059-H0010-bounded-defect', 'build_cover.py')
ALPHA = 0.99
L3 = math.log(3)

B_EXPECTED = [2, 3, 4, 5, 7, 8, 10, 14, 16, 19, 20, 28, 32, 40, 64, 82, 128, 244, 256, 512]
T_EXPECTED = [1, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 46, 47, 53, 55, 59, 61, 67, 71, 73, 79, 82, 83,
              89, 97, 101, 103, 107, 109, 113, 115, 118, 121, 127, 131, 137, 139, 145, 149, 151, 157, 161, 163, 167,
              173, 179, 181, 191, 193, 197, 199, 211, 217, 223, 227, 229, 233, 235, 239, 241, 244, 251, 253, 257, 263,
              269, 271]
SOLIDS_EXPECTED = {2: [1], 3: [1], 4: [1, 6], 5: [1, 6, 8, 9]}


def plain_dp(nmax):
    """||n|| for n <= nmax by the defining recursion (all sums and all factorizations)."""
    c = [0] * (nmax + 1)
    c[1] = 1
    for n in range(2, nmax + 1):
        best = min(c[a] + c[n - a] for a in range(1, n // 2 + 1))
        d = 2
        while d * d <= n:
            if n % d == 0:
                best = min(best, c[d] + c[n // d])
            d += 1
        c[n] = best
    return c


@pytest.fixture(scope='module')
def repo_sets():
    spec = importlib.util.spec_from_file_location('t0059_build_cover', BC)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.basic_sets(99, 100)


@pytest.fixture(scope='module')
def dp():
    return plain_dp(3 * 512)


def delta(c, n):
    return c[n] - 3 * math.log(n) / L3


def test_b_alpha(repo_sets, dp):
    # exhaustive scan of leaders n <= 3 * 512 (Lemma W1 of T0031 bounds them by 512 for alpha = 0.99)
    out = []
    for n in range(1, 3 * 512 + 1):
        if n % 3 == 0 and dp[n] >= dp[n // 3] + 3:
            continue                                  # not a leader
        d = delta(dp, n)
        assert abs(d - ALPHA) > 1e-6                  # float comparison is safe
        if d < ALPHA and n > 1:
            out.append(n)
    assert out == B_EXPECTED
    assert repo_sets['B'] == B_EXPECTED
    assert 13 not in out and abs(delta(dp, 13) - 0.995847441582) < 1e-9


def test_t_alpha(repo_sets, dp):
    thr = 3 ** ((1 - ALPHA) / 3) - 1
    nmax = max(n for n in range(2, 400) if 1 / (n - 1) > thr)
    assert nmax == 273 and abs(1 / (nmax - 1) - thr) > 1e-9 and abs(1 / nmax - thr) > 1e-9

    def solid(b):
        return all(dp[a] + dp[b - a] > dp[b] for a in range(1, b // 2 + 1))

    def m_irreducible(n):
        return all(dp[a] + dp[n // a] > dp[n] for a in range(2, n) if n % a == 0)

    out = [1] + [n for n in range(2, nmax + 1) if m_irreducible(n)
                 and not any(solid(b) and dp[n] == dp[n - b] + dp[b] for b in range(2, n // 2 + 1))]
    assert out == T_EXPECTED
    assert repo_sets['T'] == T_EXPECTED


def test_solids(repo_sets, dp):
    def solid(b):
        return all(dp[a] + dp[b - a] > dp[b] for a in range(1, b // 2 + 1))
    for level, expected in SOLIDS_EXPECTED.items():
        lim = level * ALPHA + 3 * math.log(2) / L3
        assert all(abs(dp[b] - lim) > 1e-6 for b in range(1, 200))
        # ||b|| >= 3 log_3 b, so ||b|| < lim forces b < 3^(lim/3) < 200
        brute = [b for b in range(1, 200) if dp[b] < lim and solid(b)]
        assert brute == expected
        assert repo_sets['solids_for'](level) == expected

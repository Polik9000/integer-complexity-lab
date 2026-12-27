"""Independent finite checks for Atlas III B, no download needed."""
import csv
import importlib.util
import itertools
import math
from collections import Counter, defaultdict
from pathlib import Path
import shutil
import subprocess

import pytest

EXP = Path(__file__).resolve().parents[1] / "experiments/EXP-0022-atlas3-density"


def load(name):
    spec = importlib.util.spec_from_file_location("atlas3b_" + name, EXP / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def direct(n):
    c = [0, 1]
    for v in range(2, n+1):
        a = min(c[i] + c[v-i] for i in range(1, v))
        c.append(min([a] + [c[i] + c[v//i] for i in range(2, v) if v % i == 0]))
    return c


def test_small_arithmetic_and_tight_transfer():
    c = direct(4000)
    assert (c[107], c[321]) == (16, 18)
    assert sum(map(int, "10222")) == 7 and int("10222", 3) == 107
    for m in range(1, 4000//321+1):
        if c[m*107] == c[m]+16:
            assert c[m*321] < c[m*107]+3


def test_both_extrema_are_attainable(monkeypatch):
    monkeypatch.syspath_prepend(str(EXP))
    bounds = load("analyse").bounds
    for x in itertools.combinations_with_replacement(range(4), 5):
        possible = defaultdict(set)
        for y in itertools.product(*(range(v+1) for v in x)):
            counts = Counter(i for i, j in zip(x, y) if i > j)
            possible[tuple(sorted(y))].add(tuple(counts[i] for i in range(4)))
        for y, feasible in possible.items():
            low, high, _ = bounds(Counter(x), Counter(y), 1)
            assert tuple(low[i] for i in range(4)) in feasible
            assert tuple(high[i] for i in range(4)) in feasible
            assert all(all(low[i] <= row[i] <= high[i] for i in range(4)) for row in feasible)
    with pytest.raises(ValueError):
        bounds(Counter([0]), Counter([1]), 1)
    with pytest.raises(ValueError):
        bounds(Counter([1]), Counter([0]), 2)


@pytest.mark.skipif(not shutil.which("g++"), reason="requires g++")
@pytest.mark.parametrize("raw", [False, True])
def test_every_cell_by_unpruned_dp(tmp_path, raw):
    c = direct(7000)
    file = tmp_path / "cost.bin"
    file.write_bytes(bytes(c))
    scan = tmp_path / "scan"
    flags = ["-DRAW_COST"] if raw else []
    subprocess.run(["g++", "-std=c++17", "-O2", *flags, EXP/"scan.cpp", "-o", scan], check=True)
    endpoints = list(load("edges").endpoints((len(c)-1)//3))
    for j, a in enumerate(endpoints):
        assert a**60 <= 3**j < (a+1)**60
    inp = " ".join(map(str, endpoints))
    res = subprocess.run([scan, file], input=inp, capture_output=True, text=True, check=True)
    seen = {}
    for row in csv.reader(res.stdout.splitlines()[1:]):
        values = tuple(map(int, row))
        key = values[:4]
        assert key not in seen
        seen[key] = values[4:]
    expected = defaultdict(lambda: [0]*6)
    for n in range(1, len(c)):
        k = c[n] if raw else math.floor(20*c[n]-60*math.log(n, 3)+1e-10)
        prev = 0
        for h in range(1, 7):
            if n*3**h >= len(c):
                break
            d = c[n] - (c[n*3**h]-3*h)
            key = n.bit_length()-1, h, int(n % 3 != 0)
            a = expected[key+(k,)]
            a[0] += 1
            expected[key+(k-(1 if raw else 20)*d,)][1] += 1
            a[2] += d > 0
            a[3] += prev == 0 and d > 0
            a[4] += prev == 0
            a[5] += d
            prev = d
    assert seen == {key: tuple(value) for key, value in expected.items()}
    file.write_bytes(bytes([0, 1, 2, 20]))
    assert subprocess.run([scan, file], input=inp, capture_output=True, text=True).returncode == 4


def test_stored_windows_and_masks():
    for row in csv.DictReader((EXP/"windows.csv").read_text().splitlines()):
        x = {k: int(v) for k, v in row.items()}
        assert x["low"] <= x["hit"] <= x["high"] <= min(x["n"], x["amount"])
        assert x["first"] <= min(x["at_risk"], x["hit"])
        assert x["complete"] == (3**x["h"]*(2**(x["b"]+1)-1) <= 4_000_000_000)
    for row in csv.DictReader((EXP/"family.csv").read_text().splitlines()):
        _, w, g, r, count, sharp, tight, first = map(int, row.values())
        assert count == math.comb(w-1-(r-1)*(g-1), r-1)
        assert sharp <= tight <= first <= count


def test_all_time_marginals(monkeypatch):
    """Enumerate all three-person, three-step downward trajectories on four levels."""
    monkeypatch.syspath_prepend(str(EXP))
    history_bounds = load("histories").history_bounds
    for start in itertools.combinations_with_replacement(range(4), 3):
        ways = defaultdict(set)
        choices = [list(itertools.combinations_with_replacement(range(a+1), 3))
                   for a in start]
        for per_person in itertools.product(*choices):
            marg = tuple(tuple(sorted(col)) for col in zip(*per_person))[::-1]
            strict = Counter(a for a, v in zip(start, per_person) if v[0] < a)
            ways[marg].add(tuple(strict[i] for i in range(4)))
        for key, possible in ways.items():
            low, high = history_bounds([Counter(start), *map(Counter, key)], 1)
            assert tuple(low[i] for i in range(4)) in possible
            assert tuple(high[i] for i in range(4)) in possible
            assert all(all(low[i] <= v[i] <= high[i] for i in range(4)) for v in possible)


def test_separated_hazard_intervals():
    rows = {}
    for row in csv.DictReader((EXP/"relative.csv").read_text().splitlines()):
        b, h, start, end, size, low, hit, high, *_ = map(int, row.values())
        if h == 1 and 20 <= b <= 29 and 15 <= start <= 40:
            assert end == start+5 and low <= hit <= high
            rows[b, start] = (size, low, high)
    assert len(rows) == 60
    for b in range(20, 30):
        for start in range(15, 40, 5):
            n1, _, hi = rows[b, start]
            n2, lo, _ = rows[b, start+5]
            assert 10000*(lo*n1 - hi*n2) > 215*n1*n2


def test_antichain_expansion():
    """Check all plane forests up to six vertices, with varying exponent labels."""
    from fractions import Fraction
    for n in range(1, 7):
        # A valid preorder closes zero or more open ancestors at each step.
        for depth in itertools.product(*(range(i+1) for i in range(n))):
            if any(b > a+1 for a, b in zip(depth, depth[1:])):
                continue
            ancestors, stack = [], []
            for v, d in enumerate(depth):
                stack = stack[:d]
                ancestors.append(set(stack))
                stack.append(v)
            x = [v % 4 + 1 for v in range(n)]
            base = [2**(v % 3) * 3**((n+v) % 4) for v in range(n)]
            full, mono = base.copy(), base.copy()
            for v in reversed(range(n)):
                full[v] += x[v]
                if ancestors[v]:
                    parent = max(ancestors[v])
                    full[parent] *= full[v]
                    mono[parent] *= mono[v]
            terms = [Fraction(x[v], mono[v]) for v in range(n)]
            total = 0
            for mask in range(1 << n):
                chosen = {v for v in range(n) if (mask >> v) & 1}
                if all(ancestors[v].isdisjoint(chosen) for v in chosen):
                    total += math.prod(terms[v] for v in chosen)
            assert total * math.prod(base) == math.prod(full[v] for v in range(n) if not depth[v])


def test_rank_code_with_signed_residuals():
    """Exercise ties, lookahead and forced rank recovery in (7)."""
    a, checked = 2, 0
    modulus = 3**13
    inverse = pow(107, -1, modulus)
    for p in (3, 5, 6):
        target = 1+3**p
        for seq in itertools.combinations_with_replacement(range(8), 3):
            for labels in [(1, 2, 2), (2, 107, 107), (107, 1070, 2140)]:
                partial = (107*target - sum(u*3**q for u, q in zip(labels, seq)))*inverse
                bad = [i for i in range(3) if (labels[i]-107) % (3**a)]
                ranks = []
                for i, q in enumerate(seq):
                    if i in bad[::2] and (i == 2 or seq[i+1] >= q+a):
                        pos = [j for j in range(13) if ((partial % modulus)//3**j) % 3]
                        rank = sum(j < q for j in pos)
                        assert rank == sum(j < q for j in (0, p))
                        assert 0 <= pos[rank]-q < a
                        ranks.append(rank)
                        checked += 1
                    partial += inverse*labels[i]*3**q
                assert partial % modulus == target
                assert ranks == sorted(ranks)
    assert checked > 100


def test_ternary_merge_code():
    """Recover signed clusters with arbitrarily small nonzero child sums (GROUPS §3)."""
    from fractions import Fraction

    def power(k):
        return Fraction(3)**k

    def choices(b, c):
        # Normalize the *ratio* exactly, with no bound on its exponent.
        x = abs(b / c)
        j = 0
        while x > 1:
            j += 1
            x /= 3
        while x <= Fraction(1, 3):
            j -= 1
            x *= 3
        return [v for v in range(j-2, j+2) if Fraction(1, 3) <= abs(b / c) / power(v) <= 3]

    def encode_and_check(terms):
        coeffs, exps = zip(*terms)
        coeffs = tuple(map(Fraction, coeffs))
        # Each active item stores its true sum and leftmost leaf for the encoder.
        active = [(b * power(z), i, i) for i, (b, z) in enumerate(terms)]
        assert abs(sum(v for v, _, _ in active)) < Fraction(1, 8)
        while max(abs(v) for v, _, _ in active) >= Fraction(1, 2):
            active.sort(key=lambda t: -abs(t[0]))
            j = next(j for j in range(len(active)-1)
                     if abs(active[j][0]) <= 3*abs(active[j+1][0]))
            a, i1, t1 = active.pop(j)
            b, i2, t2 = active.pop(j)
            opts = choices(a / power(exps[i1]), b / power(exps[i2]))
            assert 1 <= len(opts) <= 3
            code = opts.index(exps[i2]-exps[i1])
            active.append((a+b, i1, (t1, t2, code)))

        def decode(t):
            if isinstance(t, int):
                return coeffs[t], {t: 0}
            a, left = decode(t[0])
            b, right = decode(t[1])
            shift = choices(a, b)[t[2]]
            return a + b*power(shift), {**left, **{i: z+shift for i, z in right.items()}}

        seen = set()
        for value, _, tree in active:
            b, rel = decode(tree)
            anchor = max(rel)  # need not be the leftmost leaf
            base = exps[anchor] - rel[anchor]
            assert b * power(base) == value
            assert all(base+z == exps[i] for i, z in rel.items())
            assert seen.isdisjoint(rel)
            seen.update(rel)
        assert len(seen) == len(terms)

    for p, q in itertools.combinations(range(6), 2):
        for i, j in itertools.product(range(-3, 5), repeat=2):
            x = Fraction(107, 11)
            y = Fraction(2, 5)
            residual = x*power(i)+y*power(j)-power(p)-power(q)+power(-5)
            encode_and_check([(residual, 0), (1, p), (1, q), (-x, i), (-y, j)])
    for size in (5, 80, 500):
        encode_and_check([(1, size), (-(1+power(-size)), size), (1, 0)])
        encode_and_check([(1, 0), (-1, 1), (2, 0), (1, -size)])


def test_finite_profiles_and_independent_columns():
    import io
    # Compare every output that fits into a small direct unpruned table.
    c = direct(5000)
    out = io.StringIO()
    load("profiles").profiles(c, csv.writer(out), seeds=(107,))
    got = list(csv.DictReader(io.StringIO(out.getvalue())))
    reference = list(csv.DictReader((EXP/"profiles.csv").read_text().splitlines()))
    assert got and got == reference[:len(got)]
    # Independently recorded h=1 counters, pooled over the r strata.
    family = Counter()
    for row in csv.DictReader((EXP/"family.csv").read_text().splitlines()):
        if row["min_gap"] == "1":
            family[row["L"], row["W"]] += int(row["first"])
    steps = set()
    for row in reference:
        a, h, L, W, before, after, count, same, exact, first = map(int, row.values())
        steps.add(h)
        assert before > after and a % 3 != 0
        assert count == 2**(W-1) and 0 <= exact <= same <= first <= count
        assert a*3**h * (3**L+(3**L-1)//2) <= 4_000_000_000
        if h == 1:
            assert first == family[str(L), str(W)]
    assert steps == set(range(1, 6))


def test_separated_singletons_with_fractional_shifts():
    """PATTERNS §2 allows negative powers and arbitrarily large integer shifts."""
    from fractions import Fraction

    g = 48
    for a in (2, 10, 35, 107, 3019):
        for p in (0, g, 2*g):
            modulus = 3**(p+1)
            target = a*sum(3**q for q in (0, g, 2*g))
            assert 3**p <= target % modulus <= Fraction(9, 4)*3**p
            # Even putting all 40 terms just below the window is too small.
            small = 40*a*Fraction(3)**(p-g//3-1)
            assert small + Fraction(1, 8) < target % modulus
        for j in (0, 3, 100):
            for J in range(j+g//4, j+g//2+1):
                assert (target*3**j) % 3**J == a*3**j


def test_logarithmic_savings_budget():
    """Pointwise (32) and the finite inequality (33) at all cutoffs through 500."""
    from fractions import Fraction

    c = direct(3002)
    assert 2**65 > 3**41
    for rho, limit in [(3, 944), (Fraction(306, 100), 888)]:
        assert (Fraction(53, 2)-(6+Fraction(41, 65))*rho)/7 < Fraction(limit, 1000)

    def savings(n, b):
        d = c[n]+b-c[b*n]
        gaps = [c[b*n]+i-c[b*n+i] for i in range(b)]
        e = d+Fraction(sum(gaps), b)
        assert e == b+Fraction(b-1, 2)+c[n]-Fraction(sum(c[b*n:b*n+b]), b)
        return d, gaps, e

    left = right = 0
    for n in range(1, 501):
        d, (_, g, _), _ = savings(n, 3)
        dd, (_, _, gg), _ = savings(2*n, 3)
        _, _, e = savings(n, 2)
        i = int(d > 0)
        assert d+g <= e + gg + dd-int(dd > 0)
        left += Fraction(7*i+5*(d-i)+3*g, n)
        right += e/n+sum(6*savings(j, 3)[2]/j for j in (2*n-1, 2*n))
        assert left <= right

"""Tests for alg7.py (run: python3 -m pytest -q test_alg7.py, or python3 test_alg7.py).

Reference implementations:
  * solve_brute -- Altman's Algorithm 7 literally (whole-polynomial Lemma 6.1
    bound, then every exponent tuple below 3^V n'): complete;
  * box         -- direct enumeration of all exponent tuples in [0, B]^d
    (independent of Lemma 6.1; complete only inside the box).
"""
import itertools
import os
import random

from ldp import parse_expr, parse_line, t_degree, t_eval, t_poly, t_lin, t_mul, t_const
from alg7 import (lemma61, lin_vbound, solve, solve_brute, split3, v3, enum_upto)

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(HERE, name)) as fh:
        return [parse_line(l.strip()) for l in fh if l.strip() and not l.startswith('k=')]


def box(t, C, n, B):
    a, nf = split3(n)
    d = t_degree(t)
    out = set()
    for e in itertools.product(range(B + 1), repeat=d):
        val = t_eval(t, iter([3 ** x for x in e]))
        b, m = split3(val)
        if m == nf:
            out.add((e, b - a))
    return out


def as_set(sols):
    return {(s['e'], s['j']) for s in sols}


def check_case(t, C, n, B):
    s = solve(t, C, n)
    r = solve_brute(t, C, n)
    assert s == r, (t, C, n, s, r)
    inbox = {x for x in as_set(s) if all(e <= B for e in x[0])}
    assert inbox == box(t, C, n, B), (t, C, n)
    for x in s:
        assert x['value'] == C + 3 * sum(x['e']) - 3 * x['j']
    return s


def random_tree(rng, depth=0, budget=None):
    """Random low-defect tree: constants, products, (T)x + c with c possibly
    divisible by 3, nested products inside lins."""
    if budget is None:
        budget = [rng.randint(0, 3)]
    if budget[0] == 0 or depth > 3 or rng.random() < 0.25:
        return t_const(rng.choice([1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 16, 27]))
    budget[0] -= 1
    t = t_lin(random_tree(rng, depth + 1, budget), rng.choice([1, 1, 2, 3, 4, 5, 6, 9, 18]))
    if budget[0] > 0 and rng.random() < 0.5:
        budget[0] -= 1
        t = t_mul(t, t_lin(random_tree(rng, depth + 1, budget), rng.choice([1, 2, 3, 6])))
    if rng.random() < 0.5:
        t = t_mul(t_const(rng.choice([2, 3, 4, 6, 9])), t)
    return t


def test_lemma61_small():
    # 2x + 1 at x = 1 gives 3 (v3 = 1); bound: digits(2) + digits(1) - 1 = 1
    assert lemma61([2, 1]) == 1
    # x + 2 at x = 1 -> 3, at x = 7 (not a power of 3) irrelevant
    assert lemma61([1, 2]) == 1
    assert lemma61([3]) == 1          # constant 3: v3 = 1 = digits3(3) - 1
    assert lemma61([1]) == 0


def test_lemma61_bound_holds_random():
    rng = random.Random(7)
    for _ in range(200):
        t = random_tree(rng)
        V = lemma61(t_poly(t)[0].values())
        d = t_degree(t)
        for e in itertools.product(range(4), repeat=d):
            assert v3(t_eval(t, iter([3 ** x for x in e]))) <= V
        if t[1]:
            sub, c = t[1][0]
            W = lin_vbound(sub, c, {})
            ds = t_degree(sub)
            for e in itertools.product(range(4), repeat=ds + 1):
                val = t_eval(sub, iter([3 ** x for x in e[:-1]])) * 3 ** e[-1] + c
                assert v3(val) <= W


def test_known_simple():
    t = parse_expr('(2)3^_+1')               # 2x + 1
    s = solve(t, 3, 1)
    assert as_set(s) == {((0,), 1)}          # 2*1 + 1 = 3 = 3^1 * 1
    s = solve(t, 3, 7)                       # 2*3 + 1 = 7
    assert as_set(s) == {((1,), 0)}
    s = solve(t, 3, 3 * 7)                   # 7 = 3^-1 * 21  (f-hat case)
    assert as_set(s) == {((1,), -1)} and s[0]['value'] == 3 + 3 + 3
    t = parse_expr('(2)3^_+3')               # 2x + 3, 3 | c
    s = solve(t, 5, 5)                       # 2*1+3 = 5; 2*3+3 = 9 no; 2*9+3=21 no
    assert as_set(s) == {((0,), 0)}
    s = solve(t, 5, 1)                       # 2*3+3 = 9 = 3^2
    assert as_set(s) == {((1,), 2)}


def test_S12_pairs_random_n():
    rng = random.Random(12345)
    pairs = load('S12.txt')
    ns = list(range(1, 200)) + [rng.randint(1, 5000) for _ in range(150)]
    nonempty = 0
    for n in ns:
        for t, C in pairs:
            s = check_case(t, C, n, 9)
            nonempty += bool(s)
    assert nonempty > 50


def test_random_trees_random_n():
    rng = random.Random(2024)
    nonempty = 0
    deg = {}
    for _ in range(2000):
        t = random_tree(rng)
        if t_degree(t) > 3:
            continue
        # pick n so that a solution exists half of the time
        if rng.random() < 0.5 and t_degree(t) > 0:
            e = [rng.randint(0, 3) for _ in range(t_degree(t))]
            n = t_eval(t, iter([3 ** x for x in e]))
            a, nf = split3(n)
            n = nf * 3 ** rng.randint(0, 2)
        else:
            n = rng.randint(1, 3000)
        B = 7 if t_degree(t) <= 2 else 5
        s = check_case(t, 0, n, B)
        nonempty += bool(s)
        deg[t_degree(t)] = deg.get(t_degree(t), 0) + 1
    assert nonempty > 400 and deg.get(3, 0) > 50 and deg.get(2, 0) > 100, (nonempty, deg)


def test_S34_sample_pairs():
    pairs = load('covering_S34.txt')   # committed canonical S_34 (T0020 item 3)
    rng = random.Random(34)
    sample = rng.sample(pairs, 150)
    for n in [1787, 3643, 10929, 48249, 5, 7, 1]:
        for t, C in sample:
            assert solve(t, C, n) == solve_brute(t, C, n)


NESTED = ['(((2)3^_+1)((3)3^_+1))3^_+1',
          '2((((2)3^_+1)((2)3^_+3))3^_+6)',
          '((((2)3^_+1)((4)3^_+1))3^_+3)((2)3^_+1)',
          '(3((1)3^_+2)((2)3^_+1)((1)3^_+1))3^_+9',
          '(8((4)3^_+1)((6)3^_+1))3^_+1']


def test_nested_products():
    rng = random.Random(99)
    for s in NESTED:
        t = parse_expr(s)
        d = t_degree(t)
        ns = list(range(1, 60))
        for _ in range(60):
            e = [rng.randint(0, 3) for _ in range(d)]
            n = t_eval(t, iter([3 ** x for x in e]))
            ns.append(split3(n)[1] * 3 ** rng.randint(0, 2))
        hit = 0
        for n in ns:
            hit += bool(check_case(t, 7, n, 6 if d <= 3 else 4))
        assert hit >= 60


def test_S40_sample_pairs():
    if not os.path.exists(os.path.join(HERE, 'S40.txt')):
        return
    pairs = load('S40.txt')
    rng = random.Random(40)
    sample = rng.sample(pairs, 150) + [p for p in pairs if t_degree(p[0]) == 4][:20]
    for n in [249779, 1787, 5, 1]:
        for t, C in sample:
            assert solve(t, C, n) == solve_brute(t, C, n)


def test_shift_by_three():
    # solutions for 3n are those for n with j - 1 (value + 3)
    pairs = load('S12.txt')
    for n in [7, 13, 25, 52, 64, 100]:
        for t, C in pairs:
            a = solve(t, C, n)
            b = solve(t, C, 3 * n)
            assert {(x['e'], x['j'] - 1, x['value'] + 3) for x in a} == \
                   {(x['e'], x['j'], x['value']) for x in b}


def test_enum_upto_complete():
    t = parse_expr('((2)3^_+1)((3)3^_+2)')
    X = 10 ** 6
    got = {e for _, e in enum_upto(t, X)}
    want = {e for e in itertools.product(range(15), repeat=2)
            if t_eval(t, iter([3 ** x for x in e])) <= X}
    assert got == want


if __name__ == '__main__':
    import sys
    fns = [v for k, v in sorted(globals().items()) if k.startswith('test_')]
    for f in fns:
        f()
        print('ok', f.__name__)
    print('all %d tests passed' % len(fns))

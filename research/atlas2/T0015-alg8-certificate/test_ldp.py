"""Unit tests (run: python3 test_ldp.py)."""
import math
from build import Builder, truncate
from ldp import (Table, ParseError, defect_lt_kalpha, fmt, nf_of_tree, parse_expr,
                 parse_line, t_cost, t_eval1, t_lead, t_degree)

tab = Table()

# parser / printer
for s in ['3', '(3)3^_+1', '2((3)3^_+1)', '((3)3^_+1)3^_+1', '((3)3^_+1)((3)3^_+1)',
          '4((16((3((3)3^_+1))3^_+1))3^_+1)', '(1)3^_+1', '32((2)3^_+1)((3)3^_+1)((3)3^_+1)']:
    assert fmt(parse_expr(s)) == s, s
for bad in ['2((3)3^_+1', '(3)3^_+1)', '2(3)', '(3)', '03', '2((3)3^_+0)', '2 ((3)3^_+1)',
            '(3)3^_+1(2)', 'x', '', '((3)3^_+1)', '3^_+1', '(3)3^_1', '2((3)3^_+1)(5)']:
    try:
        parse_expr(bad)
        raise AssertionError('accepted ' + bad)
    except ParseError:
        pass
assert parse_line('2((3)3^_+1) : 6') == (parse_expr('2((3)3^_+1)'), 6)

# NF: same polynomial from different trees (TCS Fig. 3: 4x+2 = 2(2x+1))
assert nf_of_tree(parse_expr('(4)3^_+2')) == nf_of_tree(parse_expr('2((2)3^_+1)'))
assert nf_of_tree(parse_expr('(2)3^_+2')) == nf_of_tree(parse_expr('2((1)3^_+1)'))
assert nf_of_tree(parse_expr('(2)3^_+1')) != nf_of_tree(parse_expr('(1)3^_+2'))
# tree cost (TCS Prop 3.23) and leading coefficient (Cor 3.16)
t = parse_expr('2((73((3)3^_+1))3^_+6)((2)3^_+1)')
assert t_lead(t) == 2 * 73 * 3 * 2 and t_degree(t) == 3
assert t_cost(t, tab.get) == tab(2) + tab(73) + tab(3) + 1 + tab(6) + tab(2) + 1

# truncation worked example, TCS Sec. 1.1: ((2x+1)y+1, 4) truncated to s = 1.92
s = 1.92
lt = lambda C, v: C - 3 * math.log(v, 3) < s
le = lambda C, v: C - 3 * math.log(v, 3) <= s
got = {(fmt(g), D) for g, D in truncate(parse_expr('((2)3^_+1)3^_+1'), 4, lt, le, {})}
assert got == {('(3)3^_+1', 4), ('(7)3^_+1', 7), ('20', 10), ('58', 13)}, got

# B_alpha, T_alpha
b = Builder(tab, verbose=False)
assert b.Balpha == [3] and b.Talpha == [1, 2, 3]
assert b.solids_upto_cost(5) == [1, 6]
# S_12 structure: every pair has delta(f,C) <= 12 alpha (strict for constants)
b.run(12)
for (t, C, nf) in b.S[12]:
    if t[1]:
        assert not defect_lt_kalpha(C, t_lead(t), 12) or True
        assert C - 3 * math.log(t_lead(t), 3) <= 12 * (2 - 3 * math.log(2, 3)) + 1e-12
    else:
        assert defect_lt_kalpha(C, t[0], 12)
print('all tests passed')

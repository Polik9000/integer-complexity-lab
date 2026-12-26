import sys
from ldp import *
tab = Table()
cx = tab.get
text = open(sys.argv[1]).read()
layers, other = parse_layers(text)
print('layers', len(layers), 'pairs', sum(map(len, layers.values())), 'other lines', other)
n = 0; same_str = 0; bad_cost = []; nfs = {}
lines = [l for l in text.splitlines() if ' : ' in l and not l.startswith('2^')]
for l in lines:
    t, C = parse_line(l)
    s = fmt(t)
    assert parse_expr(s) == t, (l, s)
    same_str += (s == l.split(' : ')[0])
    tc = t_cost(t, cx)
    if tc != C: bad_cost.append((l, tc))
    nf = nf_of_tree(t)
    nfs.setdefault(nf, []).append(l)
    n += 1
print('parsed', n, 'identical strings', same_str, 'cost mismatches', len(bad_cost), bad_cost[:5])
dup = [v for v in nfs.values() if len(v) > 1]
print('distinct NFs', len(nfs), 'NF collisions', len(dup), dup[:5])
# strictness
for bad in ['2((3)3^_+1', '(3)3^_+1)', '2(3)', '(3)', '03', '2((3)3^_+0)', '2 ((3)3^_+1)', '(3)3^_+1(2)', 'x', '']:
    try:
        parse_expr(bad); print('ACCEPTED (bad):', repr(bad))
    except ParseError as e:
        pass
print('strictness tests done')

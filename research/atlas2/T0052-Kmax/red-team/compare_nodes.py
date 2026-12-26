"""T0052 red team: exact comparison of the candidate node sets of negshare.py (original, run unmodified on disk; its local
list `nodes` is captured by an in-memory patch of one line) and my_negshare.py (dump file).
Usage: python3 compare_nodes.py <cost.bin> lo hi <my_dump_file>
"""
import sys, io, contextlib, os

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, '..', 'negshare.py')).read()
anchor = '    print(f"heads {lo} <= H < {hi}'
assert src.count(anchor) == 1
src = src.replace(anchor, "    globals()['NODES'] = nodes\n" + anchor)
path, lo, hi, mine = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
g = {'__name__': 'negshare_patched'}
exec(compile(src, 'negshare.py', 'exec'), g)
sys.argv = ['negshare.py', path, lo, hi]
with contextlib.redirect_stdout(io.StringIO()):
    g['main']()
orig = set((x[0], x[1], x[2], x[3], x[6], x[7]) for x in g['NODES'])
my = set()
for line in open(mine):
    H, K, c, W, sd, st = line.split()
    my.add((int(H), int(K), int(c), int(W), sd == 'True', st == 'True'))
print(f"heads {lo}..{hi}: original {len(orig)} nodes, mine {len(my)} nodes, "
      f"only original {len(orig - my)}, only mine {len(my - orig)}, identical: {orig == my}")
for x in sorted(orig ^ my)[:20]:
    print('  diff', x, 'orig' if x in orig else 'mine')

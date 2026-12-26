"""Convert an ubsearch.py result string into a strict expression over {1,+,*,(,)}.
Grammar of ubsearch strings: E := NUM | '3*(' E ')' | D '*(' E ')' | '[' V ']*(' E ')' | X '+(' E ')'."""
import os, sys, mmap
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, ROOT)
from algorithms.exact_table import optimal_expression
_f = open(os.environ.get('ICL_COST_BIN', 'cost.bin'), 'rb'); TAB = mmap.mmap(_f.fileno(), 0, access=mmap.ACCESS_READ)
class _C:
    def __getitem__(self, n): return TAB[n]
CT = _C()
sys.setrecursionlimit(100000)
def opt(n): return optimal_expression(n, CT)
def pow3(e): return '*'.join(['(1+1+1)'] * e) if e > 0 else '1'
def special(v):
    for y in range(1, 80):
        p = 3**y
        if v == p + 1: return f'({pow3(y)}+1)'
        if v == p + 2: return f'({pow3(y)}+1+1)'
        if v == 2 * p + 1: return f'((1+1)*{pow3(y)}+1)'
        if v == 4 * p + 1: return f'((1+1)*(1+1)*{pow3(y)}+1)'
    raise ValueError(v)
def conv(s):
    i = 0
    def E():
        nonlocal i
        if s.startswith('3*(', i):
            i += 3; e = E(); assert s[i] == ')'; i += 1; return f'(1+1+1)*({e})'
        if s[i] == '[':
            j = s.index(']', i); v = int(s[i + 1:j]); i = j + 1
            assert s.startswith('*(', i); i += 2; e = E(); assert s[i] == ')'; i += 1
            return f'{special(v)}*({e})'
        j = i
        while j < len(s) and s[j].isdigit(): j += 1
        n = int(s[i:j]); i = j
        if i < len(s) and s.startswith('*(', i):
            i += 2; e = E(); assert s[i] == ')'; i += 1; return f'({opt(n)})*({e})'
        if i < len(s) and s.startswith('+(', i):
            i += 2; e = E(); assert s[i] == ')'; i += 1; return f'{opt(n)}+({e})'
        return f'({opt(n)})'
    out = E(); assert i == len(s), (i, len(s))
    return out

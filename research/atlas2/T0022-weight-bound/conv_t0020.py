"""Convert the T0020 covering text format (e.g. '((512*((2)x+1)*((8)x+1))x+1) : C') into Altman's format used by T0015.
Grammar: E := P | P 'x+' N;  P := F ('*' F)*;  F := N | '(' E ')'.  'P x + N' means P*x + N."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T0015-alg8-certificate'))
from ldp import t_const, t_mul, t_lin, fmt
def parse(s):
    toks = re.findall(r'\d+|x\+|[()*]', s); i = 0
    assert ''.join(toks) == s.replace(' ', ''), 'unrecognised characters in %r' % s
    def E():
        nonlocal i
        p = P()
        if i < len(toks) and toks[i] == 'x+':
            i += 1; c = int(toks[i]); i += 1
            return t_lin(p, c)
        return p
    def P():
        nonlocal i
        t = F()
        while i < len(toks) and toks[i] == '*':
            i += 1; t = t_mul(t, F())
        return t
    def F():
        nonlocal i
        if toks[i] == '(':
            i += 1; t = E(); assert toks[i] == ')'; i += 1; return t
        n = int(toks[i]); i += 1; return t_const(n)
    t = E(); assert i == len(toks), s
    return t
if __name__ == '__main__':
    for line in open(sys.argv[1]):
        if ' : ' not in line: continue
        e, c = line.rsplit(' : ', 1)
        print(fmt(parse(e.strip())), ':', c.strip())

"""Own branch-and-bound for sup log2 s - delta over a covering in T0020 text format (or Altman format with --altman).
Per pair: crude bound log2 W(f) - delta_fC(0); if above target, region bounds for E = 1,2,4,6,8,10 (min over E taken,
each is a valid upper bound for the pair)."""
import sys, re, math
from multiprocessing import Pool
sys.path.insert(0, 'scratch/redteam/J/code')
from myweight import parse as parse_altman, s3, pair_bound, E2

TOK = re.compile(r'\d+|x\+|[()*]')
def parse_t20(line):
    e, c = line.rsplit(' : ', 1)
    toks = TOK.findall(e); i = 0; nv = [0]
    assert ''.join(toks) == e.replace(' ', ''), e
    def E():
        nonlocal i
        p = P()
        if i < len(toks) and toks[i] == 'x+':
            i += 1; cst = int(toks[i]); i += 1
            v = nv[0]; nv[0] += 1
            q = {}
            for m, co in p.items(): q[m | {v}] = q.get(m | {v}, 0) + co
            q[frozenset()] = q.get(frozenset(), 0) + cst
            return q
        return p
    def P():
        nonlocal i
        t = F()
        while i < len(toks) and toks[i] == '*':
            i += 1; u = F()
            r = {}
            for a, ca in t.items():
                for b, cb in u.items():
                    assert not (a & b); r[a | b] = r.get(a | b, 0) + ca * cb
            t = r
        return t
    def F():
        nonlocal i
        if toks[i] == '(':
            i += 1; t = E(); assert toks[i] == ')'; i += 1; return t
        n = int(toks[i]); i += 1; return {frozenset(): n}
    p = E(); assert i == len(toks), e
    return p, int(c), nv[0]

ALT = '--altman' in sys.argv
import os
TARGET = float(os.environ.get('TARGET','2.40'))
ES = tuple(int(x) for x in os.environ.get('ES','1,2,4,6,8,10').split(','))
def work(line):
    p, C, r = (parse_altman if ALT else parse_t20)(line)
    W = sum(s3(c) for c in p.values())
    f1 = sum(p.values())
    crude = math.log2(W) - (C - 3 * math.log(f1, 3))
    best = crude; usedE = -1; arg = None
    if crude > TARGET:
        for E in ES:
            if (E + 2) ** r > 3000: break
            b, a = pair_bound(p, C, r, E, 1e9, filt=False)
            if b < best: best, usedE, arg = b, E, a
            if best <= TARGET: break
    return best, crude, usedE, r, line, arg

if __name__ == '__main__':
    lines = [l.strip() for l in open(sys.argv[1]) if ' : ' in l]
    with Pool(4) as pool:
        res = pool.map(work, lines, chunksize=2000)
    res.sort(reverse=True)
    from collections import Counter
    print('pairs', len(res), 'degrees', sorted(Counter(x[3] for x in res).items()))
    print('max crude', max(x[1] for x in res), 'pairs with crude >', TARGET, sum(1 for x in res if x[1] > TARGET))
    for x in res[:12]: print('%.6f crude %.4f E %d deg %d %s %s' % x)

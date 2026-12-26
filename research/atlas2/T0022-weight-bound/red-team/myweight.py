"""Independent recomputation of sup log2 s(n) - delta(n) bound over a covering file.
Own parser (Altman text format), polynomial as dict frozenset(vars)->coef."""
import sys, math, itertools
from fractions import Fraction

LOG3_2 = math.log(2, 3)
E2 = 2 - 3 * LOG3_2  # delta(2)

class PErr(Exception): pass

class Parser:
    def __init__(self, s):
        self.s = s; self.i = 0; self.nv = 0
    def peek(self):
        return self.s[self.i] if self.i < len(self.s) else ''
    def num(self):
        j = self.i
        while self.peek().isdigit(): self.i += 1
        if j == self.i: raise PErr('int expected at %d: %s' % (j, self.s))
        return int(self.s[j:self.i])
    def expr(self):
        # product of atoms by juxtaposition
        p = self.atom()
        while self.peek() in '(0123456789' and self.peek() != '':
            p = pmul(p, self.atom())
        return p
    def atom(self):
        if self.peek().isdigit():
            return {frozenset(): self.num()}
        if self.peek() != '(':
            raise PErr('bad char %r at %d: %s' % (self.peek(), self.i, self.s))
        self.i += 1
        p = self.expr()
        if self.peek() != ')': raise PErr(') expected at %d: %s' % (self.i, self.s))
        self.i += 1
        if self.s.startswith('3^_+', self.i):
            self.i += 4
            c = self.num()
            v = self.nv; self.nv += 1
            q = {}
            for mon, co in p.items():
                q[mon | {v}] = q.get(mon | {v}, 0) + co
            q[frozenset()] = q.get(frozenset(), 0) + c
            return q
        return p

def pmul(a, b):
    r = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            assert not (ma & mb)
            m = ma | mb
            r[m] = r.get(m, 0) + ca * cb
    return r

def parse(line):
    e, c = line.rsplit(' : ', 1)
    P = Parser(e.strip())
    p = P.expr()
    if P.i != len(P.s): raise PErr('trailing: ' + e)
    return p, int(c), P.nv

def s3(n):
    t = 0
    while n:
        n, d = divmod(n, 3); t += d
    return t

def evalp(p, vals):  # vals: dict var -> integer value (already 3^e)
    tot = 0
    for m, c in p.items():
        t = c
        for v in m: t *= vals[v]
        tot += t
    return tot

def delta_fc(p, C, e):
    v = evalp(p, {i: 3 ** x for i, x in e.items()})
    return C + 3 * sum(e.values()) - 3 * math.log(v, 3), v

def pair_bound(p, C, r, E, thr, filt=True):
    best = (-1e9, None)
    choices = list(range(E + 1)) + ['L']
    for assign in itertools.product(choices, repeat=r):
        small = {i: a for i, a in enumerate(assign) if a != 'L'}
        large = [i for i, a in enumerate(assign) if a == 'L']
        if not large:
            d, v = delta_fc(p, C, small)
            if filt and d >= thr: continue
            b = math.log2(s3(v)) - d
        else:
            e1 = dict(small); e1.update({i: E + 1 for i in large})
            d, _ = delta_fc(p, C, e1)
            if filt and d >= thr: continue
            PS = {}
            Ls = set(large)
            for m, c in p.items():
                S = frozenset(m & Ls)
                t = c
                for v in m - Ls: t *= 3 ** small[v]
                PS[S] = PS.get(S, 0) + t
            ssum = sum(s3(x) for x in PS.values())
            b = math.log2(ssum) - d
        if b > best[0]: best = (b, assign)
    return best

if __name__ == '__main__':
    path = sys.argv[1]; K = int(sys.argv[2]); E = int(sys.argv[3])
    filt = (len(sys.argv) < 5 or sys.argv[4] != 'nofilt')
    thr = K * E2
    res = []
    maxr = 0
    for line in open(path):
        line = line.strip()
        if not line: continue
        p, C, r = parse(line)
        maxr = max(maxr, r)
        b, a = pair_bound(p, C, r, E, thr, filt)
        res.append((b, line, a))
    res.sort(reverse=True)
    print('pairs', len(res), 'maxdeg', maxr, 'K', K, 'E', E, 'filt', filt)
    for b, l, a in res[:8]:
        print('%.6f' % b, l, a)

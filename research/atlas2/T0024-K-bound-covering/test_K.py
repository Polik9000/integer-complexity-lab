"""Consistency check of cover_K: every efficient representation N = f(3^e) <= X of a leader by a pair of S_34
(ldp.eff_reps with the exact table) satisfies nu3(N) <= 2 delta(N) - 2 whenever nu3(N) >= 1 and N != 3, where
delta(N) = C(N) - 3 log3 N.  (cover_K claims this for every region; here it is checked point by point.)"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T0015-alg8-certificate'))
from ldp import parse_line, eff_reps, Table
from cover_K import v3, TAB
tab = Table()
class T:
    def has(self, n): return 1 <= n < len(TAB)
    def __call__(self, n): return TAB[n]
pairs = [parse_line(l.strip()) for l in open('../T0015-alg8-certificate/covering_S34.txt') if ' : ' in l]
X = 10**7; pts = viol = 0; worst = 9
for t, C in pairs:
    for N, vals in eff_reps(t, C, X, T()):
        nu = v3(N)
        if nu == 0 or N == 3: continue
        if not TAB[N] < TAB[N // 3] + 3: continue        # leaders only
        pts += 1
        d = TAB[N] - 3 * math.log(N) / math.log(3)
        sl = 2 * d - 2 - nu; worst = min(worst, sl)
        if sl < -1e-9: viol += 1; print('VIOLATION', N, nu, d)
print('efficient leader points with nu3 >= 1 (N <= 1e7):', pts, 'violations:', viol, 'min slack', round(worst, 4))

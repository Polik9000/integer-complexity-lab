"""T0059 test of build_cover.py against the exact table: every leader N <= X with delta(N) < k alpha must be efficiently
3-represented (Altman 2015 Def. 4.6: N = f(3^e), ||N|| = C + 3 sum e) by some pair of the covering file.  Altman's
Thm 4.10 guarantees this, so a miss would show an error in the construction.  n = 1 is included (it is a leader with
delta = 1 < k alpha and must be covered by (1, 1) from T_alpha).  The test is weak for T_alpha, for B element 244 and for
the level-4 solid b = 6 (dropping them loses no leader <= 4e8; T0059 red team), so those rest on code review and on the
unit tests in tests/test_t0059_cover_sets.py.  Usage:
python3 cover_check.py COVER.txt K P Q COST.BIN X"""
import math, mmap, os, sys, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'T0015-alg8-certificate'))
from ldp import parse_line
from bound import expand, renumber
path, k, P, Q, cb, X = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], int(sys.argv[6])
fh = open(cb, 'rb'); T = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
def dlt(C, n):                       # exact: C - 3 log_3 n < k P / Q
    e = Q * C - k * P
    return e < 0 or 3 ** e < n ** (3 * Q)
rep = bytearray(X + 1)
for line in open(path):
    if ' : ' not in line: continue
    t, C = parse_line(line.strip())
    pl, d = renumber(*expand(t))
    def rec(i, pw):
        if i == d:
            v = sum(c * 3 ** sum(pw[j] for j in range(d) if (m >> j) & 1) for m, c in pl.items())
            if v <= X and T[v] == C + 3 * sum(pw): rep[v] = 1
            return
        e = 0
        while True:
            pw2 = pw + [e]
            lo = sum(c * 3 ** sum(pw2[j] for j in range(i + 1) if (m >> j) & 1) for m, c in pl.items())
            if lo > X: break
            rec(i + 1, pw2); e += 1
    rec(0, [])
miss = [n for n in range(1, X + 1) if (n % 3 or T[n] < T[n // 3] + 3) and dlt(T[n], n) and not rep[n]]
nlead = sum(1 for n in range(1, X + 1) if (n % 3 or T[n] < T[n // 3] + 3) and dlt(T[n], n))
print('k=%d alpha=%d/%d X=%d: leaders with delta < k alpha: %d, not efficiently represented: %d %s' % (k, P, Q, X, nlead, len(miss), miss[:10]))

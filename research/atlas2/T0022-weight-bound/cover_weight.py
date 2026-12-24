"""T0022: bound log2 s(n) - delta(n) for ALL n with delta(n) < K*delta(2), via a covering S_K of leaders (T0015).
Every n with delta(n) < K delta(2) is 3^j m with m a leader of the same defect; m = 3^i f(3^{e_1},...) efficiently for some
(f, C) in S_K, so s(n) = s(m) <= W(f) := sum of ternary digit sums of the coefficients of f (subadditivity of s), and
delta(n) = delta_{f,C}(e) >= delta_{f,C}(0) = C - 3 log3 f(1,...,1) (TCS 2016 Prop. 2.14: delta_{f,C} increases in each
variable).  Hence log2 s(n) - delta(n) <= max over S_K of [log2 W(f) - C + 3 log3 f(1,...,1)].
Usage: python3 cover_weight.py covering.txt   (Altman text format, as covering_S34.txt)"""
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T0015-alg8-certificate'))
from ldp import parse_line, t_poly, t_eval1, fmt
def s3(n):
    s = 0
    while n: s += n % 3; n //= 3
    return s
def scan(pairs):
    best = None; rows = []
    for t, C in pairs:
        poly, nv = t_poly(t)
        W = sum(s3(v) for v in poly.values())
        f1 = t_eval1(t)
        val = math.log2(W) - (C - 3 * math.log(f1, 3))
        rows.append((val, fmt(t), C, W, f1, nv))
    rows.sort(reverse=True)
    return rows
if __name__ == '__main__':
    pairs = [parse_line(l.strip()) for l in open(sys.argv[1]) if l.strip() and ' : ' in l]
    rows = scan(pairs)
    print('pairs', len(pairs), 'max log2 W - delta_fC(0) =', round(rows[0][0], 4))
    for r in rows[:10]: print(round(r[0], 4), r[1], ':', r[2], 'W', r[3], 'f(1)', r[4], 'deg', r[5])

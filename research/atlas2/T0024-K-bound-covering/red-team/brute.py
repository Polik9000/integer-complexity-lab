"""Independent point-by-point check over a covering file, up to X (default NT ~ 4e9):
every efficient representation N = f(3^e) <= X of a leader with nu3(N) >= 1, N != 3 must satisfy
nu3(N) <= 2 delta(N) - 2 (checked EXACTLY: 3^(2C(N)-2-nu) >= N^6).  Own enumeration (no ldp.eff_reps)."""
import sys, os, mmap
sys.path.insert(0, 'research-loop/research/atlas2/T0015-alg8-certificate')
from ldp import parse_line, t_eval, t_degree, fmt
f = open(os.environ['ICL_COST_BIN'], 'rb'); TAB = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); NT = len(TAB) - 1
X = int(sys.argv[2]) if len(sys.argv) > 2 else NT
def v3(n):
    v = 0
    while n % 3 == 0: n //= 3; v += 1
    return v
pairs = [parse_line(l.strip()) for l in open(sys.argv[1]) if ' : ' in l]
pts = viol = eff = 0; minsl = None
for t, C in pairs:
    r = t_degree(t)
    e = [0] * r
    def rec(i):
        global pts, viol, eff, minsl
        if i == r:
            N = t_eval(t, iter([3 ** k for k in e]))
            if N > X: return
            cp = C + 3 * sum(e)
            if TAB[N] > cp: print('INVALID PAIR VALUE', fmt(t), C, e, N)
            if TAB[N] != cp: return
            eff += 1
            nu = v3(N)
            if nu == 0 or N == 3: return
            if not TAB[N] < TAB[N // 3] + 3: return
            pts += 1
            k = 2 * TAB[N] - 2 - nu
            ok = k >= 0 and 3 ** k >= N ** 6
            if not ok: viol += 1; print('VIOLATION', fmt(t), C, e, N, nu)
            return
        k = 0
        while True:
            e[i] = k
            for j in range(i + 1, r): e[j] = 0
            if t_eval(t, iter([3 ** q for q in e])) > X: break
            rec(i + 1)
            k += 1
        e[i] = 0
    rec(0)
print('efficient reps', eff, 'efficient leaders nu>=1 (N<=%d):' % X, pts, 'violations', viol)

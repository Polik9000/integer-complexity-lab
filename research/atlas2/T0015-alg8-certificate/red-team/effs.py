import sys
sys.path.insert(0, 'research-loop/research/atlas2/T0015-alg8-certificate')
from cov import expand

def make(tab, X):
    def leader(n):
        return n % 3 or tab(n) < tab(n // 3) + 3
    def lt_kalpha(c, n, k):
        return 3 ** c * 2 ** (3 * k) < n ** 3 * 3 ** (2 * k)
    def effs(t, C, k):
        poly, nv = expand(t)
        items = list(poly.items())
        out = set()
        def val(e):
            s = 0
            for m, v in items:
                for i in range(nv):
                    if m >> i & 1:
                        v *= 3 ** e[i]
                s += v
            return s
        def rec(i, e):
            if i == nv:
                N = val(e)
                if N < X and tab(N) == C + 3 * sum(e) and leader(N) and lt_kalpha(tab(N), N, k):
                    out.add(N)
                return
            m = 0
            while True:
                if val(e + [m] + [0] * (nv - i - 1)) >= X:
                    break
                rec(i + 1, e + [m])
                m += 1
        rec(0, [])
        return out
    return effs

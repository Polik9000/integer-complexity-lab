# Independent reimplementation (phase 1): basic sets B_alpha, T_alpha, solid numbers.
import numpy as np, math, os, sys
from fractions import Fraction
TAB = os.environ['ICL_COST_BIN']        # cost.bin of EXP-0011 (exact table, n <= 4e8)
cost = np.memmap(TAB, dtype=np.uint8, mode='r')
NMAX = len(cost) - 1
ALPHA = Fraction(99, 100)
L3 = math.log(3)

def cx(n):
    assert 1 <= n <= NMAX
    return int(cost[n])

def delta(n):
    return cx(n) - 3 * math.log(n) / L3

def leaders_below(alpha, limit):
    """scan all n<=limit: leaders with delta < alpha (float with margin check)"""
    out = []
    CH = 10_000_000
    a = float(alpha)
    for lo in range(1, limit + 1, CH):
        hi = min(limit, lo + CH - 1)
        n = np.arange(lo, hi + 1, dtype=np.int64)
        c = np.asarray(cost[lo:hi + 1], dtype=np.float64)
        d = c - 3 * np.log(n.astype(np.float64)) / L3
        cand = np.nonzero(d < a + 1e-6)[0]
        for i in cand:
            m = lo + int(i)
            dm = cx(m) - 3 * math.log(m) / L3
            # leader test
            if m % 3 == 0 and not (cx(m) < 3 + cx(m // 3)):
                continue
            out.append((m, dm))
    return out

def is_solid(b):
    cb = cx(b)
    for a in range(1, b // 2 + 1):
        if cx(a) + cx(b - a) == cb:
            return False
    return True

def is_m_irreducible(n):
    cn = cx(n)
    a = 2
    while a * a <= n:
        if n % a == 0 and cx(a) + cx(n // a) == cn:
            return False
        a += 1
    return True

def T_set(alpha):
    # 1/(n-1) > 3^((1-alpha)/3) - 1
    thr = 3 ** ((1 - float(alpha)) / 3) - 1
    T = [1]
    n = 2
    while True:
        if not (1 / (n - 1) > thr):
            # monotone: once fails, fails forever
            break
        if is_m_irreducible(n):
            ok = True
            for b in range(2, n // 2 + 1):
                if is_solid(b) and cx(n) == cx(n - b) + cx(b):
                    ok = False
                    break
            if ok:
                T.append(n)
        n += 1
    return T, n

if __name__ == '__main__':
    # sanity: first terms of A005245
    print([cx(i) for i in range(1, 25)])
    import time
    t = time.time()
    lim = int(sys.argv[1]) if len(sys.argv) > 1 else NMAX
    B = leaders_below(ALPHA, lim)
    print('scan limit', lim, 'time', time.time() - t)
    for m, d in sorted(B):
        print(m, cx(m), '%.12f' % d)
    print('|B| =', len(B))
    T, nstop = T_set(ALPHA)
    print('T stops at n =', nstop, 'thr', 3 ** ((1 - 0.99) / 3) - 1)
    print('|T| =', len(T), T)
    sol = [b for b in range(1, 60) if is_solid(b)]
    print('solid <60:', sol, [cx(b) for b in sol])

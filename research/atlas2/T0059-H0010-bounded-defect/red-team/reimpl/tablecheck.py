# Empirical check on the exact table (n <= 4e8): max of log2 s(n) - delta(n) over delta(n) < 1.98, 2.97, 3.96, and overall
import numpy as np, math, os, time
cost = np.memmap(os.environ['ICL_COST_BIN'], dtype=np.uint8, mode='r')
NMAX = len(cost) - 1
L3 = math.log(3)
caps = [1.98, 2.97, 3.96, 1e9]
best = {c: (-1e9, None) for c in caps}
CH = 5_000_000
t = time.time()
for lo in range(1, NMAX + 1, CH):
    hi = min(NMAX, lo + CH - 1)
    n = np.arange(lo, hi + 1, dtype=np.int64)
    m = n.copy(); s = np.zeros_like(n)
    while m.any():
        s += m % 3; m //= 3
    d = cost[lo:hi + 1].astype(np.float64) - 3 * np.log(n.astype(np.float64)) / L3
    v = np.log2(s.astype(np.float64)) - d
    for c in caps:
        mask = d < c
        if mask.any():
            i = np.argmax(np.where(mask, v, -1e9))
            if v[i] > best[c][0]:
                best[c] = (float(v[i]), lo + int(i), float(d[i]))
print('time %.1f' % (time.time() - t))
for c in caps:
    print('cap', c, 'max value %.12f at n=%d delta=%.9f' % best[c])

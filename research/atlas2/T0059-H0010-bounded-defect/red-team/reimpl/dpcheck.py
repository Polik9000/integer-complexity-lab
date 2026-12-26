import numpy as np, time
from basics import cost
M = 140000
c = np.zeros(M + 1, dtype=np.int32); c[1] = 1
t = time.time()
for n in range(2, M + 1):
    best = n
    h = n // 2
    best = min(best, int((c[1:h + 1] + c[n - 1:n - h - 1:-1]).min()))
    d = 2
    while d * d <= n:
        if n % d == 0:
            best = min(best, int(c[d] + c[n // d]))
        d += 1
    c[n] = best
print('dp time', time.time() - t)
diff = np.nonzero(c[1:] != np.asarray(cost[1:M + 1], dtype=np.int32))[0]
print('mismatches up to', M, ':', len(diff))

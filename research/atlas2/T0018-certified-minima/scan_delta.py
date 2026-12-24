"""Observed Delta_obs(n) = C(n) - min_j L_j(n) (j up to the table horizon) for n < X.
Writes delta_obs_<X>.npy (uint8) and prints the first n with Delta_obs >= d."""
import os, sys, time
import numpy as np
X = int(float(sys.argv[1]))
t0 = time.time()
tab = np.memmap(os.environ['ICL_COST_BIN'], dtype=np.uint8, mode='r')
N = tab.shape[0]
n = np.arange(X, dtype=np.int64)
C = np.array(tab[:X], dtype=np.int16)
best = C.copy()
j, p = 1, 3
while p < N:
    m = n * p
    ok = (m < N) & (n >= 1)
    idx = np.nonzero(ok)[0]
    if idx.size == 0:
        break
    L = np.array(tab[m[idx]], dtype=np.int16) - 3 * j
    best[idx] = np.minimum(best[idx], L)
    j += 1
    p *= 3
D = (C - best).astype(np.uint8)
D[0] = 0
np.save('delta_obs_%d.npy' % X, D)
for d in range(1, 8):
    w = np.nonzero(D >= d)[0]
    print('Delta_obs >= %d: first n = %s, count below X = %d' % (d, w[0] if w.size else None, w.size))
print('time %.1fs' % (time.time() - t0))

# Exact C(n) table via fixed-point sweeps (products + sums with small addend x<=A).
# Rigor: after convergence, check A >= max 2*3^(delta_up(n)/3) (Lemma 2.1 bound on smaller addend).
import numpy as np, sys, math, time
N = int(sys.argv[1]); out = sys.argv[2]
A = int(sys.argv[3]) if len(sys.argv)>3 else 40
C = np.full(N+1, 127, dtype=np.int16)
C[1] = 1
# initial upper bound: binary method
for n in range(2, 4): C[n] = n
lo=3
while lo<=N:
    hi=min(3*lo, N+1)
    idx=np.arange(lo,hi)
    C[lo:hi]=C[idx//3]+3+(idx%3)
    lo*=3
t=time.time()
sweep=0
while True:
    sweep+=1
    old = C.copy()
    for x in range(1, A+1):
        # n = x + y, y >= x
        seg = C[x] + C[x:N+1-x]
        np.minimum(C[2*x:N+1], seg, out=C[2*x:N+1])
    for d in range(2, int(math.isqrt(N))+1):
        m_hi = N//d
        seg = C[d] + C[d:m_hi+1]
        np.minimum(C[d*d:d*m_hi+1:d], seg, out=C[d*d:d*m_hi+1:d])
    ch = int((C != old).sum())
    print('sweep', sweep, 'changed', ch, round(time.time()-t,1), flush=True)
    if ch == 0: break
lg3 = np.log(np.arange(1, N+1, dtype=np.float64))/math.log(3)
delta = C[1:].astype(np.float64) - 3*lg3
need = 2*3**(delta.max()/3)
print('max delta', delta.max(), 'argmax', int(delta.argmax())+1, 'needed A', need, 'A', A)
import os
np.save(out, C)
assert need <= A
np.save(out, C)

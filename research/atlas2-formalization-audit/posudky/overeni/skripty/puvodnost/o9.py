import sys, math, time, os
# repository root (the script lives in research/atlas2-formalization-audit/posudky/overeni/skripty/puvodnost/)
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), *['..'] * 6)))
from algorithms.exact_table import complexity_table
N = 100000
t = time.time()
c = complexity_table(N)
print("table time", round(time.time()-t,1))
c0 = 3 - 3*math.log(2,3)
print("3-3log3(2) =", repr(c0))
worst = max(range(2, N+1), key=lambda n: c[n] - 3*math.log2(n))
print("max ||n|| - 3log2 n over [2,N]:", worst, c[worst], c[worst]-3*math.log2(worst))
viol = [n for n in range(2, N+1) if c[n] > 3*math.log2(n) + 1e-12]
print("violations of ||n|| <= 3 log2 n:", len(viol))
r = max(range(2, N+1), key=lambda n: (c[n]-3*math.log(n,3))/math.log2(n))
print("max delta(n)/log2 n:", r, (c[r]-3*math.log(r,3))/math.log2(r))
# check monotonicity of g(D)=4096(D+2)^2 2^D and the rounding 1.10721.. -> 1.1073
assert c0 < 1.1073
g = lambda D: 4096*(D+2)**2*2**D
print("g increasing on grid:", all(g(i/100) < g((i+1)/100) for i in range(0, 5000)))

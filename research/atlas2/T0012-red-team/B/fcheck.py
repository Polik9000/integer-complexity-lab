import numpy as np, math, sys
from functools import lru_cache
sys.setrecursionlimit(100000)
C = np.load('scratch/redteam/B/code/C3e7.npy').astype(int)
NMAX = len(C)-1
def Cst(m):
    best=10**9; j=0
    while 3**j*m <= NMAX:
        best=min(best, C[3**j*m]-3*j); j+=1
    return best, j-1   # value, max j available
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
def divisors(n):
    ds=[d for d in range(1,int(math.isqrt(n))+1) if n%d==0]
    return sorted(set(ds+[n//d for d in ds]))
def gamma(a):
    ca=Cst(a)[0]; g=float('inf')
    for d in divisors(a):
        if 1<d<a: g=min(g, Cst(d)[0]+Cst(a//d)[0]-ca)
    return g
@lru_cache(None)
def F(a,b):
    if b==0: return Cst(a)[0]
    best = Cst(a)[0]+s3(b)
    sb=s3(b)
    x=1
    while x<=b and C[x] <= sb:   # pruning: additions with C(x)>s(b) cannot beat Cst(a)+s(b)
        best=min(best, C[x]+F(a,b-x)); x+=1
    for u in divisors(a):
        d=u; r=0
        while b % d == 0:
            if d>=2: best=min(best, C[d]-3*r+F(a//u, b//d))
            d*=3; r+=1
    return best

import numpy as np, math, sys
from functools import lru_cache
C = np.load('scratch/redteam/B/code/C3e7.npy').astype(np.int64)
NMAX = len(C)-1
@lru_cache(None)
def Cst(m):
    best=10**9; j=0
    while 3**j*m <= NMAX:
        best=min(best, int(C[3**j*m])-3*j); j+=1
    return best
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
@lru_cache(None)
def divisors(n):
    ds=[d for d in range(1,int(math.isqrt(n))+1) if n%d==0]
    return tuple(sorted(set(ds+[n//d for d in ds])))
def gamma(a):
    ca=Cst(a); g=float('inf')
    for d in divisors(a):
        if 1<d<a: g=min(g, Cst(d)+Cst(a//d)-ca)
    return g
def Ftable(a, bmax):
    """F(a',B) for all divisors a' of a and 0<=B<=bmax (bottom-up)."""
    divs=divisors(a)
    T={ap: np.zeros(bmax+1, dtype=np.int64) for ap in divs}
    for ap in divs: T[ap][0]=Cst(ap)
    for B in range(1,bmax+1):
        sb=s3(B)
        for ap in divs:
            best=Cst(ap)+sb
            x=1
            while x<=B and C[x]<=sb:
                v=C[x]+T[ap][B-x]
                if v<best: best=v
                x+=1
            for u in divisors(ap):
                d=u; r=0
                while d<=B and B % d == 0:
                    if d>=2:
                        v=C[d]-3*r+T[ap//u][B//d]
                        if v<best: best=v
                    d*=3; r+=1
            T[ap][B]=best
    return T

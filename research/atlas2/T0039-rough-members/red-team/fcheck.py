import sys, math
from functools import lru_cache
sys.setrecursionlimit(100000)
C = open('c.bin','rb').read(); N = len(C)-1
def Cs(n):
    best = C[n]; m = n; j = 0
    while 3*m <= N: m*=3; j+=1; best = min(best, C[m]-3*j)
    return best
def s(n):
    t=0
    while n: t+=n%3; n//=3
    return t
def divs(a): return [d for d in range(2,a+1) if a%d==0 and d%3]
@lru_cache(None)
def F(a,x):
    if x==0: return Cs(a)
    best = 10**9
    for xp in range(1,x+1):
        best = min(best, C[xp]+F(a,x-xp))
    y=x; r=0
    while y%3==0: y//=3; r+=1; best=min(best,F(a,y))
    for u in divs(a):
        c=a//u; p=1; r=0
        while x % (p*u)==0:
            y=x//(p*u)
            if y>0:
                assert y<c or c==1
                if c>1: best=min(best, C[p*u]-3*r + F(c,y))
            p*=3; r+=1
    return best
def gamma(a):
    g = None
    for d in range(2,a):
        if a%d==0:
            v = Cs(d)+Cs(a//d)-Cs(a)
            g = v if g is None else min(g,v)
    return g if g is not None else 10**6
bad=0; bad1a=0; tight=0; cnt=0; stats={}
A=int(sys.argv[1])
for a in range(5,A,3):
    b=(a+1)//3
    mu = min([s(t) for t in range(1,b) if math.gcd(3*t-1,a)>1], default=10**6)
    g=gamma(a)
    lb = Cs(a)+min(s(b),1+mu+g)
    f=F(a,b); cnt+=1
    if f<lb: bad+=1; print("VIOL",a,b,f,Cs(a),s(b),mu,g)
    if f==lb and 1+mu+g < s(b):
        tight+=1
        if tight<6: print("tight",a,b,f,Cs(a),s(b),mu,g)
    # Lemma 1a on divisors
for (a,x),v in list(F.cache_info() and []) : pass
print("checked",cnt,"violations",bad,"tight via mu branch",tight)
# Lemma 1a check over all cached states
viol1a=0; n1a=0
for e in range(2,A):
    for x in range(1,min(e,60)):
        n1a+=1
        if F(e,x) < Cs(e)+1: viol1a+=1; print("1a viol",e,x)
print("Lemma1a states",n1a,"viol",viol1a)

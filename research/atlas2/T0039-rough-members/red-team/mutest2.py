import sys, itertools, random, math
import numpy as np
def is_prime(n):
    if n<2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0: return n==p
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n):
    if n%2==0: return 2
    while True:
        c=random.randrange(1,n); f=lambda x:(x*x+c)%n
        x=y=random.randrange(2,n); d=1
        while d==1:
            x=f(x); y=f(f(y)); d=math.gcd(abs(x-y),n)
        if d!=n: return d
def factor(n,out):
    if n==1: return
    if is_prime(n): out.append(n); return
    d=rho(n); factor(d,out); factor(n//d,out)
G,n=map(int,sys.argv[1:3]); l=G*(3+2*n)+1; r=n+1; cap=r+1
# enumerate t < 3^l with s(t)<=r
T=np.zeros(1,dtype=np.uint64); S=np.zeros(1,dtype=np.int64)
for pos in range(l):
    w=3**pos
    Ts=[T]; Ss=[S]
    for dgt in (1,2):
        m=S+dgt<=r; Ts.append(T[m]+np.uint64(dgt*w)); Ss.append(S[m]+dgt)
    T=np.concatenate(Ts); S=np.concatenate(Ss)
T=T[1:]; S=S[1:]
print("G",G,"n",n,"l",l,"r",r,"#t",len(T))
hist={}; rows=[]
for tau in itertools.product((0,1),repeat=n):
    a=3**l+11+sum(3**(G*(3+2*i+tau[i])) for i in range(n)); b=(a+1)//3
    fs=[]; factor(a,fs); fs=sorted(set(fs))
    m=T<np.uint64(b) if b<2**64 else np.ones(len(T),bool); Tb=T[m]; Sb=S[m]
    mu=cap
    for p in fs:
        if p>=2**62: continue
        x=Tb%np.uint64(p); hit=((np.uint64(3)*x+np.uint64(p-1))%np.uint64(p)==0)
        if hit.any(): mu=min(mu,int(Sb[hit].min()))
    hist[mu]=hist.get(mu,0)+1
    lp=[math.log(p,3)/math.log(a,3) for p in fs]
    rows.append((mu,len(fs),round(min(lp),3)))
print("mu hist (cap=r+1 means >=r+1):",sorted(hist.items()))
good=[x for x in rows if x[0]>=cap]
print("members with mu>=r+1: (nfactors, log_a minprime):",[(x[1],x[2]) for x in good])
print("prime members:",sum(1 for x in rows if x[1]==1), " their mu:",[x[0] for x in rows if x[1]==1])
print("members with all prime factors > 3^((r-1)/2):", sum(1 for x in rows if x[2]*math.log(3**l,3) > (r-1)/2))

# exact/high-precision re-check of step 1 & step 5 inequalities (Decimal, 100 digits)
from decimal import Decimal as Dm, getcontext
import math
getcontext().prec=100
ln2,ln3=Dm(2).ln(),Dm(3).ln()
e=Dm(2)-3*ln2/ln3
def Phi(D): D=Dm(D); return (D/e)*(D/e*ln2).exp()
def log3(x): return Dm(x).ln()/ln3
def M(D): return int(((Dm(D)/e)*ln2).exp().to_integral_value(rounding='ROUND_CEILING'))
def T(D): return int((2*(Dm(D)/3*ln3).exp()).to_integral_value(rounding='ROUND_CEILING'))
def B(D): return int(log3(T(D)).to_integral_value(rounding='ROUND_CEILING'))
def V(D): return int((Dm(D)/e).to_integral_value(rounding='ROUND_FLOOR'))*(B(D)+M(D)//2)
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
def Lnum(b):
    c=0
    while b: c+=1; b//=3
    return c
def kappaB1(c):
    L0=s3(c); return 2*M(L0)+V(L0+1)+4*log3(c+1)+3+4*V(L0)+Lnum(c)
def run(pattern):
    idx=[j+1 for j,d in enumerate(pattern) if d>0]
    R,K,Delta=len(idx),idx[-1],sum(pattern)
    gaps=[idx[0]]+[idx[i]-idx[i-1] for i in range(1,R)]
    G=[pattern[j-1] for j in idx]
    h=[None]+gaps[::-1]; Gb=[None]+G[::-1]; hm=max(gaps); Pi=Delta+R*K+K+R+1
    Q=[0]*(R+1); Q[R]=1
    for i in range(R,0,-1): Q[i-1]=h[i]+Q[i]+3
    g=[None]+[Gb[i]+3*(R-i)*h[i] for i in range(1,R+1)]
    D=[sum(Gb[l]+3*(R-i)*h[l] for l in range(1,i+1)) for i in range(R+1)]
    Gam=Delta+3*R*K
    Z0=7*Phi(hm+5)+5*Q[0]+4
    ms=3*Z0+3*Q[0]+3*K+2*Gam+3*hm+6
    m=int(ms.to_integral_value(rounding='ROUND_CEILING')); P=(2**R+2)*m
    W=[m+Q[0]+2]; S=[None]; z=[None]; rho=[None]
    for i in range(1,R+1):
        S.append(W[i-1]+1-h[i]); W.append(W[i-1]+S[i]); p=h[i]+Q[i]
        for ep in range(3):
            num=W[i-1]-D[i-1]-g[i]-2*h[i]-2*ep
            if num%3==0: break
        z.append(num//3); rho.append((3**h[i]-1)//2+(3**ep-1)*3**p)
    ok={}
    ok['m*integer?']=(ms==m)
    ok['z1>=Z0']=z[1]>=Z0; ok['z1>=Q0+K+1']=z[1]>=Q[0]+K+1
    ok['z incr']=all(z[i+1]>z[i] for i in range(1,R)); ok['zR<P-K']=z[R]<P-K
    ok['kB(1,rho)<=Z0']=all(kappaB1(r)<=Z0 for r in rho[1:])
    ok['S>0']=all(x>0 for x in S[1:])
    ok['WR<=2^R W0']=W[R]<=2**R*W[0]; ok['WR<=2^R(m*+Q0+3)']=W[R]<=2**R*(ms+Q[0]+3)
    ok['m*+Q0+3<=21Phi+60Pi']=ms+Q[0]+3<=21*Phi(hm+5)+60*Pi
    ok['mceil+Q0+3<=21Phi+60Pi']=m+Q[0]+3<=21*Phi(hm+5)+60*Pi
    print(pattern, {k:v for k,v in ok.items()}, 'min margin z1-Z0=%.3f'%float(z[1]-Z0))
for p in ([1],[0,1,0,0,4],[2,0,1],[1,1],[0,0,0,0,0,0,0,1],[3,0,0,0,0,0,0,0,0,0,2],[5,5,5,5]):
    run(p)

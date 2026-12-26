import itertools, mmap, sys
f=open('scratch/redteam/L/c2e8.bin','rb'); C=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
NMAX=len(C)-1
viol1=0; rows=[]
for ell in range(3,17):
    lower=list(range(3,ell))
    for r1 in range(0,len(lower)+1):
        for S in itertools.combinations(lower,r1):
            a=3**ell+sum(3**e for e in S)+11
            if a>NMAX: continue
            b=(a+1)//3; r=r1+1
            gaps=[y-x for x,y in zip(S+(ell,),(S+(ell,))[1:])]
            G=min(gaps) if gaps else 99
            k=0
            while True:
                N=a*3**k+b
                if 3*N>NMAX: break
                ub=3*k+C[a]+5
                if C[3*N]>ub: viol1+=1; print("VIOL (1)",S,ell,k)
                rows.append((r,ell,S,G,k,C[N]-3*k-C[a],C[3*N]-3-C[N]))
                k+=1
print("checked",len(rows),"(a,k) pairs; violations of (1):",viol1)
# L1*-type failures: d=C(N)-3k-C(a) < 3, list largest k with d<3 per (S,ell)
from collections import defaultdict
lastfail=defaultdict(lambda:-1); maxk=defaultdict(int)
for r,ell,S,G,k,d,_ in rows:
    maxk[(S,ell)]=max(maxk[(S,ell)],k)
    if d<3: lastfail[(S,ell)]=max(lastfail[(S,ell)],k)
import sys; sys.exit(0) if False else None
for key in []:
    if len(key[0])<=1 or lastfail[key]>=max(0,maxk[key]-1):
        S,ell=key
        print("r=%d ell=%d S=%s kmax=%d last k with C(N)<3k+C(a)+3: %d"%(len(S)+1,ell,S,maxk[key],lastfail[key]))
# L1* with c0=c1=1 (smallest allowed c0; c1=1): members where data reaches threshold
tested=0; viol=[]
for (S,ell),km in maxk.items():
    r=len(S)+1; th=(r+1)+(ell+1)
    if km>=th:
        tested+=1
        if lastfail[(S,ell)]>=th: viol.append((r,ell,S,lastfail[(S,ell)],th))
print("members reaching threshold (c0=c1=1):",tested,"violations:",viol[:10])

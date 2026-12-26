# Implicit constraint of L1*: Horner gives C(N) <= C_*(a)+3k+s(b), s(b)=r+2, for k-ell >= K(a).
# So L1* forces C(a)-C_*(a) <= r-1. Check members with observed C(a)-min_j(C(3^j a)-3j) >= r.
import itertools, mmap
f=open('scratch/redteam/L/c2e8.bin','rb'); C=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
NMAX=len(C)-1; bad=[]; tot=0; unst=0
for ell in range(3,18):
    lower=list(range(3,ell))
    for r1 in range(0,len(lower)+1):
        for S in itertools.combinations(lower,r1):
            a=3**ell+sum(3**e for e in S)+11
            if a>NMAX: continue
            tot+=1; r=r1+1
            cs=min(C[a*3**j]-3*j for j in range(0,40) if a*3**j<=NMAX)
            d=C[a]-cs
            if d>0: unst+=1
            if d>=r: bad.append((r,ell,S,a,C[a],cs))
print("members:",tot,"observed unstable a:",unst,"with C(a)-C*(a)>=r:",bad[:20])

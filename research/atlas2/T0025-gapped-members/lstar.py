import itertools, mmap
f=open(__import__('os').environ.get('ICL_COST_BIN','cost.bin'),'rb'); C=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ); NN=len(C)-1
viol=[]; tot=0
for R in (1,2,3,4,5):
  for l in range(R+2,21):
    for low in itertools.combinations(range(3,l),R-1):
        c=11+sum(3**e for e in low); a=3**l+c
        if a>NN: continue
        b=(a+1)//3; k=1
        while a*3**k+b<=NN:
            N=a*3**k+b; tot+=1
            if C[N]-3*k < C[a]+3: viol.append((R,l,low,k,C[N]-3*k,C[a]))
            k+=1
print('pairs (member,k) in table:',tot,'violations of C(N) >= 3k + C(a) + 3:',len(viol))
from collections import Counter
print('by k-l:', sorted(Counter(v[3]-v[1] for v in viol).items())[:30])
print([v for v in viol if v[3]>=v[1]][:20])
mx={}
for v in viol:
    R,l,low,k=v[:4]; mx[R]=max(mx.get(R,-99),k-l)
print('max k-l among violations by r:', mx)
# censoring: for each r, the largest k - l that the table allows at all
cap={}
for R in (1,2,3,4,5):
    best=-99
    for l in range(R+2,21):
        for low in itertools.combinations(range(3,l),R-1):
            a=3**l+11+sum(3**e for e in low)
            if a>NN: continue
            k=0
            while a*3**(k+1)+(a+1)//3<=NN: k+=1
            best=max(best,k-l)
    cap[R]=best
print('largest k-l observable by r:', cap)

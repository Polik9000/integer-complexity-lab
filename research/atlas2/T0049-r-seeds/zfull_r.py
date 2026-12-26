# r-factor heads: check digit identities (generalized zfull) for small parameters
import itertools, sys
def s3(x):
    t=0
    while x: t+=x%3; x//=3
    return t
def rep(q,L): return sum(3**(i*L) for i in range(q))
def build(n,qs,gap):
    r=len(qs); Q=1; cs=[]
    for k,q in enumerate(qs):
        L=n*Q; c=rep(q,L)*(2 if k==0 else 1); cs.append(c); Q*=q
    h=n*Q; U=(3**n-1)//2; c0=1
    for c in cs: c0*=c
    assert c0==2*rep(Q,n) and U*c0+1==3**h
    ells=[]; e=2*h+n
    for k in range(r): ells.append(e); e=2*sum(ells)+gap+2*h+2*n
    a=1
    for c,l in zip(cs,ells): a*=3**l+c
    return cs,ells,a,h,U,Q
bad=0; tot=0
for n,qs in [(2,(1,2,3)),(2,(1,2,2)),(3,(1,1,2)),(2,(2,2,2)),(3,(1,2,2)),(2,(1,1,1,2))]:
    cs,ells,a,h,U,Q=build(n,qs,5)
    r=len(qs)
    for i in range(1,h+1):
        for m in range(1,U+1):
            if (a*m+1)%3**i: continue
            Z=(a*m+1)//3**i
            # predicted: sum over proper subsets I of s(c_I*m) + s(W), 3^i W = c0*m+1
            pred=0
            for I in itertools.product([0,1],repeat=r):
                if all(I): continue
                cI=1
                for k in range(r):
                    if I[k]: cI*=cs[k]
                pred+=s3(cI*m)
            W=(cs and 1)
            c0=1
            for c in cs: c0*=c
            assert (c0*m+1)%3**i==0
            pred+=s3((c0*m+1)//3**i)
            tot+=1
            if s3(Z)!=pred: bad+=1
print("instances",tot,"mismatches",bad)

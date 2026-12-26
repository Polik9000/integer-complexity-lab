"""Independent exact check of the thresholds in R-0386 and stable flag."""
import sys,mmap,collections
f=open(sys.argv[1],'rb')
C=mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)
M=len(C)-1
def series(a):
    s=[]
    while a<=M:
        s.append(C[a]-3*len(s))
        a*=3
    return s
def length(n):
    k=0
    while n:n//=3;k+=1
    return k
for lo,hi in [(2,729),(729,6561)]:
    hist=collections.Counter()
    ex={}
    pts=side=additional=0
    badH=set();heads=set();nh=nz=0
    for H in range(lo,hi):
        if not H%3:continue
        L=series(H);best=min(L)
        for k in range(1,len(L)+1):
            base=H*3**k
            for c in range(max(1,base-M),min(729,3**k)):
                kept=c<=242 and c%3
                if kept:pts+=1
                W=k-length(c)
                special=W>=length(H)+length(c)+2
                if not kept and not special:continue
                if kept and special:side+=1
                z=base-c
                g=best+3*k-C[z]
                if g<1 or base**300>=z**300*3**(100*g-93):continue
                assert not special
                assert len(L)-1-L.index(best)>=3
                hist[g]+=1;heads.add(H)
                if L[0]>best:
                    ex.setdefault('H',(H,k,c,z,L[:5]));badH.add(H);nh+=1
                R=series(z)
                if R[0]>min(R):
                    ex.setdefault('Z',(H,k,c,z,R[:5]));nz+=1
                    print('unstable Z',H,k,c,z,R[:5])
    print(lo,hi,pts,side,'negative',sum(hist.values()),'heads',len(heads),'gaps',hist,
          'observed unstable heads',len(badH),'rows',nh,'observed unstable nodes',nz,ex)


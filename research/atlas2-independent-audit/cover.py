"""Independent covering for leaders. alpha = 19/20, up to 5 alpha = 4.75.
No source imports. Use /tmp/c4.bin and a directory for temporary arrays."""
import sys,functools,mmap,itertools,math
from pathlib import Path
src=open(sys.argv[1],'rb')
C=mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ)
M=len(C)-1
def solid(n):return all(C[i]+C[n-i]>C[n] for i in range(1,1+n//2))
def term(n):return all(n%i or C[i]+C[n//i]>C[n] for i in range(2,math.isqrt(n)+1))
def leader(n):return n%3 or C[n]<C[n//3]+3
@functools.cache
def bot(k,c):
    # delta < k*alpha iff n>bot(k,c)
    if 20*c<19*k:return 0
    z=3**(20*c-19*k);l=0;r=1<<((z.bit_length()+59)//60)
    while r>l+1:
        m=(l+r)//2
        if m**60<=z:l=m
        else:r=m
    return l
B=[n for n in range(2,513) if n>bot(1,C[n]) and leader(n)]
T=[1]+[n for n in range(2,57) if n**60>3*(n-1)**60 and term(n) and all(not solid(i) or C[i]+C[n-i]>C[n] for i in range(2,n//2+1))]
print(B,T,flush=True)
S={1:{(n,):C[n] for n in B}}
def build(k):
    keep={}
    def add(f,c):
        if sum(f)<=bot(k,c) or c>=keep.get(f,10**6):return
        if len(f)==1:
            if f[0]<=M and (not leader(f[0]) or C[f[0]]!=c):return
        elif f[-1]<=bot(k,c):
            # Leaves are the variables whose removal from the top
            # monomial gives a monomial. Check their hitting property.
            full=len(f)-1
            L=[1<<i for i in range(full.bit_length()) if f[full^(1<<i)]]
            mask=sum(L)
            assert L and all(x==0 or i&mask!=mask for i,x in enumerate(f[:-1]))
            # Let all leaves grow until the entire upper orthant is impossible.
            z=0
            while sum(x*3**(z*(i&mask).bit_count()) for i,x in enumerate(f))>bot(k,c+3*z*len(L)):
                for b in L:
                    add(tuple(x+3**z*f[i+b] for i,x in enumerate(f) if not i&b),c+3*z)
                z+=1
                assert z<200
            return
        keep[f]=c
    for t in T:
        for i in [1]+B:add((i*t,),C[i*t])
    # b<2*3^(4.75/3)<12. A product having a separate factor
    # 3 cannot be an efficient leader (both factors exceed one).
    for b in range(1,13):
        if not solid(b) or 2<=bot(k,C[b]):continue
        for f,c in S[k-1].items():
            for v in [1]+B:
                if v==3:continue
                add((v*b,)+(0,)*(len(f)-1)+tuple(x*v for x in f),c+C[b]+(C[v] if v!=1 else 0))
    if k==2:
        for r in (2,3):
            for a in itertools.combinations_with_replacement(B,r):
                add((math.prod(a),),sum(C[j] for j in a))
    else:
        for j in range(2,(k+1)//2+1):
            by={}
            for g,d in S[k+1-j].items():
                if g!=(3,):by.setdefault(d,[]).append((sum(g),g))
            for arr in by.values():arr.sort(reverse=True)
            for f,c in S[j].items():
                if f==(3,):continue
                m=sum(f)
                for d,arr in by.items():
                    cutoff=bot(k,c+d)//m
                    for y,g in arr:
                        if y<=cutoff:break
                        add(tuple(i*x for i in f for x in g),c+d)
    print(k,len(keep),flush=True)
    return keep
for k in range(2,6):
    S[k]=build(k)
    with open(Path(sys.argv[2])/('alt%d'%k),'w') as f:
        for p,c in S[k].items():print(c,len(p).bit_length()-1,*p,file=f)

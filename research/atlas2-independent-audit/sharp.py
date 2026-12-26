"""Independent integer-only proof of the three upper bounds. Dense coefficients
indexed by subsets. No imported repository modules, no tree pruning or floats.
Usage: python3 sharp.py /tmp/c4.bin [2 3 4]"""
import sys,functools,itertools
from collections import Counter
with open(sys.argv[1],'rb') as f:C=f.read(200000)
assert len(C)==200000
def root(x,d):
    # integer dth root
    lo,hi=0,1<<((x.bit_length()+d-1)//d)
    while hi>lo+1:
        m=(lo+hi)//2
        if m**d<=x:lo=m
        else:hi=m
    return lo
@functools.cache
def minimum(k,c):
    return 0 if 100*c<99*k else root(3**(100*c-99*k),300)
def solid(n):
    return all(C[n]<C[i]+C[n-i] for i in range(1,n//2+1))
def indiv(n):
    return all(n%i or C[n]<C[i]+C[n//i] for i in range(2,n) if i*i<=n)
B=[i for i in range(2,513) if i>minimum(1,C[i]) and (i%3 or C[i]<C[i//3]+3)]
T=[1]+[i for i in range(2,275) if i**300>3*(i-1)**300 and indiv(i)
       and all(C[i]<C[j]+C[i-j] or not solid(j) for j in range(2,i//2+1))]
print('B,T',len(B),len(T),flush=True)
assert len(B)==20 and len(T)==71
S={1:{(i,):C[i] for i in B}}
def build(k):
    # Keep every ordering of variables produced (no permutation identification).
    d={}
    def add(f,c):
        if c<d.get(f,10**6) and sum(f)>minimum(k,c):d[f]=c
    for t in T:
        for i in [1]+B:add((i*t,),C[i*t])
    # b<2*3^(4/3)<9
    for b in range(1,10):
        if not solid(b) or 3**(100*C[b])>=2**300*3**(99*k):continue
        for f,c in S[k-1].items():
            for v in [1]+B:
                add((v*b,)+(0,)*(len(f)-1)+tuple(x*v for x in f),c+C[b]+(C[v] if v!=1 else 0))
    if k==2:
        for r in (2,3):
            for a in itertools.combinations_with_replacement(B,r):
                i=1
                for j in a:i*=j
                add((i,),sum(C[j] for j in a))
    else:
        for j in range(2,(k+1)//2+1):
            # exact range filter by product at (1,...,1)
            by={}
            for g,e in S[k+1-j].items():by.setdefault(e,[]).append((sum(g),g))
            for arr in by.values():arr.sort(reverse=True)
            for f,c in S[j].items():
                m=sum(f)
                for e,arr in by.items():
                    limit=minimum(k,c+e)//m
                    for y,g in arr:
                        if y<=limit:break
                        add(tuple(i*j for i in f for j in g),c+e)
    print('level',k,len(d),Counter(len(x) for x in d),flush=True)
    return d

tab=[0]*59049
for i in range(1,len(tab)):tab[i]=i%3+tab[i//3]
def s(n):
    r=0
    while n>=59049:n,i=divmod(n,59049);r+=tab[i]
    return tab[n]+r
def nk(k):
    a=2**15
    for i in range(k-2):a*=1+3**(10<<i)
    return a,30*2**(k-2)+k-2
@functools.cache
def cutoff(k,c,w):
    # log2 w <= b/256, equality for a power of 2. Thus n<=cutoff
    # proves log2 w - c + 3 log3 n <= log2 s(Nk) - Ck + 3 log3 Nk.
    a,cost=nk(k)
    b=(w**256-1).bit_length()
    exponent=256*(k+2+c-cost)-b
    return root((a**768*3**max(0,exponent))//3**max(0,-exponent),768)

def check(k,poly,c,start=0,depth=0):
    global nodes,hit
    nodes+=1
    n=sum(poly)
    if n<=minimum(k,c):return
    w=sum(map(s,poly))
    ub=cutoff(k,c,w)
    if n<=ub:
        if n==ub and len(poly)==1:
            a,co=nk(k)
            if w==2**(k+2) and n**3*3**co==a**3*3**c:hit.add((n,c))
        return
    assert len(poly)>1 and depth<160,(poly,c,w,n,k)
    i=start%(len(poly).bit_length()-1)
    bit=1<<i
    check(k,tuple(x+poly[m+bit] for m,x in enumerate(poly) if not m&bit),c,i,depth+1)
    check(k,tuple(3*x if m&bit else x for m,x in enumerate(poly)),c+3,i+1,depth+1)

if __name__=="__main__":
    todo=list(map(int,sys.argv[2:])) or [2,3,4]
    for k in range(2,max(todo)+1):
        S[k]=build(k)
        if k not in todo:continue
        nodes=0;hit=set()
        a,co=nk(k)
        assert a>minimum(k,co) and s(a)==2**(k+2)
        for f,c in S[k].items():check(k,f,c)
        print('bound PASS',k,nodes,'explicit witness',a,co,'s',s(a),flush=True)

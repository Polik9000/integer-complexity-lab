"""Independent check of the finite-defect K bound, alt5 inputs.
Use integer ceilings and refinements of exponent vectors."""
import sys,mmap,math,functools
src=open(sys.argv[1],'rb')
C=mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ)
M=len(C)-1
def v(n):
    k=0
    while n%3==0:k+=1;n//=3
    return k
def cheap(n,b):
    if n<=M:return C[n]<=b
    return prove(n,b)
@functools.lru_cache(maxsize=200000)
def prove(n,b):
    if b<=0 or 3**b<n**3:return False
    for i in [3,2]+list(range(4,120)):
        if n%i==0 and cheap(n//i,b-C[i]):return True
    for i in range(1,7):
        if cheap(n-i,b-C[i]):return True
    return False
def sumdigits(n):
    s=0
    while n:n,r=divmod(n,3);s+=r
    return s
def nonleader(p,c,u):
    # For p0+px*3^e divisible by 3 via both coefficients, write
    # m/3=g*(p0/(3g) + px/(3g)*3^e).
    if len(p)==1:return p[0]==3 or cheap(p[0]//3,c-3) or cheap(p[0],c-1)
    # Three symbolic upper bounds for m/3 (x,y are powers of 3,
    # their costs 3e are common to both sides).
    # m/3 = 3*(1 + 3^17*y*(1+3^19*x))
    if p==(9,0,3**19,3**38):return 3+1+51+1+57<=c-3
    # m/3 = 3*(1+3^19*x)*(1+3^18*y)
    if p==(9,3**21,3**20,3**39):return 3+58+55<=c-3
    # m/3 = 27*(1+18*(1+256*3^31*x))
    if p==(19*3**4,512*3**37):return 9+1+8+1+16+93<=c-3
    if len(p)!=2 or p[1]%3:return False
    a,b=p[0]//3,p[1]//3
    # For widely shifted copies, append the ternary digits of a to
    # the high term b/3^t. An initial 1 can be supplied by 3^t.
    t=v(b)
    if t and a<3**t:
        h=b//3**t
        if h<=M and (C[h] if h>1 else 0)+3*t+sumdigits(a)<=c-3:return True
    for g in [1,math.gcd(a,b)]:
        if max(g,a//g,b//g)<=M and (C[g] if g>1 else 0)+C[a//g]+C[b//g]<=c-3:return True
    return False
nodes=0
unresolved=set()
def check(p,c,i=0,depth=0):
    global nodes
    nodes+=1
    n=sum(p)
    if 3**c*8**43>=n**3*9**43:return
    u=v(p[0])
    if len(p)==1 or all(x%3**(u+1)==0 for x in p[1:]):
        if not u or (2*c>=u+2 and 3**(2*c-u-2)>=n**6):return
        if nonleader(p,c,u):return
        if len(p)==1 or depth>36:
            unresolved.add((p,c,u))
            if len(unresolved)<=100:print('open',p,c,u,flush=True)
            return
    b=1<<(i%(len(p).bit_length()-1))
    check(tuple(x+p[j+b] for j,x in enumerate(p) if not j&b),c,i,depth+1)
    check(tuple(3*x if j&b else x for j,x in enumerate(p)),c+3,i+1,depth+1)
for k,line in enumerate(open('../../scratch-audit/alt5'),1):
    c,d,*p=map(int,line.split());assert len(p)==2**d
    check(tuple(p),c)
    if k%500000==0:print(k,nodes,len(unresolved),flush=True)
assert k==3016096
print('pairs',k,'nodes',nodes,'unresolved',len(unresolved))
assert not unresolved

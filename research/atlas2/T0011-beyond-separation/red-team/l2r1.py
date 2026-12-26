import math
C=open('c1e7.bin','rb').read(); N=len(C)-1
def Cst_ub(n):
    best=None;j=0
    while 3**j*n<=N:
        v=C[3**j*n]-3*j; best=v if best is None else min(best,v); j+=1
    return best
def divs(n):
    out=[];d=2
    while d*d<=n:
        if n%d==0: out.append(d)
        d+=1
    return out
for l in range(3,15):
    a=3**l+11
    cs=Cst_ub(a)
    mins=min((Cst_ub(d)+Cst_ub(a//d),d) for d in divs(a)) if divs(a) else (None,None)
    print('l',l,'C(a)=',C[a],'3l+3=',3*l+3,'C* ub=',cs,'min Cs(d)+Cs(a/d) ub',mins,'=> if stable w/ 3l+3, gamma<=',mins[0]-(3*l+3) if mins[0] else None)

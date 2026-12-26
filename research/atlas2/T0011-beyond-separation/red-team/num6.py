import math
C=open('c1e7.bin','rb').read(); N=len(C)-1
def s3(n):
    t=0
    while n: t+=n%3; n//=3
    return t
def L3(n):
    l=0
    while n: l+=1; n//=3
    return l
def Cst(n):
    best=C[n];K=0;j=1
    while 3**j*n<=N:
        v=C[3**j*n]-3*j
        if v<best: best=v;K=j
        j+=1
    return best,K
# Horner with k >= K(a)+L(b)-1
bad=0;tested=0;tight=0
for a in range(1,400):
    cs,K=Cst(a)
    for b in range(1,250):
        k=max(K+L3(b)-1,0)
        n=a*3**k+b
        if n>N: continue
        tested+=1
        if C[n]>cs+3*k+s3(b): bad+=1; print('viol',a,b,k)
        # does k = K+L-2 (one less) fail sometimes?
print('Horner k=K+L-1 tested',tested,'violations',bad)
# examples where k=K(a)+L(b)-2 (>=0) fails -> shows K+L-1 is sharp for Horner-type bound
ex=[]
for a in range(2,400):
    cs,K=Cst(a)
    for b in range(1,100):
        k=K+L3(b)-2
        if k<0: continue
        n=a*3**k+b
        if n<=N and C[n]>cs+3*k+s3(b): ex.append((a,b,k,C[n],cs+3*k+s3(b)))
print('fail at K+L-2 examples:',len(ex),ex[:5])
# R*(c)
for c in list(range(1,30))+[100,1000]:
    vals=[(s3(bp)-C[bp+c],bp) for bp in range(0,3**9) if bp+c<=N]
    m=max(vals)
    viol=[bp for bp in range(1,3**9) if s3(bp)-C[bp+c]>2-L3(bp)]
    print('c',c,'R*~',m[0],'at b\'=',m[1],' cutoff(2-L) violations',len(viol))

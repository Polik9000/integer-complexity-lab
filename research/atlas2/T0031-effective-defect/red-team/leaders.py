import numpy as np, math, sys, time
t0=time.time()
C=np.memmap('~/data/exp0011/cost.bin',dtype=np.uint8,mode='r')
N=int(sys.argv[1])
pred=set([3]+[2**a for a in range(1,10)]+[5*2**a for a in range(4)]+[7*2**a for a in range(3)]+[13,19])
j=1
while 3**j+1<=N: pred.add(3**j+1); j+=1
found=set(); chunk=50_000_000
for lo in range(2,N+1,chunk):
    hi=min(N,lo+chunk-1)
    n=np.arange(lo,hi+1,dtype=np.int64)
    c=C[lo:hi+1].astype(np.float64)
    d=c-3*np.log(n)/math.log(3)
    idx=np.nonzero(d<1-1e-9)[0]
    for i in idx:
        m=int(n[i])
        if m%3!=0 or C[m]<3+C[m//3]:
            found.add(m)
print("N",N,"leaders delta<1 found:",sorted(found))
print("missing from table:",sorted(p for p in pred if p not in found and p<=N))
print("extra:",sorted(found-pred))
# s(3^{2^r}-1), delta
def s3(x):
    s=0
    while x: s+=x%3; x//=3
    return s
for r in range(1,5):
    m=3**(2**r)-1
    print("r",r,"n",m,"s",s3(m),"delta",C[m]-3*math.log(m,3))
m=2**15; print("2^15 s",s3(m),"delta",C[m]-3*math.log(m,3))
print("time",time.time()-t0)

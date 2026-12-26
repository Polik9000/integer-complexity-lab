import numpy as np, math, mmap
f=open('/home/user/data/exp0011/cost.bin','rb'); C=np.frombuffer(mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ),dtype=np.uint8)
lo,hi=590399,4721323
n=np.arange(lo,hi,dtype=np.int64)
n=n[n%3!=0]
c=C[n].astype(np.int64)
v=c-3
d2=2-3*math.log(2,3)
x=(v-1)-3*np.log(n)/math.log(3)
triv=x<0
need=np.floor(x/d2).astype(np.int64)+1   # least K with x < K d2
nt=need[~triv]
print('non-mult3',len(n),'trivial',triv.sum(),'nontrivial',len(nt))
for K in (34,40,41,42,43,44,45,46,48,50):
    print('need >',K,':',(nt>K).sum())
ii=np.where(~triv)[0]; big=ii[need[ii]>40]
print('first needing >40:', [(int(n[i]),int(need[i])) for i in big[:12]])

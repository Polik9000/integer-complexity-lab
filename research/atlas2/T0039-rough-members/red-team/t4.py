import itertools, math
worst=0; checks=0
for G in (1,2,3,4,5):
  for n in range(1,13):
    l=G*(3+2*n)+1
    mem=[3**l+11+sum(3**(G*(3+2*i+t[i])) for i in range(n)) for t in itertools.product((0,1),repeat=n)]
    for Q in range(2,40):
      if math.gcd(Q,3*(3**G-1))!=1: continue
      for rho in range(Q):
        cnt=sum(1 for a in mem if a%Q==rho)
        err=abs(cnt-2**n/Q); bound=2**n*math.cos(math.pi/Q)**n
        checks+=1
        if err>bound+1e-9: print("FAIL",G,n,Q,rho,cnt,bound)
        worst=max(worst, err/bound if bound>0 else 0)
    for p in (2,5,7,11,13,41,61,73):
      if (3**G-1)%p==0:
        assert all(a%p==(n+14)%p for a in mem), (G,n,p)
    assert all(a%2==n%2 for a in mem)
print("checks",checks,"max err/bound",worst)

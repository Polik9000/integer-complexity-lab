"""Independent finite falsifier for T0049, including empty remainders.
Search only strict failures. This tests the weaker spacing, not the proof."""
import itertools,math
def s(x):
    y=0
    while x:x,r=divmod(x,3);y+=r
    return y
def sparse(cap,budget):
    # Every multiple of 3 with s_3 <= budget, increasing digit positions.
    if cap<0:return
    def step(v,unit,b):
        yield v
        if b:
            while v+unit<=cap:
                yield from step(v+unit,unit*3,b-1)
                if v+2*unit<=cap and b>=2:
                    yield from step(v+2*unit,unit*3,b-2)
                unit*=3
    yield from step(0,3,budget)
def search(n,q,g):
    r=len(q);h=n*math.prod(q)
    U=(3**n-1)//2
    ell=[];a=[];sigma=[];stride=n
    for i,b in enumerate(q):
        ell.append(2*sum(ell)+2*h+2*n+g[i])
        c=(1+(i==0))*sum(3**(stride*j) for j in range(b))
        stride*=b
        a.append(3**ell[-1]+c);sigma.append(s(c))
    orders=nodes=candidates=0
    for p in range(1,r+1):
        for labels in itertools.product(range(p+1),repeat=r):
            if not set(range(p))<=set(labels):continue
            groups=[[i for i in range(r) if labels[i]==t] for t in range(p+1)]
            A=[math.prod(a[i] for i in group) for group in groups]
            limit=n+1+sum(sum(sigma[i] for i in group[1:]) for group in groups)
            orders+=1
            def walk(t,prev,budget):
                nonlocal nodes,candidates
                nodes+=1
                top=U*math.prod(A[t+1:])
                last=A[t]*top-prev
                # Spending all remaining units on this X forces all later X=0.
                if last>=0 and last%3==0:
                    assert s(last)>budget,(n,q,groups,prev,last,budget)
                if t==p or budget==0:return
                if top<200:
                    for d in range(1,top):
                        x=A[t]*d-prev
                        if x>=0 and not x%3 and s(x)<budget:walk(t+1,d,budget-s(x))
                else:
                    for x in sparse(last-1,budget-1):
                        candidates+=1
                        d,rem=divmod(x+prev,A[t])
                        if not rem and d>=1:walk(t+1,d,budget-s(x))
            walk(0,-1,limit)
    print(n,q,ell,orders,nodes,candidates,'PASS',flush=True)
for upper in [10,100,1000,1234]:
    for k in range(5):assert sorted(sparse(upper,k))==[x for x in range(0,upper+1,3) if s(x)<=k]
for n in [1,2,3]:
    for q in [(1,1),(1,2),(1,3),(1,4),(2,1),(3,2)]:
        for g in [(0,0),(2,1)]:search(n,q,g)
for n,q in [(1,(1,1,1)),(2,(1,1,1)),(1,(1,1,2)),(1,(2,1,1)),(1,(1,2,1)),(1,(1,1,1,1))]:
    for g in [(0,)*len(q),tuple(range(len(q)))]:search(n,q,g)

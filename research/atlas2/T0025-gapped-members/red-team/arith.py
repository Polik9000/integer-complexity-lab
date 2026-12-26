# Arithmetic checks of the construction (no complexity values needed).
import itertools, math
def tern(n):
    d=[]
    while n: d.append(n%3); n//=3
    return d
bad=0; cnt=0
for ell in range(3,16):
    lower=list(range(3,ell))
    for r1 in range(0,len(lower)+1):
        for S in itertools.combinations(lower,r1):
            a=3**ell+sum(3**e for e in S)+11
            cnt+=1
            assert a%27==11 and a%3!=0
            assert (a+1)%3==0
            b=(a+1)//3
            pos=[i for i,x in enumerate(tern(b)) if x]
            assert all(x in (0,1) for x in tern(b))
            assert pos==sorted([0,1]+[e-1 for e in S]+[ell-1]), (S,ell,pos)
            assert a<2*3**ell and b<3**ell
# r=1, small ell (outside the construction): which ell break 3∤a ?
for ell in range(0,4):
    a=3**ell+11; print("r=1 ell=",ell,"a=",a,"a%3=",a%3,"b=",(a+1)/3)
print("exponent sets checked:",cnt)
# Size / distinctness simulation with explicit constants
def sim(G,c0,c1,theta,L):
    D=(1+c0)*G+c1*theta
    cstar=(1+c0)*(3-G)+c0+c1+2
    m=math.floor((L-cstar)/D); r=math.floor(theta*m)
    if r<1: return None
    worst=0
    # worst case: largest ell = 3+G(m-1)
    ell=3+G*(m-1); k=math.ceil(c1*(r+1)+c0*(ell+1))
    return m,r,ell,k,ell+k+1,L
for G,c0,c1,th in [(1,1,1,0.5),(3,2,5,0.1),(7,1,0.3,0.5),(1,1,1,0.01),(2,3.7,2.2,0.33)]:
    for L in [50,200,1000,5000]:
        s=sim(G,c0,c1,th,L)
        if s: m,r,ell,k,tot,L=s; assert tot<=L,(G,c0,c1,th,s); 
print("size ok")
# exhaustive distinctness + N<=3^L for a small parameter set
def construct(G,c0,c1,theta,X):
    L=math.floor(math.log(X,3)+1e-12)-1
    while 3**(L+1)>X: L-=1
    while 3**(L+2)<=X: L+=1
    D=(1+c0)*G+c1*theta; cstar=(1+c0)*(3-G)+c0+c1+2
    m=math.floor((L-cstar)/D); r=math.floor(theta*m)
    Ns=set()
    for T in itertools.combinations(range(m),r):
        ells=[3+G*t for t in T]; ell=ells[-1]
        a=3**ell+sum(3**e for e in ells[:-1])+11; b=(a+1)//3
        k=math.ceil(c1*(r+1)+c0*(ell+1)); assert k>ell
        N=a*3**k+b; assert N<=X and N<3**(ell+k+1)
        d=tern(N); assert d.index(2)==k and d.count(2)==1
        Ns.add(N)
    return m,r,len(Ns),math.comb(m,r)
for args in [(1,1,1,0.5,3**61),(2,1,1,0.3,3**81),(1,2,1,0.5,3**70),(3,1,2,0.2,3**110)]:
    print(args[:4],"L-ish",round(math.log(args[4],3)),construct(*args))

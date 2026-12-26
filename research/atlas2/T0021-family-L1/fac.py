import math, random, sys
def is_probable_prime(n):
    if n<2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
        if n%p==0: return n==p
    d=n-1;s=0
    while d%2==0: d//=2;s+=1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71]:
        x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def rho(n, limit=3*10**6):
    if n%2==0: return 2
    for c in range(1,20):
        x=y=random.randrange(2,n); d=1; g=lambda v:(v*v+c)%n; it=0
        while d==1 and it<limit:
            # Brent-ish batch
            q=1; ys=y
            for _ in range(128):
                x=g(x); y=g(g(y)); q=q*abs(x-y)%n
            d=math.gcd(q,n); it+=128
            if d==n:
                d=1
                x=ys; 
                break
        if 1<d<n: return d
    return None
def factor(n, out):
    if n==1: return
    for p in range(2,100000):
        while n%p==0: out.append(p); n//=p
        if p*p>n: break
    if n==1: return
    if is_probable_prime(n): out.append(n); return
    d=rho(n)
    if d is None: out.append(('C',n)); return
    factor(d,out); factor(n//d,out)
if __name__ == '__main__':
    m=int(sys.argv[1]); E=(81**m-1)//80; a=999*E+11
    for name,v in (('a-1',a-1),('a+1',a+1)):
        out=[]; factor(v,out); print(name, sorted(out,key=lambda x: x if isinstance(x,int) else 10**100))

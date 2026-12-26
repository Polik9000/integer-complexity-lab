import math, random, sys
def is_sprp(n,a):
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    x=pow(a,d,n)
    if x==1 or x==n-1: return True
    for _ in range(s-1):
        x=x*x%n
        if x==n-1: return True
    return False
def probprime(n):
    if n<2: return False
    for p in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
        if n%p==0: return n==p
    return all(is_sprp(n,a) for a in [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71])
def rho(n):
    if n%2==0: return 2
    while True:
        y=random.randrange(1,n); c=random.randrange(1,n); m=128
        g=r=q=1
        while g==1:
            x=y
            for _ in range(r): y=(y*y+c)%n
            k=0
            while k<r and g==1:
                ys=y
                for _ in range(min(m,r-k)):
                    y=(y*y+c)%n; q=q*abs(x-y)%n
                g=math.gcd(q,n); k+=m
            r*=2
            if r> 1<<26: break
        if g==n:
            g=1
            while g==1:
                ys=(ys*ys+c)%n; g=math.gcd(abs(x-ys),n)
        if 1<g<n: return g
def factor(n, out):
    for p in range(2,100000):
        while n%p==0: out.append(p); n//=p
        if p*p>n: break
    stack=[n] if n>1 else []
    while stack:
        x=stack.pop()
        if x==1: continue
        if probprime(x): out.append(x); continue
        d=rho(x)
        stack+= [d, x//d]
    return sorted(out)
n=int(sys.argv[1])
print(factor(n,[]))

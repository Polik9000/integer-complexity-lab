# Independent recursive Pocklington prover (red team, own code).
import math, sys, random
sys.setrecursionlimit(10000)
exec(open('scratch/redteam/I/fact.py').read().split("n=int(sys.argv[1])")[0])
def isqrt_ceil(n):
    r=math.isqrt(n); return r if r*r==n else r+1
proven={}
def prove(N, depth=0):
    ind="  "*depth
    if N<2: raise ValueError
    if N < 10**10:
        # deterministic trial division
        if N<4: return N>=2
        if N%2==0: return False
        for p in range(3, math.isqrt(N)+1, 2):
            if N%p==0: return False
        return True
    fs=factor(N-1,[])
    # Collect prime powers
    from collections import Counter
    c=Counter(fs)
    # choose F: product of largest primes until F^2 > N
    primes=sorted(c, reverse=True)
    F=1; used=[]
    for p in primes:
        F*=p**c[p]; used.append(p)
        if F*F>N: break
    assert F*F>N, "not enough factored"
    assert (N-1)%F==0
    for p in used:
        assert prove(p, depth+1), f"factor {p} not prime"
        ok=False
        for base in range(2,1000):
            if pow(base,N-1,N)!=1: return False  # Fermat fails -> composite
            if math.gcd(pow(base,(N-1)//p,N)-1, N)==1:
                ok=True; break
        assert ok
    print(ind+f"PROVEN prime: {N}  (F has primes {used})")
    return True
N=int(sys.argv[1])
print(prove(N))

# Independent primality check for a_m: closed form, matrix Lucas U_n with different (P,Q), Miller-Rabin, trial division
import math, random, sys
def a_closed(m):
    t = 3**m; num = 2*t**4 - 4*t**3 - 3; assert num % 3 == 0; return num//3
def matmul(X, Y, N):
    return [[(X[0][0]*Y[0][0]+X[0][1]*Y[1][0])%N, (X[0][0]*Y[0][1]+X[0][1]*Y[1][1])%N],
            [(X[1][0]*Y[0][0]+X[1][1]*Y[1][0])%N, (X[1][0]*Y[0][1]+X[1][1]*Y[1][1])%N]]
def U(n, P, Q, N):  # [[P,-Q],[1,0]]^n = [[U_{n+1}, -Q U_n],[U_n, -Q U_{n-1}]]
    R = [[1,0],[0,1]]; B = [[P%N, (-Q)%N],[1,0]]
    while n:
        if n&1: R = matmul(R,B,N)
        B = matmul(B,B,N); n >>= 1
    return R[1][0]
def mr(n, k=64):
    if n % 2 == 0: return n == 2
    d, r = n-1, 0
    while d % 2 == 0: d//=2; r+=1
    rng = random.Random(12345)
    for _ in range(k):
        b = rng.randrange(2, n-1); x = pow(b,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True
def v3(n):
    v=0
    while n%3==0: n//=3; v+=1
    return v
def lucas_proof(N, avoid):
    h = v3(N+1); assert (3**h-1)**2 > N
    found = []
    for P in range(5, 60):
        for Q in (5, -5, 7, -7, 11, -11):
            if (P,Q) in avoid: continue
            D = P*P-4*Q
            if D == 0 or math.gcd(N, 2*abs(Q)*abs(D)) != 1: continue
            if U(N+1,P,Q,N) != 0: continue
            if math.gcd(U((N+1)//3,P,Q,N), N) == 1:
                found.append((P,Q))
                if len(found) >= 2: return h, found
    return h, found
for m in map(int, sys.argv[1:]):
    N = a_closed(m)
    assert N == 1 + 4*(3**m+1)*(1 + (3**m-3)//2*(3**(2*m-1)+1))
    h, f = lucas_proof(N, {(1,2),(1,3)})
    print(f"m={m} digits={len(str(N))} h={h} 3^h-1>sqrtN:{(3**h-1)**2>N} MR64={mr(N)} lucas_params={f}")

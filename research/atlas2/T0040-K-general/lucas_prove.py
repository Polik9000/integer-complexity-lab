"""T0040: elementary primality proof for N with N + 1 = 3^h * A, 3 not | A, 3^h - 1 > sqrt(N)  (README, Lemma P).
Find P, Q with gcd(N, 2*Q*D) = 1, D = P^2 - 4Q, such that in Z_N[x]/(x^2 - P x + Q) the x-coefficient U_n of x^n satisfies
U_{N+1} = 0 (mod N) and gcd(U_{(N+1)/3}, N) = 1. Then every prime p | N has 3^h | ord(alpha/beta) | p -+ 1, so p >= 3^h - 1
> sqrt(N), and N is prime.  Usage: python3 lucas_prove.py m [m ...]   (N = a_m of family_am.py)
"""
import sys, math
def a_of(m): return 1 + 4*(3**m + 1)*(1 + (3**m - 3)//2*(3**(2*m-1) + 1)), 3*m - 1
def mulmod(u, v, P, Q, N):          # (u0 + u1 x)(v0 + v1 x) with x^2 = P x - Q
    c0 = u[0]*v[0]; c1 = u[0]*v[1] + u[1]*v[0]; c2 = u[1]*v[1]
    return ((c0 - Q*c2) % N, (c1 + P*c2) % N)
def xpow(n, P, Q, N):
    r, b = (1, 0), (0, 1)
    while n:
        if n & 1: r = mulmod(r, b, P, Q, N)
        b = mulmod(b, b, P, Q, N); n >>= 1
    return r
def jacobi(a, n):
    a %= n; t = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): t = -t
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: t = -t
        a %= n
    return t if n == 1 else 0
def prove(N, h):
    M = N + 1; assert M % 3**h == 0 and (M // 3**h) % 3 != 0
    assert (3**h - 1)**2 > N, "3^h - 1 must exceed sqrt(N)"
    for P in range(1, 200):
        for Q in (-1, 1, 2, -2, 3, -3):
            D = P*P - 4*Q
            if D == 0 or math.gcd(N, 2*Q*D) != 1 or jacobi(D, N) != -1: continue
            U = xpow(M, P, Q, N)[1]
            if U != 0: return False, (P, Q, "U_{N+1} != 0: N is composite")
            V = xpow(M // 3, P, Q, N)[1]
            if math.gcd(V, N) == 1: return True, (P, Q)
    return None, "no parameters found"
if __name__ == "__main__":
  for m in map(int, sys.argv[1:]):
    N, h = a_of(m); ok, info = prove(N, h)
    print(f"m={m} h={h} N has {len(str(N))} decimal digits: {'PRIME (proved)' if ok else ok} {info}")

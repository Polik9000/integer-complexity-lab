"""Referee sanity checks of the path DP and of bound (A): F(a,b) >= C_*(a) + s(b)/sigma(a)."""
import numpy as np
from check_B import C, s, cstar, sigma, Ftable, NMAX

# 1) F(1,b) = s(b) (Lean F_one) and F(a,0) = C_*(a)
G = Ftable(1, 6561)
assert all(int(G[1][b]) == s(b) for b in range(6562)), "F_one mismatch"
print("F(1,b)=s(b) for b<=6561: OK")

# 2) (A) on a grid, plus eventual agreement C(a3^k+b)-3k = F(a,b) at the largest table k
viol = 0; tot = 0; agree = 0; agtot = 0; tight = 0
for a in range(1, 61):
    B = 400
    G = Ftable(a, B)
    cs = cstar(a)[0]; sg = sigma(a)
    for b in range(B+1):
        F = int(G[a][b]); tot += 1
        if F * sg < cs * sg + s(b):
            viol += 1; print("VIOLATION", a, b, F, cs, sg, s(b))
        if F * sg == cs * sg + s(b):
            tight += 1
        if b <= 40 and a <= 20:
            k = 0
            while a*3**(k+1) + b <= NMAX: k += 1
            agtot += 1
            if C(a*3**k + b) - 3*k == F: agree += 1
            else: print("no agreement at k=%d" % k, a, b, C(a*3**k+b)-3*k, F)
print(f"(A) grid a<=60,b<=400: {tot} pairs, {viol} violations, {tight} tight")
print(f"eventual agreement at max table k (a<=20,b<=40): {agree}/{agtot}")

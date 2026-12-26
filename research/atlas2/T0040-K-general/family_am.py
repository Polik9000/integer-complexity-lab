"""T0040 family a_m = 1 + 4(3^m+1)(1 + B_m(3^(2m-1)+1)), B_m = (3^m-3)/2.
a_m = -1 mod 3^(3m-1), A_m = (a_m+1)/3^(3m-1) = 2*3^m - 4, s(A_m) = 2m.
Prints an upper bound U for C(a_m) from an explicit expression (checked: value and number of ones), delta bound, and
whether a_m is a (probable) prime (Miller-Rabin prefilter only; the primality proofs are lucas_prove.py).
For prime a_m with s(A_m) >= floor(delta) + 3, T0040 Věta 1 gives K(N) >= 3m-1 and delta_st(N) < delta + 2.
Usage: python3 family_am.py mmax [--expr m]
"""
import sys, math, random
sys.setrecursionlimit(100000)
def s3(n):
    t = 0
    while n: t += n % 3; n //= 3
    return t
def three(e):                       # expression for 3^e, e >= 1
    return "*".join(["(1+1+1)"] * e)
memo = {}
def half(n):                        # expression for (3^n - 1)/2, n >= 1, by doubling and +1 steps
    if n in memo: return memo[n]
    if n == 1: r = "1"
    elif n == 2: r = "(1+1)*(1+1)"
    elif n % 2 == 0: r = f"({half(n//2)})*({three(n//2)}+1)"
    else: r = f"(1+1+1)*({half(n-1)})+1"
    memo[n] = r; return r
def expr_a(m):
    B = f"(1+1+1)*({half(m-1)})"
    return f"1+(1+1)*(1+1)*({three(m)}+1)*(1+{B}*({three(2*m-1)}+1))"
def value(e):                       # strict evaluation of + * ( ) 1 without eval
    pos = 0
    def P():
        nonlocal pos
        v = T()
        while pos < len(e) and e[pos] == '+': pos += 1; v += T()
        return v
    def T():
        nonlocal pos
        v = F()
        while pos < len(e) and e[pos] == '*': pos += 1; v *= F()
        return v
    def F():
        nonlocal pos
        if e[pos] == '1': pos += 1; return 1
        assert e[pos] == '('; pos += 1; v = P(); assert e[pos] == ')'; pos += 1; return v
    v = P(); assert pos == len(e); return v
def is_pp(n, rounds=40):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37) if n < 3.18e23 else [random.randrange(2, n - 1) for _ in range(rounds)]
    for b in bases:
        x = pow(b, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
if len(sys.argv) > 2 and sys.argv[2] == '--expr':
    print(expr_a(int(sys.argv[3]))); sys.exit()
random.seed(40)
for m in range(2, int(sys.argv[1]) + 1):
    a = 1 + 4*(3**m + 1)*(1 + (3**m - 3)//2*(3**(2*m-1) + 1)); h = 3*m - 1
    assert (a + 1) % 3**h == 0 and (a + 1) // 3**h == 2*3**m - 4
    e = expr_a(m); U = e.count('1'); assert value(e) == a
    d = U - 3*math.log(a, 3); A = 2*3**m - 4
    ok = s3(A) >= math.floor(d) + 3
    pr = is_pp(a)
    flag = "  <-- prime: K >= %d, delta_st < %.2f" % (h, d + 2) if pr and ok else ""
    print(f"m={m:3d} h={h:3d} U={U:4d} delta<={d:7.3f} s(A)={s3(A):3d} side={'ok' if ok else 'no'} prime={pr}{flag}", flush=True)

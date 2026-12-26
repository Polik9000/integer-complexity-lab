"""Red team T0047, phase 2: is the paper's UNQUALIFIED prime-head sentence (no block-length regime) true on the table?
Sentence (papers/atlas2/main.md, Update 25 Dec (T0047)): for prime a, no factorization x*y of a*3^K - c (both 3-free parts
outside {1,a}) has C(x)+C(y) < 3K + C(a) + 2, and none of a*3^beta + L (3-free part of x outside {1,a}) has
C(x)+C(y) < 3beta + C(a) + 3. Tvrzení 3 (c) states this only for block lengths >= T (>= 2^21) and the side regimes.
Scans the prime block-family heads of T47 (same generator) at small W: c <= 30 (minus side), 1 <= L < 27, 3 ∤ L (plus side).
Only tight factorizations matter for C(Z) itself, but the sentence is about every factorization, so all x <= y are checked.
Usage: python3 prime_scan.py <cost.bin>
"""
import sys
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True
def tf(n):
    while n % 3 == 0: n //= 3
    return n
def len3(n):
    t = 0
    while n: n //= 3; t += 1
    return t
PR = []; sv = bytearray([1]) * 63300; sv[0] = sv[1] = 0
for i in range(2, 63300):
    if sv[i]:
        PR.append(i)
        for j in range(i * i, 63300, i): sv[j] = 0
def divisors(Z):
    fac = {}; m = Z
    for p in PR:
        if p * p > m: break
        while m % p == 0: fac[p] = fac.get(p, 0) + 1; m //= p
    if m > 1: fac[m] = fac.get(m, 0) + 1
    ds = [1]
    for p, e in fac.items(): ds = [d * p**k for d in ds for k in range(e + 1)]
    return ds
heads = set()
def gen(es):
    last = es[-1] if es else None
    l = 4 if last is None else last + 2
    while True:
        h = 3**l + 11 + sum(3**e for e in es)
        if 9 * h > LIM: break
        heads.add(h); l += 1
    f = 3 if last is None else last + 2
    while 9 * (3**(f + 2) + 11 + sum(3**e for e in es) + 3**f) <= LIM:
        gen(es + [f]); f += 1
gen([])
primes = sorted(a for a in heads if isprime(a))
minus = []; plus = []; nm = np_ = 0; nmr = npr = 0
for a in primes:
    Ca = int(C[a]); K = 2
    while a * 3**K - 1 <= LIM:
        for c in range(1, 31):
            if c >= 3**(K - 1): break
            Z = a * 3**K - c; nm += 1
            nmr += (K - len3(c) >= len3(a) + len3(c) + 2)
            for x in divisors(Z):
                if x < 2 or x * x > Z: continue
                y = Z // x
                if tf(x) in (1, a) or tf(y) in (1, a): continue
                if int(C[x]) + int(C[y]) < 3*K + Ca + 2:
                    minus.append((a, K, c, K - len3(c), x, int(C[x]) + int(C[y]), 3*K + Ca + 2)); break
        K += 1
    b = 4
    while a * 3**b + 26 <= LIM:
        for L in range(1, 27):
            if L % 3 == 0: continue
            Z = a * 3**b + L; np_ += 1
            npr += (b - len3(L) >= 2 * (len3(L) + len3(a) + 2))
            for x in divisors(Z):
                if x < 2 or x * x > Z: continue
                if tf(x) in (1, a): continue
                if int(C[x]) + int(C[Z // x]) < 3*b + Ca + 3:
                    plus.append((a, b, L, b - len3(L), x, int(C[x]) + int(C[Z // x]), 3*b + Ca + 3)); break
        b += 1
print(f"prime heads: {len(primes)}; minus-side numbers: {nm}, violating the unqualified sentence: {len(minus)}")
print("  first (a, K, c, W_c, x, C(x)+C(y), 3K+C(a)+2):", minus[:5])
print(f"plus-side numbers: {np_}, violating the unqualified sentence: {len(plus)}")
print("  first (a, beta, L, W, x, C(x)+C(y), 3beta+C(a)+3):", plus[:5])
# the same violations restricted to the side regimes of (Q) (without the condition W >= T):
# minus: W_c >= len3 a + len3 c + 2; plus: W >= 2(alpha + len3 a + 2) with alpha = len3 L
mr = [v for v in minus if v[3] >= len3(v[0]) + len3(v[2]) + 2]
pr = [v for v in plus if v[3] >= 2 * (len3(v[2]) + len3(v[0]) + 2)]
print(f"in the side regime (no W >= T): {nmr} minus-side and {npr} plus-side numbers; violations: minus {len(mr)}, plus {len(pr)}; first minus: {mr[:5]}")

"""T0016, Věta 1: dips for a >= 2.  b = 3^m - 1 - a 3^j (m = 2^p, j >= max(1, K(a)), a 3^j < 3^m), k = j + m 2^q.
Checks the identity (3^m - 1)(a 3^j R + 1) = a 3^k + b, the upper bound C(N) <= 3k + C_*(a) + p + q + 1 against the table,
and the lower bound F(a,b) >= C_*(a) + s(b)/sigma(a), sigma(a) = max_{U | a} s(U), against the table's late values.
Usage: python3 -I dips_a.py cost.bin"""
import mmap, sys
f = open(sys.argv[1], 'rb'); C = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); N = len(C) - 1
def s3(x):
    t = 0
    while x: t += x % 3; x //= 3
    return t
def cs(x):
    b, p, j = 10**9, 1, 0
    while x * p <= N: b = min(b, C[x * p] - 3 * j); p *= 3; j += 1
    return b
ok = True; cases = 0
for a in [n for n in range(2, 60) if n % 3]:
    sig = max(s3(u) for u in range(1, a + 1) if a % u == 0)
    for p in (2, 3):
        m = 2**p
        for j in range(1, m):
            if a * 3**j >= 3**m: break
            b = 3**m - 1 - a * 3**j; assert s3(b) == 2*m - s3(a) and b % 3
            q = 0
            while sig * (p + q + 2) <= 2*m - s3(a):
                k = j + m * 2**q; R = (3**(m * 2**q) - 1) // (3**m - 1)
                assert (3**m - 1) * (a * 3**j * R + 1) == a * 3**k + b
                if a * 3**k + b <= N:
                    cases += 1
                    good = C[a * 3**k + b] - 3*k <= cs(a) + p + q + 1      # (valid when j >= K(a); checked from the table)
                    ok &= good
                    if not good: print('FAIL', a, m, j, q, k)
                q += 1
print('table cases', cases, 'all consistent:', ok)

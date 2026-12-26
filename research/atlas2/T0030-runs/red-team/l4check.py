import numpy as np, sys
TAB = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
NMAX = len(TAB) - 1
AMAX = int(sys.argv[2])
C = np.array(TAB[:AMAX*AMAX+10], dtype=np.int64)
def Cs(m):
    best = 10**9; j = 0; p = m
    while p <= NMAX:
        v = int(TAB[p]) - 3*j
        best = min(best, v); j += 1; p *= 3
    return best
def s3(n):
    t = 0
    while n: t += n % 3; n //= 3
    return t
def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
csc = {}
def CS(m):
    if m not in csc: csc[m] = Cs(m)
    return csc[m]
bad = 0; tight_lo = 0; total = 0; tight_hi = 0
for a in range(2, AMAX+1):
    if a % 3 == 0: continue
    divs = divisors(a)
    F = {}
    for A in divs:   # ascending
        arr = np.zeros(a, dtype=np.int64)
        arr[0] = CS(A)
        for B in range(1, a):
            # add x: C(x) + arr[B-x], x = 1..B
            best = int((C[1:B+1] + arr[B-1::-1][:B]).min())
            # multiply by d = 3^r u, d>=2, d|B, u|A
            for d in divisors(B):
                if d < 2: continue
                r = 0; u = d
                while u % 3 == 0: u //= 3; r += 1
                if A % u: continue
                v = int(C[d]) - 3*r + F[A//u][B//d] if u > 1 else int(C[d]) - 3*r + arr[B//d]
                if v < best: best = v
            arr[B] = best
        F[A] = arr
    g = min([CS(d) + CS(a//d) - CS(a) for d in divs if 1 < d < a], default=10**6)
    for x in range(1, a):
        total += 1
        f = int(F[a][x]); lo = CS(a) + min(s3(x), g); hi = CS(a) + s3(x)
        if not (lo <= f <= hi):
            bad += 1
            if bad < 20: print("VIOLATION", a, x, f, lo, hi, g)
        if f == lo and lo < hi: tight_lo += 1
        if f < hi: tight_hi += 1
print("checked pairs", total, "violations", bad, "lower-bound-tight with lo<hi", tight_lo, "F<Cs+s:", tight_hi)
F1 = None

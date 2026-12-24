"""Red team V: independent check of Věta 4 (path theorem) of T0041 on the exact table C(n), n <= 4e9.
For N = H*3^beta + L (L < 3^alpha, alpha minimal = len3(L)), lambda = len3(H), W = beta - alpha, D = delta(N),
with hypotheses W >= alpha + lambda and W > D/3 + 2, explore ALL tight decompositions at every node reached by
inheriting steps (so every optimal expression's block path is covered), and check each assertion of the theorem:
  sums: small summand x <= 2*3^{delta(Z)/3} (searched up to a larger bound), x < 3^beta_i; x <= L_i -> (+) child;
        else (S): y = H_i 3^beta_i - c, s(y) >= 2 W_c, W_c = beta_i - len3(c) >= W - D/3 - 2.
  products x <= y, x = 3^r u: 3^r < 3^beta_i, r < alpha_i (if L_i > 0), u <= sqrt(N) <= 3^W; u | H_i -> x | L_i and
        child (H_i/u, beta_i - r, L_i/x) equals y; else (P): s(u)s(y) >= W - alpha - lambda - 2.
  defects: delta(Z_i) - delta(Z_{i+1}) = delta(x_i) on (x), > 0 on (+).
Heads: random (dense and sparse), seed 7.  Usage: python3 pathcheck.py <cost.bin> NSAMPLES
"""
import sys, math, random
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
NS = int(sys.argv[2])
L3 = math.log(3)
def c(n): return int(C[n])
def dl(n): return c(n) - 3 * math.log(n) / L3
def s3(n):
    t = 0
    while n: t += n % 3; n //= 3
    return t
def len3(n):
    t = 0
    while n: t += 1; n //= 3
    return t
def clog3(x):
    t, p = 0, 1
    while p < x: p *= 3; t += 1
    return t
P = []; sv = bytearray([1]) * 63300
for i in range(2, 63300):
    if sv[i]:
        P.append(i)
        for j in range(i * i, 63300, i): sv[j] = 0
def divisors(Z):
    fac = {}; m = Z
    for p in P:
        if p * p > m: break
        while m % p == 0: fac[p] = fac.get(p, 0) + 1; m //= p
    if m > 1: fac[m] = fac.get(m, 0) + 1
    ds = [1]
    for p, e in fac.items(): ds = [d * p**k for d in ds for k in range(e + 1)]
    return ds
_dst = {}
def dst(A):
    if A not in _dst:
        best = 99; j = 0
        while 3**j * A <= LIM:
            best = min(best, c(3**j * A) - 3*j); j += 1
        _dst[A] = (best - 3*math.log(A)/L3, j - 1)
    return _dst[A]
slacks = []
fails = []; stats = {'N': 0, 'nodes': 0, 'dno': 0, 'S': 0, 'P': 0, 'sums': 0, 'prods': 0}
convex = []
def fail(*a):
    fails.append(a)
    if len(fails) < 20: print("FAIL", *a)

def explore(N, H0, beta0, L0, alpha0, lam, W, D):
    stack = [(H0, beta0, L0, 0.0, 0)]   # (H_i, beta_i, L_i, sum of delta(x_i) over (x), depth)
    seen = set(); endtypes = set()
    while stack:
        H, beta, L, sx, dep = stack.pop()
        if (H, beta, L) in seen: continue
        seen.add((H, beta, L)); stats['nodes'] += 1
        alpha = beta - W
        Z = H * 3**beta + L; cz = c(Z); dz = dl(Z)
        if dl(N) + 1e-9 < dz + sx: fail("defect accounting", N, H, beta, L)
        if L == 0: endtypes.add('dno'); stats['dno'] += 1; continue
        # sums: search well beyond the Lemma-3 bound to catch violations
        bound = int(2 * 3**(dz / 3))
        for x in range(1, min(Z // 2, 4 * bound + 60) + 1):
            y = Z - x
            if c(x) + c(y) != cz: continue
            stats['sums'] += 1
            if x > 2 * 3**(dz / 3) + 1e-9: fail("Lemma3 bound", N, Z, x)
            if x >= 3**beta: fail("x >= 3^beta", N, Z, x)
            if x <= L:
                if not dl(Z) > dl(y): fail("(+) defect not decreasing", N, Z, x)
                stack.append((H, beta, L - x, sx, dep + 1))
            else:
                cc = x - L
                if y != H * 3**beta - cc: fail("S form", N, Z, x)
                Wc = beta - len3(cc)
                if s3(y) < 2 * Wc: fail("S digit sum", N, Z, x)
                if Wc < W - D / 3 - 2 - 1e-9: fail("S Wc bound", N, Z, x, Wc)
                endtypes.add('S'); stats['S'] += 1
                ds_, jm = dst(H); slacks.append(('S', dl(y) - ds_ - math.log2(max(Wc,1)), N, H, beta, L, x, Wc >= len3(H) + len3(cc) + 2, jm))
                convex.append(('S', N, H0, beta0, L0, H, beta, L, x, dep))
        for x in divisors(Z):
            if x < 2 or x * x > Z: continue
            y = Z // x
            if c(x) + c(y) != cz: continue
            stats['prods'] += 1
            r = 0; u = x
            while u % 3 == 0: u //= 3; r += 1
            if r >= beta: fail("r >= beta", N, Z, x)
            if L > 0 and r >= alpha: fail("r >= alpha_i", N, Z, x)
            if u * u > N or u > 3**W: fail("u bound", N, Z, x)
            if H % u == 0:
                if L % x: fail("x !| L", N, Z, x)
                ch = (H // u, beta - r, L // x)
                if ch[0] * 3**ch[1] + ch[2] != y: fail("child value", N, Z, x)
                if ch[2] >= 3**(ch[1] - W): fail("child tail too long", N, Z, x)
                if abs(dl(Z) - dl(y) - dl(x)) > 1e-9: fail("(x) defect identity", N, Z, x)
                stack.append((ch[0], ch[1], ch[2], sx + dl(x), dep + 1))
            else:
                if s3(u) * s3(y) < W - alpha0 - lam - 2: fail("P bound", N, Z, x)
                if s3(u) * s3(y) < 2 * W - 2 * clog3(u): fail("Lemma2 bound at P", N, Z, x)
                endtypes.add('P'); stats['P'] += 1
                ds_, jm = dst(H); slacks.append(('P', dl(x) + dl(y) - ds_ - math.log2(W), N, H, beta, L, x, alpha >= 1 and W >= alpha + len3(H) + 2, jm))
                convex.append(('P', N, H0, beta0, L0, H, beta, L, x, dep))
    return endtypes

random.seed(7)
done = 0; Nwith = {'only_dno': 0, 'some_conv': 0}; conv_heads = {}
tries = 0
while done < NS and tries < 50 * NS:
    tries += 1
    kind = random.random()
    lam = random.randint(1, 7)
    if kind < 0.5:   # dense: random head
        H = random.randrange(3**(lam - 1), 3**lam)
    else:            # sparse: few nonzero digits
        H = 3**(lam - 1)
        for _ in range(random.randint(0, 2)): H += random.choice([1, 2]) * 3**random.randrange(0, lam - 1) if lam > 1 else 0
        if len3(H) != lam: continue
    alpha = random.randint(0, 4)
    L = random.randrange(3**(alpha - 1), 3**alpha) if alpha > 0 else 0
    if alpha > 0 and len3(L) != alpha: continue
    beta = random.randint(alpha + alpha + lam, 21)
    W = beta - alpha
    N = H * 3**beta + L
    if N > LIM or N < 2: continue
    D = dl(N)
    if not (W >= alpha + lam and W > D / 3 + 2): continue
    done += 1; stats['N'] += 1
    et = explore(N, H, beta, L, alpha, lam, W, D)
    if et <= {'dno'}: Nwith['only_dno'] += 1
    else:
        Nwith['some_conv'] += 1; conv_heads[H] = conv_heads.get(H, 0) + 1
print("stats", stats); print("N with only dno ends:", Nwith['only_dno'], " N with some conversion node:", Nwith['some_conv'])
print("failures:", len(fails))
multi = [h for h in conv_heads if s3(h) > 1 or h % 3 == 0]
print("heads with conversions:", len(conv_heads), " of which not a power of 3:", len([h for h in conv_heads if h != 3**(len3(h)-1)]))
for t in convex[:15]: print("  conv", t)
nonpow = [t for t in convex if t[5] != 3**(len3(t[5]) - 1)]
print("conversion nodes whose node-head is not a power of 3:", len(nonpow))
for t in nonpow[:15]: print("  conv*", t)

for typ in ('S', 'P'):
    for reg in (False, True):
        sel = [t for t in slacks if t[0] == typ and t[3] > 1 and (t[7] or not reg)]
        if sel:
            m = min(sel, key=lambda t: t[1])
            print(f"{typ} conversions with H_m>1{' in RA/RP regime' if reg else ''}: {len(sel)}, min slack (no theta, kappa=0) = {m[1]:.4f} at {m[2:]}")
        else: print(typ, "none", reg)
sel = [t for t in slacks if t[3] == 1]
if sel: print("H_m = 1 conversions:", len(sel), "min slack", min(t[1] for t in sel))

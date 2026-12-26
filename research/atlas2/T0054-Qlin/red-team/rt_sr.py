"""Red team T0054: which side-regime (Q-) violations of the reverse search are relevant to (Q_lin)?

Same search as revsearch.py (same moduli, same tails, same certificate test; code copied, not imported), but
  - for every head it records the largest W among violations IN THE SIDE REGIME (revsearch.py records only the largest W
    overall, so a side-regime violation with the same W but a shorter tail can be missed);
  - for heads with a side-regime minus violation it reports: certified unstable (Delta_obs >= 1 from the table),
    s(b) <= 2 with b = (a+1)/3 (then a is not in P_ell of T0053), and the rest ("relevant": in P_ell, no drop found).
Usage: python3 rt_sr.py <cost.bin> <repo_root> <ell_lo> <ell_hi> <EMAX> <SMAX> <DMAX>
"""
import sys, os, math, time
PATH, REPO = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(REPO, 'research', 'atlas2', 'T0050-Q-long'))
import qlib, ub
from qlib import C, len3, tf
L0, L1, EMAX, SMAX, DMAX = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7])
LIM = qlib.load(PATH)
LOG3 = math.log(3)
t0 = time.time()
HIall = 3 ** (L1 + 1)
sieve = bytearray([1]) * HIall
sieve[0:2] = b'\x00\x00'
for p in range(2, int(HIall ** 0.5) + 1):
    if sieve[p]:
        sieve[p * p::p] = bytearray(len(range(p * p, HIall, p)))


def cost(n):
    return C(n) if n <= LIM else ub.UB(n)


blocks = {}
for e in range(1, EMAX + 1):
    for num in (3 ** e + 1, 3 ** e - 1):
        for q in (1, 2, 4, 8):
            if num % q == 0:
                b = num // q
                if b >= 2 and b % 3:
                    blocks[b] = None
for b in list(blocks):
    blocks[b] = cost(b)
B = sorted(blocks)
mods = {}
for s in [s for s in range(1, SMAX + 1) if s % 3]:
    cs = C(s) if s > 1 else 0
    for i, b1 in enumerate(B):
        for M, cst in [(s * b1, cs + blocks[b1])] + [(s * b1 * b2, cs + blocks[b1] + blocks[b2]) for b2 in B[i:]]:
            if M >= 2 and cst - 3 * math.log(M) / LOG3 <= DMAX and (M not in mods or mods[M] > cst):
                mods[M] = cst
best_sr = {}
best_any = {}
for ell in range(L0, L1 + 1):
    LO, HI = 3 ** ell, 3 ** (ell + 1)
    for M, cM in mods.items():
        kmin, kmax = ell + 2, len3(LIM * M // LO) + 1
        if kmax < kmin:
            continue
        inv3 = pow(3, -1, M)
        inv3k = pow(inv3, kmin, M)
        for K in range(kmin, kmax + 1):
            p3 = 3 ** K
            for side in ('minus', 'plus'):
                for c in (1, 2, 4, 5):
                    W = K - len3(c)
                    a0 = (c * inv3k) % M if side == 'minus' else (-c * inv3k) % M
                    amax = min(HI - 1, (LIM * M + (c if side == 'minus' else -c)) // p3)
                    if amax < LO:
                        continue
                    a = a0 + ((LO - a0 + M - 1) // M) * M if a0 < LO else a0
                    while a <= amax:
                        if a % 3 == 2 and sieve[a] and W >= len3(a):
                            Z = a * p3 - c if side == 'minus' else a * p3 + c
                            r = Z // M
                            if 2 <= r <= LIM:
                                bound = 3 * K + C(a) + (2 if side == 'minus' else 3)
                                if cM + C(r) < bound:
                                    x, y = min(M, r), max(M, r)
                                    okf = (tf(x) not in (1, a) and tf(y) not in (1, a)) if side == 'minus' else tf(x) not in (1, a)
                                    if okf:
                                        la = len3(a)
                                        sr = (W >= la + len3(c) + 2) if side == 'minus' else (W >= 2 * (len3(c) + la + 2))
                                        k = (side, a)
                                        best_any[k] = max(best_any.get(k, -1), W)
                                        if sr:
                                            best_sr[k] = max(best_sr.get(k, -1), W)
                        a += M
            inv3k = inv3k * inv3 % M
print(f"# search done {time.time() - t0:.1f}s")


def s3(n):
    t = 0
    while n:
        t += n % 3
        n //= 3
    return t


print("# ell side  n_SR(all c)  unstable(cert.)  s(b)<=2(not in P_ell)  relevant  maxW_relevant  maxW_SR  relevant heads (a:W, first 8)")
for ell in range(L0, L1 + 1):
    LO, HI = 3 ** ell, 3 ** (ell + 1)
    for side in ('minus', 'plus'):
        hs = sorted((a, W) for (s, a), W in best_sr.items() if s == side and LO <= a < HI)
        uns = [a for a, W in hs if C(a) > qlib.cstar_obs(a)[0]]
        sb = [a for a, W in hs if s3((a + 1) // 3) <= 2]
        rel = [(a, W) for a, W in hs if a not in uns and a not in sb]
        mxr = max((W for a, W in rel), default=0)
        mx = max((W for a, W in hs), default=0)
        print(f"  {ell:3d} {side:5s} {len(hs):6d} {len(uns):12d} {len(sb):14d} {len(rel):14d} {mxr:10d} {mx:9d}   "
              + " ".join(f"{a}:{W}" for a, W in sorted(rel, key=lambda t: -t[1])[:8]))
# also: share of heads with any violation that are certified unstable (all sides, W >= ell+1)
for side in ('minus', 'plus'):
    hs = [a for (s, a) in best_any if s == side]
    uns = sum(1 for a in hs if C(a) > qlib.cstar_obs(a)[0])
    print(f"# {side}: heads with a certified violation at W >= ell+1: {len(hs)}, of which certified unstable: {uns}")
print(f"# total {time.time() - t0:.1f}s")

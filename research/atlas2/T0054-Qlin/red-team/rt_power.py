"""Red team T0054: power of the pre-registered predictions and base rate of certified unstable heads.

(1) Same candidate enumeration as revsearch.py (code copied), but it only COUNTS evaluated candidates
    (a prime, a = 2 mod 3, W >= len3(a), 2 <= r <= LIM) that fall into the windows of the predictions:
      P2 window: W >= 2 ell;   P3 window: W >= 3.5 ell + 4;   P4 window: plus side, W >= 2 (len3 L + len3 a + 2);
    and the number of distinct heads with at least one evaluated candidate there.
(2) Base rate: share of primes a = 2 (mod 3) of each level that are certified unstable from the table
    (min_j C(3^j a) - 3j < C(a) over 3^j a <= LIM), and share with s(b) <= 2.
Usage: python3 rt_power.py <cost.bin> <repo_root> <ell_lo> <ell_hi> <EMAX> <SMAX> <DMAX>
"""
import sys, os, math, time
import numpy as np
PATH, REPO = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(REPO, 'research', 'atlas2', 'T0050-Q-long'))
import qlib, ub
from qlib import C, len3
L0, L1, EMAX, SMAX, DMAX = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), float(sys.argv[7])
LIM = qlib.load(PATH)
T = np.memmap(PATH, dtype=np.uint8, mode='r')
LOG3 = math.log(3)
t0 = time.time()
HIall = 3 ** (L1 + 1)
sieve = bytearray([1]) * HIall
sieve[0:2] = b'\x00\x00'
for p in range(2, int(HIall ** 0.5) + 1):
    if sieve[p]:
        sieve[p * p::p] = bytearray(len(range(p * p, HIall, p)))
blocks = {}
for e in range(1, EMAX + 1):
    for num in (3 ** e + 1, 3 ** e - 1):
        for q in (1, 2, 4, 8):
            if num % q == 0:
                b = num // q
                if b >= 2 and b % 3:
                    blocks[b] = None
for b in list(blocks):
    blocks[b] = C(b) if b <= LIM else ub.UB(b)
B = sorted(blocks)
mods = {}
for s in [s for s in range(1, SMAX + 1) if s % 3]:
    cs = C(s) if s > 1 else 0
    for i, b1 in enumerate(B):
        for M, cst in [(s * b1, cs + blocks[b1])] + [(s * b1 * b2, cs + blocks[b1] + blocks[b2]) for b2 in B[i:]]:
            if M >= 2 and cst - 3 * math.log(M) / LOG3 <= DMAX and (M not in mods or mods[M] > cst):
                mods[M] = cst
print("# ell  evaluated  P2win(minus/plus) [heads]   P3win(minus/plus) [heads]   P4win(plus) [heads]")
for ell in range(L0, L1 + 1):
    LO, HI = 3 ** ell, 3 ** (ell + 1)
    n_all = 0
    cnt = {k: 0 for k in ('P2m', 'P2p', 'P3m', 'P3p', 'P4')}
    hd = {k: set() for k in cnt}
    for M in mods:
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
                                n_all += 1
                                sd = 'm' if side == 'minus' else 'p'
                                if W >= 2 * ell:
                                    cnt['P2' + sd] += 1
                                    hd['P2' + sd].add(a)
                                if W >= 3.5 * ell + 4:
                                    cnt['P3' + sd] += 1
                                    hd['P3' + sd].add(a)
                                if side == 'plus' and W >= 2 * (len3(c) + len3(a) + 2):
                                    cnt['P4'] += 1
                                    hd['P4'].add(a)
                        a += M
            inv3k = inv3k * inv3 % M
    print(f"  {ell:3d} {n_all:9d}   {cnt['P2m']}/{cnt['P2p']} [{len(hd['P2m'])}/{len(hd['P2p'])}]"
          f"   {cnt['P3m']}/{cnt['P3p']} [{len(hd['P3m'])}/{len(hd['P3p'])}]   {cnt['P4']} [{len(hd['P4'])}]", flush=True)
print(f"# enumeration {time.time() - t0:.1f}s")

# (2) base rate of certified unstable heads and of s(b) <= 2
print("# ell  primes(a=2 mod 3)  certified unstable  share   s(b)<=2")
sv = np.frombuffer(bytes(sieve), dtype=np.uint8)
for ell in range(L0, L1 + 1):
    LO, HI = 3 ** ell, 3 ** (ell + 1)
    a = np.arange(LO, HI, dtype=np.int64)
    a = a[(a % 3 == 2) & (sv[LO:HI] == 1)]
    Ca = T[a].astype(np.int64)
    best = Ca.copy()
    j, n = 1, a * 3
    while True:
        m = n <= LIM
        if not m.any():
            break
        v = np.full(a.shape, 10 ** 6, dtype=np.int64)
        v[m] = T[n[m]].astype(np.int64) - 3 * j
        best = np.minimum(best, v)
        j += 1
        n = n * 3
    uns = int((best < Ca).sum())
    b = (a + 1) // 3
    s = np.zeros_like(b)
    bb = b.copy()
    while (bb > 0).any():
        s += bb % 3
        bb //= 3
    print(f"  {ell:3d} {len(a):9d} {uns:12d}   {uns / len(a):.3f}   {int((s <= 2).sum())}")
print(f"# total {time.time() - t0:.1f}s")

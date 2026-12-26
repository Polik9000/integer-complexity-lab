"""T0054 reverse search for long (Q) violations at prime heads a = 2 (mod 3) (construction attempt).

A violation of (Q) at the head a is certified by an upper bound C(x) + C(y) < bound, with the exact C(a) from the EXP-0011 table.
Instead of scanning heads we fix a cheap modulus M = s * b1 [* b2], with blocks
b in {3^e+1, 3^e-1, (3^e+-1)/2, (3^e+-1)/4, (3^e+-1)/8} (e <= EMAX, 3 does not divide b) and a small multiplier s <= SMAX
(3 does not divide s, cost C(s)), keeping only M with cost_ub(M) - 3 log3 M <= DMAX. We then solve for the heads a with
    minus side:  M | a 3^K - c,      plus side:  M | a 3^K + L,      c, L in {1, 2, 4, 5}.
Z = M r. If r <= LIM, then cost_ub(M) + C(r) is an explicit upper bound on C(x) + C(y) for the factorization {M, r}.
Only segments with W >= len3(a) (= ell + 1) are searched (W = K - len3(c)).

Coverage (what is NOT searched): cofactors r > LIM, moduli with more than two blocks or defect > DMAX, other tails c,
factorizations whose cheap factor is not of the listed shapes. "No violation found" therefore says nothing about (Q).

Usage: python3 revsearch.py <cost.bin> <ell_lo> <ell_hi> <EMAX> <SMAX> <DMAX> [out.json]
  levels ell_lo..ell_hi inclusive (heads 3^ell <= a < 3^(ell+1), primes a = 2 mod 3).
"""
import sys, os, math, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'T0050-Q-long'))
import qlib, ub
from qlib import C, len3, tf

PATH = sys.argv[1]
L0, L1, EMAX, SMAX, DMAX = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
OUT = sys.argv[7] if len(sys.argv) > 7 else None
LIM = qlib.load(PATH)
LOG3 = math.log(3)
t0 = time.time()
HIall = 3 ** (L1 + 1)
assert HIall <= LIM
# sieve of primes below HIall
sieve = bytearray([1]) * HIall
sieve[0:2] = b'\x00\x00'
for p in range(2, int(HIall ** 0.5) + 1):
    if sieve[p]:
        sieve[p * p::p] = bytearray(len(range(p * p, HIall, p)))
print(f"# sieve to {HIall} done {time.time()-t0:.1f}s", flush=True)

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
smalls = [s for s in range(1, SMAX + 1) if s % 3]
mods = {}
def add(M, cst):
    if M < 2:
        return
    if cst - 3 * math.log(M) / LOG3 <= DMAX and (M not in mods or mods[M] > cst):
        mods[M] = cst
for s in smalls:
    cs = C(s) if s > 1 else 0
    for i, b1 in enumerate(B):
        add(s * b1, cs + blocks[b1])
        for b2 in B[i:]:
            add(s * b1 * b2, cs + blocks[b1] + blocks[b2])
print(f"# blocks {len(B)}  moduli {len(mods)}  setup {time.time()-t0:.1f}s", flush=True)

TAILS = (1, 2, 4, 5)
SIDES = ('minus', 'plus')
viol = []
best = {}      # (side, a) -> max certified W (W >= len3(a))
checked = 0
for ell in range(L0, L1 + 1):
    LO, HI = 3 ** ell, 3 ** (ell + 1)
    tl = time.time()
    for M, cM in mods.items():
        # K >= ell + 2 (W >= ell + 1 with len3(c) = 1) and r = Z/M <= LIM with a >= LO
        kmin = ell + 2
        kmax = len3(LIM * M // LO) + 1
        if kmax < kmin:
            continue
        inv3k = pow(pow(3, -1, M), kmin, M)
        inv3 = pow(3, -1, M)
        for K in range(kmin, kmax + 1):
            p3 = 3 ** K
            for side in SIDES:
                for c in TAILS:
                    W = K - len3(c)
                    a0 = (c * inv3k) % M if side == 'minus' else (-c * inv3k) % M
                    amax = min(HI - 1, (LIM * M + (c if side == 'minus' else -c)) // p3)
                    if amax < LO:
                        continue
                    a = a0 + ((LO - a0 + M - 1) // M) * M if a0 < LO else a0
                    while a <= amax:
                        checked += 1
                        if a % 3 == 2 and sieve[a] and W >= len3(a):
                            Z = a * p3 - c if side == 'minus' else a * p3 + c
                            r = Z // M
                            if 2 <= r <= LIM:
                                Ca = C(a)
                                bound = 3 * K + Ca + (2 if side == 'minus' else 3)
                                tot = cM + C(r)
                                if tot < bound:
                                    x, y = min(M, r), max(M, r)
                                    okf = (tf(x) not in (1, a) and tf(y) not in (1, a)) if side == 'minus' else tf(x) not in (1, a)
                                    if okf:
                                        key = (side, a)
                                        if W > best.get(key, -1):
                                            best[key] = W
                                            la = len3(a)
                                            sr = (W >= la + len3(c) + 2) if side == 'minus' else (W >= 2 * (len3(c) + la + 2))
                                            viol.append(dict(side=side, a=a, ell=la - 1, K=K, c=c, W=W, M=M, r=r, cost=tot,
                                                             bound=bound, Ca=Ca, side_regime=sr))
                        a += M
            inv3k = inv3k * inv3 % M
    print(f"# ell={ell} done {time.time()-tl:.1f}s", flush=True)
print(f"# candidates checked {checked}  time {time.time()-t0:.1f}s", flush=True)

# summary per level and side
print("# ell side  heads   maxW  maxW/ell  share(W>=ell+1) share(W>=1.5ell) share(W>=2ell) share(W>=2.5ell) share(W>=3ell) n_side_regime")
for ell in range(L0, L1 + 1):
    LO, HI = 3 ** ell, 3 ** (ell + 1)
    nheads = sum(1 for a in range(LO + ((2 - LO) % 3), HI, 3) if sieve[a])
    for side in SIDES:
        Ws = [W for (s, a), W in best.items() if s == side and LO <= a < HI]
        mx = max(Ws) if Ws else 0
        def share(A):
            return sum(1 for W in Ws if W >= A * ell) / nheads
        nsr = len(set(d['a'] for d in viol if d['side'] == side and d['ell'] == ell and d['side_regime']))
        print(f"  {ell:3d} {side:5s} {nheads:7d} {mx:5d} {mx/ell:8.2f}  {len(Ws)/nheads:.5f}        {share(1.5):.5f}          "
              f"{share(2):.5f}        {share(2.5):.6f}         {share(3):.6f}      {nsr}")
# top violations by W/ell
top = sorted(viol, key=lambda d: (d['W'] / d['ell'], d['W']), reverse=True)
seen = set()
print("# top violations (one per head and side, largest W/ell first)")
n = 0
for d in top:
    k = (d['side'], d['a'])
    if k in seen or best[k] != d['W']:
        continue
    seen.add(k)
    print(f"  {d['side']:5s} a={d['a']} ell={d['ell']} C(a)={d['Ca']} K={d['K']} c={d['c']} W={d['W']} W/ell={d['W']/d['ell']:.2f} "
          f"M={d['M']} r={d['r']} cost={d['cost']} bound={d['bound']} side_regime={d['side_regime']}")
    n += 1
    if n >= 40:
        break
if OUT:
    json.dump(viol, open(OUT, 'w'))

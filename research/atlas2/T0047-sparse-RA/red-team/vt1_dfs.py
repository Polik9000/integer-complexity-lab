"""Red team T0047, phase 1: independent check of Věta 1 (path theorem for a block of twos) on the EXP-0011 table.

Written without reading check_path.py's logic beyond its docstring. Differences from check_path.py:
  * ALL paths are followed (depth-first over every tight decomposition of every node), not random ones;
  * roots are enumerated exhaustively on a grid (H <= HMAX, c <= CMAX, every K), plus a seeded random set of larger heads;
  * tight sums are enumerated exhaustively for x <= min(Z//2, XCAP) (vectorised), so the bound x <= 2*3^(delta(Z)/3) is
    tested independently far beyond its value; for x > XCAP completeness rests on the Lean lemma tight_sum_small
    (3 len3 x <= delta + 4), which bounds x by ~3^4.7 << XCAP in this range;
  * both orientations of every tight product are tried (larger factor inheriting is counted separately);
  * the (c) margin is computed in telescoped form: sum over sum-steps of [C(x) - 3 log3(Z_i/Z_(i+1)) - 0.93]; product steps
    contribute exactly 0 because delta is additive on tight products (Lemma 3 of T0041), so no float cancellation.
Checked at every node of every path from every root Y = H*3^K - c with W_c = K - len3(c) >= 2*delta(Y) + 6:
  shape  Z == H_i*3^K_i - c_i, 1 <= c_i < 3^K_i, H_(i+1) | H_i;
  sums   x <= 2*3^(delta(Z_i)/3) and x <= 2*3^(D/3);
  prod   u | H_i  ==>  x | c_i, r < K_i, cofactor == (H_i/u)*3^(K_i-r) - c_i/x;
  (a)    W_i >= W_c - 0.72 D - 1;   (b) len3(c_i) <= len3(c) + 0.72 D + 1;
  (c)    delta(Y) >= delta(Z_m) + sum_(x) delta(x_i) + 0.93 #(+), for every path to an end (F: H_m = 1, or P-);
  (e)    at P- (tight x*y, 2 <= x <= y, neither 3-free part divides H_m): s(u) s(y) >= W_m - len3 H_m - len3 c_m - 2
         (also the sharper -1 version derived by the red team).
Usage: python3 vt1_dfs.py <cost.bin> [HMAX CMAX NRAND FA FB]   (red-team run: 120 40 3000 2 6; stress run: 60 30 1000 1 2)
"""
import sys, math, random, time
import numpy as np

C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
HMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 120
CMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 40
NRAND = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
FA = float(sys.argv[5]) if len(sys.argv) > 5 else 2.0   # root filter W_c >= FA*delta(Y) + FB (Věta 1: FA=2, FB=6)
FB = float(sys.argv[6]) if len(sys.argv) > 6 else 6.0
XCAP = 100000
L3 = math.log(3)
t0 = time.time()

def cc(n): return int(C[n])
def dl(n): return cc(n) - 3 * math.log(n) / L3
def len3(n):
    t = 0
    while n: n //= 3; t += 1
    return t
def s3(n):
    t = 0
    while n: t += n % 3; n //= 3
    return t
def tf(n):
    r = 0
    while n % 3 == 0: n //= 3; r += 1
    return r, n

PR = []
sv = bytearray([1]) * 63300; sv[0] = sv[1] = 0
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

stats = dict(roots=0, nodes=0, sum_steps=0, prod_steps=0, big_factor_inherits=0, ends_F=0, ends_P=0,
             trunc_nodes=0, ux_not_but_uy_div=0, multi_inherit=0)
viol = []
worst = dict(sum_ratio=0.0, drop_min=99.0, e_slack=99, e_slack_sharp=99)
memo = {}   # state -> (min (c)-margin over continuations, min W_i, max len3 c_i)

def node(Z, H, K, c, D):
    key = (Z, H, K, c)
    if key in memo: return memo[key]
    stats['nodes'] += 1
    if not (Z == H * 3**K - c and 1 <= c < 3**K):
        viol.append(('shape', key)); memo[key] = (0.0, -99, 99); return memo[key]
    W = K - len3(c); lc = len3(c)
    if H == 1:
        stats['ends_F'] += 1; memo[key] = (0.0, W, lc); return memo[key]
    dz = dl(Z); cz = cc(Z)
    best_m, best_W, best_lc = 99.0, W, lc
    opts = 0
    # ---- tight sums, exhaustive up to XCAP
    X = min(Z // 2, XCAP)
    if Z // 2 > XCAP: stats['trunc_nodes'] += 1
    a = C[1:X + 1].astype(np.int16); b = C[Z - X:Z][::-1].astype(np.int16)
    xs = (np.nonzero(a + b == cz)[0] + 1).tolist()
    for x in xs:
        opts += 1; stats['sum_steps'] += 1
        bound = 2 * 3**(dz / 3)
        worst['sum_ratio'] = max(worst['sum_ratio'], x / bound)
        if x > bound * (1 + 1e-12) or x > 2 * 3**(D / 3) * (1 + 1e-12): viol.append(('sumbound', key, x))
        y = Z - x
        if not (c + x < 3**K): viol.append(('sumshape', key, x)); continue
        drop = cc(x) - 3 * math.log(Z / y) / L3
        worst['drop_min'] = min(worst['drop_min'], drop)
        m, w2, l2 = node(y, H, K, c + x, D)
        best_m = min(best_m, drop - 0.93 + m); best_W = min(best_W, w2); best_lc = max(best_lc, l2)
    # ---- tight products, both orientations
    for x in divisors(Z):
        if x < 2 or x * x > Z: continue
        y = Z // x
        if cc(x) + cc(y) != cz: continue
        opts += 1
        rx, ux = tf(x); ry, uy = tf(y)
        inh = []
        if H % ux == 0: inh.append((x, y, rx, ux))
        if y != x and H % uy == 0: inh.append((y, x, ry, uy))
        if H % ux != 0 and H % uy == 0: stats['ux_not_but_uy_div'] += 1
        if len(inh) > 1: stats['multi_inherit'] += 1
        if not inh:
            stats['ends_P'] += 1
            lhs = s3(ux) * s3(y); rhs = W - len3(H) - lc - 2
            worst['e_slack'] = min(worst['e_slack'], lhs - rhs)
            worst['e_slack_sharp'] = min(worst['e_slack_sharp'], lhs - (rhs + 1))
            if lhs < rhs: viol.append(('e', key, x, y))
            best_m = min(best_m, 0.0)
            continue
        for f, g, r, u in inh:
            stats['prod_steps'] += 1
            if f != x: stats['big_factor_inherits'] += 1
            if c % f != 0 or r >= K: viol.append(('proddiv', key, f)); continue
            H2, K2, c2 = H // u, K - r, c // f
            if not (g == H2 * 3**K2 - c2 and c2 >= 1): viol.append(('prodshape', key, f)); continue
            m, w2, l2 = node(g, H2, K2, c2, D)
            best_m = min(best_m, m); best_W = min(best_W, w2); best_lc = max(best_lc, l2)
    if opts == 0: viol.append(('dead', key))
    memo[key] = (best_m, best_W, best_lc)
    return memo[key]

ratioA = 0.0; ratioB = 0.0; minC = 99.0; slackA = 99.0; slackB = 99.0; maxD = 0.0
def root(H, K, c):
    global ratioA, ratioB, minC, slackA, slackB, maxD
    Y = H * 3**K - c
    if Y > LIM or Y < 4 or c >= 3**K: return
    D = dl(Y); Wc = K - len3(c)
    if Wc < FA * D + FB: return
    stats['roots'] += 1; maxD = max(maxD, D)
    memo.clear()   # D enters the sum-bound check, so the memo is per root
    m, Wmin, lcmax = node(Y, H, K, c, D)
    minC = min(minC, m)
    slackA = min(slackA, Wmin - (Wc - 0.72 * D - 1)); slackB = min(slackB, (len3(c) + 0.72 * D + 1) - lcmax)
    if Wmin < Wc - 0.72 * D - 1 - 1e-9: viol.append(('a', H, K, c, Wmin))
    if lcmax > len3(c) + 0.72 * D + 1 + 1e-9: viol.append(('b', H, K, c, lcmax))
    if m < -1e-9: viol.append(('c', H, K, c, m))
    if D > 0: ratioA = max(ratioA, (Wc - Wmin - 1) / D); ratioB = max(ratioB, (lcmax - len3(c) - 1) / D)

for H in range(2, HMAX + 1):
    for c in range(1, CMAX + 1):
        K = len3(c) + 1
        while H * 3**K - c <= LIM:
            root(H, K, c); K += 1
grid_roots = stats['roots']
random.seed(470047)
nr = 0; tries = 0
while nr < NRAND and tries < 10**6:
    tries += 1
    H = random.randint(HMAX + 1, 3000); c = random.randint(1, 60)
    Kmax = int(math.log(LIM / H) / L3)
    if Kmax < len3(c) + 1: continue
    K = random.choice([Kmax, Kmax - 1])
    before = stats['roots']; root(H, K, c)
    if stats['roots'] > before: nr += 1

print(f"root filter W_c >= {FA}*delta(Y) + {FB}")
print(f"grid H<= {HMAX}, c<= {CMAX}: {grid_roots} roots passing the filter; random larger heads: {nr} roots (seed 470047)")
print(f"max D over roots = {maxD:.3f}")
print("stats:", stats)
print(f"(c) min margin over all paths = {minC:.6f}  (telescoped; 0 means a path with no sum step)")
print(f"min per-sum-step defect drop C(x) - 3log3(Z/y) = {worst['drop_min']:.4f}  (claim uses 0.93)")
print(f"max x / (2*3^(delta(Z)/3)) over tight sums = {worst['sum_ratio']:.4f}")
print(f"(a) min slack W_i - (W_c - 0.72D - 1) = {slackA:.3f};  max (W_c - W_i - 1)/D = {ratioA:.3f}")
print(f"(b) min slack (len3 c + 0.72D + 1) - len3 c_i = {slackB:.3f};  max (len3 c_i - len3 c - 1)/D = {ratioB:.3f}")
print(f"(e) min s(u)s(y) - (W_m - len3H_m - len3c_m - 2) = {worst['e_slack']};  sharper '-1' version slack = {worst['e_slack_sharp']}")
print(f"violations: {len(viol)}" + (f"  first: {viol[:8]}" if viol else ""))
print(f"time {time.time() - t0:.1f} s")

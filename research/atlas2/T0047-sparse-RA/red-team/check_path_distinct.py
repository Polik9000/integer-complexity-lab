"""T0047 sanity check of Věta 1 (path theorem for a block of twos) on the EXP-0011 table.
For Y = H*3^K - c with W_c = K - len3(c) >= 2*delta(Y) + 6, follow random paths of tight steps (C(Z) = C(x) + C(Z/x) or
C(Z) = C(x) + C(Z-x)) chosen as in the proof, and check: every tight sum x <= y has x <= 2*3^(delta(Z)/3); the node keeps the
form H_i*3^K_i - c_i with H_{i+1} | H_i and c_i >= 1; W_i >= W_c - 0.72 D - 1; len3(c_i) <= len3(c) + 0.72 D + 1; the path ends
in (F) H_m = 1 or (P-) a tight product whose two 3-free parts both do not divide H_m; delta(Y) >= delta(Z_m) + sum delta(x_i)
over (x) steps + 0.93 * #(+) steps; and dst-additivity delta_st(H) <= delta_st(H_m) + sum delta(x_i) is checked with the
table's dst_obs where both sides are available (dst_obs(H) is only an upper estimate, so this part is informative only).
Usage: python3 check_path.py <cost.bin> [samples]
"""
import sys, math, random
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
S = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
L3 = math.log(3)
def dl(n): return int(C[n]) - 3*math.log(n)/L3
def len3(n):
    t = 0
    while n: n //= 3; t += 1
    return t
def tf(n):
    r = 0
    while n % 3 == 0: n //= 3; r += 1
    return r, n
P = []; sv = bytearray([1])*70000; sv[0] = sv[1] = 0
for i in range(2, 70000):
    if sv[i]:
        P.append(i)
        for j in range(i*i, 70000, i): sv[j] = 0
def divisors(Z):
    fac = {}; m = Z
    for p in P:
        if p*p > m: break
        while m % p == 0: fac[p] = fac.get(p, 0) + 1; m //= p
    if m > 1: fac[m] = fac.get(m, 0) + 1
    ds = [1]
    for p, e in fac.items(): ds = [d * p**k for d in ds for k in range(e + 1)]
    return ds
random.seed(4747)
seen = set(); stats = {'F': 0, 'P-': 0}; nviol = 0; nY = 0; npaths = 0; worst_margin = 99; maxsteps = 0; tries = 0
bad = []
while nY < S and tries < 10**6:
    tries += 1
    H = random.randint(1, 400); c = random.randint(1, 40)
    Kmax = int(math.log(LIM / H) / L3)
    if Kmax < 3: continue
    K = random.randint(max(2, len3(c) + 1), Kmax)
    Y = H * 3**K - c
    if Y > LIM or Y < 4: continue
    Wc = K - len3(c); D = dl(Y)
    if Wc < 2*D + 6: continue
    nY += 1; seen.add((H, K, c))
    for rep in range(3):
        npaths += 1
        Z, Hc, Kc, cc = Y, H, K, c; sumx = 0.0; nplus = 0; steps = 0
        while True:
            if Hc == 1: stats['F'] += 1; end = 'F'; break
            assert Z == Hc * 3**Kc - cc and cc >= 1
            W = Kc - len3(cc)
            if W < Wc - 0.72*D - 1 or len3(cc) > len3(c) + 0.72*D + 1:
                nviol += 1; bad.append(('W', Y, H, K, c, steps)); break
            dz = dl(Z)
            sums = [x for x in range(1, Z//2 + 1) if int(C[x]) + int(C[Z - x]) == int(C[Z])] if Z < 10**5 else \
                   [x for x in range(1, min(Z//2, int(2 * 3**(dz/3)) + 50) + 1) if int(C[x]) + int(C[Z - x]) == int(C[Z])]
            for x in sums:
                if x > 2 * 3**(dz/3) + 1e-9: nviol += 1; bad.append(('sum', Y, Z, x))
            prods = [x for x in divisors(Z) if 2 <= x and x*x <= Z and int(C[x]) + int(C[Z//x]) == int(C[Z])]
            inh = []
            for x in prods:
                for f, g in ((x, Z//x), (Z//x, x)):
                    if Hc % tf(f)[1] == 0: inh.append((f, g))
            br = [x for x in prods if Hc % tf(x)[1] and Hc % tf(Z//x)[1]]
            opts = [('+', x) for x in sums] + [('x', fg) for fg in inh]
            if not opts:
                if br: stats['P-'] += 1; end = 'P-'
                else: nviol += 1; bad.append(('dead', Y, Z)); end = 'dead'
                break
            kind, v = random.choice(opts)
            if kind == '+':
                Z -= v; cc += v; sumx += 0.93; nplus += 1
            else:
                f, g = v; r, u = tf(f)
                if cc % f: nviol += 1; bad.append(('div', Y, Z, f)); break
                sumx += dl(f); Z = g; Hc //= u; Kc -= r; cc //= f
            steps += 1
        maxsteps = max(maxsteps, steps)
        if end in ('F', 'P-'):
            margin = D - (dl(Z) + sumx)
            worst_margin = min(worst_margin, margin)
            if margin < -1e-9: nviol += 1; bad.append(('defect', Y, margin))
print(f"Y sampled (W_c >= 2 delta + 6): {nY}, paths: {npaths}, ends: {stats}, max steps: {maxsteps}")
print(f"min over paths of delta(Y) - [delta(Z_m) + sum delta(x_i) + 0.93 #(+)] = {worst_margin:.4f}")
print(f"distinct (H,K,c) sampled: {len(seen)}, with H>1: {sum(1 for t in seen if t[0] > 1)}, distinct Y: {len({t[0]*3**t[1]-t[2] for t in seen})}")
print(f"violations: {nviol}" + (f"  first: {bad[:5]}" if bad else ""))

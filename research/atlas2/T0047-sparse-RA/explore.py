"""T0047 exploration (NOT pre-registered): follow one optimal expression of Y = H 3^K - c (2-block number) from the root,
preferring steps that keep the 2-block with head dividing H, and report where it ends (Theorem B of the note: at a product
bridge x*y with u = 3-free part of x not dividing the current head). Uses tight sums x <= 2*3^(delta/3) (Lemma 3, T0041).
Usage: python3 explore.py <cost.bin> H K c [H K c ...]
"""
import sys, math
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
L3 = math.log(3)
def dl(n): return int(C[n]) - 3*math.log(n)/L3
def tf(n):
    r = 0
    while n % 3 == 0: n //= 3; r += 1
    return r, n
def divisors(n):
    ds, d = [], 1
    while d * d <= n:
        if n % d == 0: ds.append(d)
        d += 1
    return ds
def explore(H, K, c):
    Z = H * 3**K - c; Hc, Kc, cc = H, K, c
    print(f"Y = {H}*3^{K} - {c} = {Z}, C = {int(C[Z])}, delta = {dl(Z):.3f}")
    while True:
        D = dl(Z); xmax = int(2 * 3**(D/3)) + 1
        sums = [x for x in range(1, min(xmax, Z // 2) + 1) if int(C[x]) + int(C[Z - x]) == int(C[Z])]
        prods = [x for x in divisors(Z) if x >= 2 and int(C[x]) + int(C[Z // x]) == int(C[Z])]
        inh = [x for x in prods if Hc % tf(x)[1] == 0]
        bridge = [x for x in prods if Hc % tf(x)[1] != 0]
        if inh:
            x = inh[0]; r, u = tf(x)
            Z //= x; Hc //= u; Kc -= r; cc //= x
            print(f"  (x) inherit: x = 3^{r}*{u}; head {Hc}, now {Hc}*3^{Kc} - {cc}")
        elif sums:
            x = sums[0]; Z -= x; cc += x
            print(f"  (+) x = {x}: now {Hc}*3^{Kc} - {cc}")
        else:
            print(f"  bridge at head {Hc}: tight products {[(x, Z // x, int(C[x]), int(C[Z // x])) for x in bridge][:6]}")
            break
        if Z < 3**4: print("  small node reached"); break
a = sys.argv[2:]
for i in range(0, len(a), 3): explore(int(a[i]), int(a[i+1]), int(a[i+2]))

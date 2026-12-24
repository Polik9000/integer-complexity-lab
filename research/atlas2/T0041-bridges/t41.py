"""T0041 test T41 (pre-registered in PREREG.md before this script was run).
D = delta(Y) - dst_obs(A) - log2(W) for Y = A*3^K - c, 3 not | A, s(A) <= 3, K >= 2, 1 <= c <= 30, c < 3^(K-1),
W = K - ceil(log3(c+1)) as pre-registered; dst_obs(A) = min_j C(3^j A) - 3j - 3 log3 A over 3^j A <= table limit.
Also prints (not pre-registered) the same statistic with W_exact = length of the run of 2s of 3^K - c, and a control with
dense heads s(A) >= K/2 (random sample, seed 41).
Usage: python3 t41.py <cost.bin>
"""
import sys, math, random
import numpy as np
C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r'); LIM = len(C) - 1
L3 = math.log(3)
def s3(n):
    t = 0
    while n: t += n % 3; n //= 3
    return t
def nd3(n):
    t = 0
    while n: t += 1; n //= 3
    return t
def dst(A):
    best = 99; j = 0
    while 3**j * A <= LIM:
        best = min(best, int(C[3**j * A]) - 3*j); j += 1
    return best - 3*math.log(A)/L3
def clog3(x):          # ceil(log3 x) for integer x >= 1
    t, p = 0, 1
    while p < x: p *= 3; t += 1
    return t
def stats(heads, label, cmax=30):
    bands = {(1, 2): None, (3, 4): None, (5, 8): None, (9, 16): None, (17, 99): None}
    bandsx = dict.fromkeys(bands)
    worst = None; n = 0
    for A in heads:
        dA = dst(A); K = 2
        while A * 3**K - 1 <= LIM:
            for c in range(1, cmax + 1):
                if c >= 3**(K - 1): break
                Y = A * 3**K - c
                W = K - clog3(c + 1); Wx = K - nd3(c - 1)
                dY = int(C[Y]) - 3*math.log(Y)/L3
                D = dY - dA - math.log2(W); Dx = dY - dA - math.log2(Wx)
                n += 1
                if worst is None or D < worst[0]: worst = (D, A, K, c, W, int(C[Y]), dA)
                for (lo, hi) in bands:
                    if lo <= W <= hi and (bands[(lo, hi)] is None or D < bands[(lo, hi)][0]): bands[(lo, hi)] = (D, A, K, c)
                    if lo <= Wx <= hi and (bandsx[(lo, hi)] is None or Dx < bandsx[(lo, hi)][0]): bandsx[(lo, hi)] = (Dx, A, K, c)
            K += 1
    print(f"== {label}: {n} triples (A,K,c)")
    print(f"min D = {worst[0]:.4f} at A={worst[1]} K={worst[2]} c={worst[3]} W={worst[4]} C(Y)={worst[5]} dst_obs(A)={worst[6]:.4f}")
    for b in bands:
        v = bands[b]; vx = bandsx[b]
        print(f"  W in {b}: min D = {v[0]:.4f} (A={v[1]},K={v[2]},c={v[3]})" if v else f"  W in {b}: none",
              f"| W_exact: {vx[0]:.4f} (A={vx[1]},K={vx[2]},c={vx[3]})" if vx else "| W_exact: none")
sparse = []
for A in range(1, LIM // 9 + 1) if False else []:
    pass
# heads with s(A) <= 3: sums of at most three powers of 3 (with repetition), not divisible by 3
P = [3**i for i in range(0, 21) if 3**i <= LIM // 9]
S = set()
for i in P:
    S.add(i)
    for j in P:
        S.add(i + j)
        for k in P: S.add(i + j + k)
sparse = sorted(x for x in S if x % 3 and x <= LIM // 9 and s3(x) <= 3)
stats(sparse, "PRE-REGISTERED: s(A) <= 3")
random.seed(41)
dense = []
while len(dense) < 3000:
    A = random.randrange(2, 3**12)
    if A % 3 and s3(A) >= nd3(A): dense.append(A)
stats(dense, "CONTROL (not pre-registered): dense heads A < 3^12 with s(A) >= #digits(A)")

"""T0050 exploration (training data, exact): for every prime head lo <= a < hi, the longest block on which (Q) fails,
minus side (1 <= c <= 26) and plus side (1 <= L <= 26, 3 ∤ L), with Z <= LIM so every factorization is exact.
Output per head: a, delta(a), Delta_obs, W*_minus, W_edge_minus, W*_plus, W_edge_plus, #side-regime violations (-1 = none).
Usage: python3 explore_small.py <cost.bin> 2 2187 > explore_small.txt
"""
import sys, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qlib import load, C, len3, is_prime, plus_violation, minus_violation, cstar_obs
LIM = load(sys.argv[1]); lo, hi = int(sys.argv[2]), int(sys.argv[3])
rows = []
for a in range(lo, hi):
    if a % 3 == 0 or not is_prime(a): continue
    Ca = C(a); d = Ca - 3*math.log(a, 3); cs, nsh = cstar_obs(a)
    wm = wp = em = ep = -1; side = 0
    K = 1
    while a*3**K - 1 <= LIM:
        for c in range(1, 27):
            if c >= 3**K: break
            Wc = K - len3(c)
            if Wc < 1: continue
            em = max(em, Wc)
            if minus_violation(a, Ca, K, c)[0] == 'viol':
                wm = max(wm, Wc); side += (Wc >= len3(a)+len3(c)+2)
        K += 1
    b = 1
    while a*3**b + 26 <= LIM:
        for L in range(1, 27):
            if L % 3 == 0: continue
            W = b - len3(L)
            if W < 1: continue
            ep = max(ep, W)
            if plus_violation(a, Ca, b, L)[0] == 'viol':
                wp = max(wp, W); side += (W >= 2*(len3(L)+len3(a)+2))
        b += 1
    rows.append((a, d, Ca-cs, wm, em, wp, ep, side))
for r in rows: print(r[0], f"{r[1]:.2f}", *r[2:])

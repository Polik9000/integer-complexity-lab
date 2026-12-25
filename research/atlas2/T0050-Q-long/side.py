"""T0050 exploration (training data, exact): list every (Q) violation inside the side regime of the definition
(minus: W_c >= len3 a + len3 c + 2; plus: W >= 2(len3 L + len3 a + 2)) for prime heads lo <= a < hi, c, L <= 26.
Usage: python3 side.py <cost.bin> 2 2187 > side.txt
"""
import sys, math
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from qlib import load, C, len3, is_prime, plus_violation, minus_violation, cstar_obs
LIM = load(sys.argv[1]); lo, hi = int(sys.argv[2]), int(sys.argv[3])
for a in range(lo, hi):
    if a % 3 == 0 or not is_prime(a): continue
    Ca = C(a); d = Ca - 3*math.log(a, 3)
    K = 1
    while a*3**K - 1 <= LIM:
        for c in range(1, 27):
            if c >= 3**K: break
            Wc = K - len3(c)
            if Wc < len3(a)+len3(c)+2: continue
            st, w = minus_violation(a, Ca, K, c)
            if st == 'viol': print('minus', a, f"{d:.2f}", 'K', K, 'c', c, 'Wc', Wc, 'x,y', w[0], w[1], 'cost', w[2], 'bound', w[3])
        K += 1
    b = 1
    while a*3**b + 26 <= LIM:
        for L in range(1, 27):
            if L % 3 == 0: continue
            W = b - len3(L)
            if W < 2*(len3(L)+len3(a)+2): continue
            st, w = plus_violation(a, Ca, b, L)
            if st == 'viol': print('plus', a, f"{d:.2f}", 'beta', b, 'L', L, 'W', W, 'x,y', w[0], w[1], 'cost', w[2], 'bound', w[3])
        b += 1

"""Red team V: independent exhaustive check of Lemma 1 and Lemma 2 of T0041 (and of my own sharper product bound).
Lemma 2: Z = H 3^b + L, L < 3^a, W = b - a, Z = u*y, 2 <= u <= 3^W, 3 !| u, h0 = H mod u.
 (a) h0 = 0  =>  u | L and y = (H/u) 3^b + L/u
 (b) h0 != 0 =>  Y = digits of y on [a,b), u*Y = h0*3^W - e with 1 <= e <= u-1, s(u)s(Y) >= 2W - 2ceil(log3 u)
 mine: (b) => s(u)*s(y) >= s(Z) + 2(W - len3(u) + 2)
Lemma 1: Z = x + y, 1 <= x < 3^b: x <= L => y = H3^b + (L - x); x > L => y has digit 2 on [len3(c-1), b), c = x - L.
"""
import sys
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
def digit(n, i): return (n // 3**i) % 3

AMAX, WMAX, HMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
tot = inh = bad = 0
minslack_theirs = None; minslack_mine = None; minratio = None
for a in range(0, AMAX + 1):
    for W in range(1, WMAX + 1):
        b = a + W; P = 3**b; PW = 3**W
        for H in range(1, HMAX + 1):
            for u in range(2, PW + 1):
                if u % 3 == 0: continue
                r = (-H * P) % u
                for L in range(r, 3**a, u):
                    Z = H * P + L; y = Z // u; assert y * u == Z
                    tot += 1; h0 = H % u
                    if h0 == 0:
                        inh += 1
                        if L % u or y != (H // u) * P + L // u:
                            bad += 1; print("FAIL (a)", H, a, b, L, u)
                        if any(digit(y, i) for i in range(a, b)):
                            bad += 1; print("FAIL (a) digits", H, a, b, L, u)
                    else:
                        Y = (y % P) // 3**a
                        e = h0 * PW - u * Y
                        if not (1 <= e <= u - 1) or u * Y != (h0 - 1) * PW + (PW - e):
                            bad += 1; print("FAIL (b) identity", H, a, b, L, u, e)
                        lhs = s3(u) * s3(Y); rhs = 2 * W - 2 * clog3(u)
                        if lhs < rhs: bad += 1; print("FAIL (b) bound", H, a, b, L, u)
                        sl = lhs - rhs
                        if minslack_theirs is None or sl < minslack_theirs[0]: minslack_theirs = (sl, H, a, b, L, u)
                        m_l = s3(u) * s3(y); m_r = s3(Z) + 2 * (W - len3(u) + 2)
                        if m_l < m_r: bad += 1; print("FAIL mine", H, a, b, L, u, m_l, m_r)
                        sl2 = m_l - m_r
                        if minslack_mine is None or sl2 < minslack_mine[0]: minslack_mine = (sl2, H, a, b, L, u)
print(f"Lemma 2: a<={AMAX} W<={WMAX} H<={HMAX}: tested {tot}, case (a) {inh}, failures {bad}")
print("  min slack of s(u)s(Y) - (2W-2ceil(log3 u)):", minslack_theirs)
print("  min slack of my bound s(u)s(y) - s(Z) - 2(W-len3 u+2):", minslack_mine)

if len(sys.argv) > 4: sys.exit(0)
# Lemma 1
bad1 = tot1 = 0
for a in range(0, AMAX + 1):
    for W in range(1, WMAX + 1):
        b = a + W; P = 3**b
        for H in range(1, min(HMAX, 30) + 1):
            for L in range(0, 3**a):
                Z = H * P + L
                for x in range(1, P):
                    y = Z - x; tot1 += 1
                    if x <= L:
                        if y != H * P + (L - x): bad1 += 1
                    else:
                        c = x - L
                        if y != (H - 1) * P + (P - c) or any(digit(y, i) != 2 for i in range(len3(c - 1), b)): bad1 += 1; print("FAIL L1", H, a, b, L, x)
print(f"Lemma 1: tested {tot1}, failures {bad1}")

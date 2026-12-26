"""Red team T0049: EXACT minimum of the digit cost for r = 2 inner orders '1/2' and '1|2', over ALL D_1
(including non-clean D_1 with borrow blocks), by a digit DP.  Only q_1 = 1 (c_1 = 2), any q_2, small l_1.

D-recurrence for r = 2 (rest empty for '1|2', rest = {2} for '1/2'):
  '1/2': D_2 = U, 3^{i_1} T_2 = a_2 U - D_1, 3^{i_0} T_1 = a_1 D_1 + 1, T_2 >= 1.
  '1|2': 3^{i_2} T_3 = U - D_2 (T_3 >= 1), 3^{i_1} T_2 = a_2 D_2 - D_1 (T_2 >= 0), 3^{i_0} T_1 = a_1 D_1 + 1.
The weakest congruence is i_0 = i_1 = 1 (D_1 = M mod 3, M = a_2 D_2); s(T) does not depend on the power of 3.
So min cost = min_{D_2} [ s(U - D_2) ] + min_{D_1 = M mod 3, 1 <= D_1 <= M} [ s(a_1 D_1 + 1) + s(M - D_1) ].
(N) needs total >= n + 2 (def = 0 for singleton groups).  T0046 (delta1a/delta1b) needed q_2 >= 2 q_1 + 1 etc.

DP state while reading digits d_j of D_1 from the bottom: last l_1 digits (window), carry of a_1 D + 1 = 3^{l_1} D + 2D + 1
(0..3), borrow of M - D (0/1), flag "M - D nonzero so far".  Vectorised with numpy over the window.
Usage: python3 exact_r2.py      (cases hard-coded below; ~1 min)
"""
import numpy as np
import itertools, sys

INF = 10 ** 6


def s(x):
    t = 0
    while x:
        x, d = divmod(x, 3)
        t += d
    return t


def digits(x):
    d = []
    while x:
        x, r = divmod(x, 3)
        d.append(r)
    return d


def setup(n, q2, g):
    c1 = 2
    c2 = sum(3 ** (j * n) for j in range(q2))
    h = n * q2
    U = (3 ** n - 1) // 2
    assert U * c1 * c2 + 1 == 3 ** h
    l1 = 2 * h + 2 * n + g
    l2 = 2 * l1 + 2 * h + 2 * n + g
    return dict(n=n, q2=q2, g=g, c1=c1, c2=c2, h=h, U=U, l1=l1, l2=l2, a1=3 ** l1 + c1, a2=3 ** l2 + c2)


def min_cost(P, M, allow_zero_x):
    """min over D = M (mod 3), 1 <= D <= M of s(a1 D + 1) + s(M - D) (and M - D > 0 unless allow_zero_x)."""
    assert M % 3 != 0, "D = M (mod 3) must force D >= 1"
    l1 = P['l1']
    W = 3 ** (l1 - 1)          # window = (oldest digit, rest)
    Md = digits(M)
    J = len(Md) + l1 + 6
    # cost[o, rest, c, b, z]
    cost = np.full((3, W, 4, 2, 2), INF, dtype=np.int32)
    cost[0, 0, 0, 0, 0] = 0
    for j in range(J):
        mj = Md[j] if j < len(Md) else 0
        new = np.full((W, 3, 4, 2, 2), INF, dtype=np.int32)    # (rest, d) -> new window rest*3 + d
        if j == 0:
            dset = [M % 3]
        elif j < len(Md):
            dset = [0, 1, 2]
        else:
            dset = [0]
        for o in range(3):
            for c in range(4):
                for b in range(2):
                    for z in range(2):
                        cur = cost[o, :, c, b, z]
                        if cur.min() >= INF:
                            continue
                        for d in dset:
                            v = o + 2 * d + c + (1 if j == 0 else 0)
                            yd, c2 = v % 3, v // 3
                            u = mj - d - b
                            if u < 0:
                                u += 3
                                b2 = 1
                            else:
                                b2 = 0
                            z2 = 1 if (z or u) else 0
                            cand = cur + (yd + u)
                            sl = new[:, d, c2, b2, z2]
                            np.minimum(sl, cand, out=sl)
        # re-pack (rest, d) into new window (o', rest')
        flat = new.reshape(W * 3, 4, 2, 2)            # index = rest*3 + d  (window value without the oldest digit)
        cost = flat.reshape(3, W, 4, 2, 2)            # oldest digit of the new window = top digit of rest*3 + d
    # finish: all digits flushed -> window 0, carry 0, borrow 0
    best = cost[0, 0, 0, 0, 1]
    if allow_zero_x:
        best = min(best, cost[0, 0, 0, 0, 0])
    return int(best)


def brute(P, M, allow_zero_x, limit=200000):
    """brute force for checking the DP when M is small"""
    best = None
    for D in range(1, min(M, limit) + 1):
        if (D - M) % 3:
            continue
        if D == M and not allow_zero_x:
            continue
        v = s(P['a1'] * D + 1) + s(M - D)
        best = v if best is None else min(best, v)
    return best


if __name__ == '__main__':
    # DP self-test against brute force on a toy setting with tiny levels (not the real l's): fake a1, M
    for (l1, M) in [(3, 199), (4, 500), (4, 2002), (5, 3001), (5, 4000)]:
        P = dict(l1=l1, a1=3 ** l1 + 2)
        for az in (False, True):
            dp, bf = min_cost(P, M, az), brute(P, M, az)
            assert dp == bf, (l1, M, az, dp, bf)
    print("DP self-test against brute force: OK")
    cases = [(1, 1, 0), (1, 1, 1), (1, 1, 2), (1, 2, 0), (1, 2, 1), (1, 3, 0), (2, 1, 0), (2, 1, 1), (2, 2, 0), (1, 4, 0)]
    for n, q2, g in cases:
        P = setup(n, q2, g)
        # '1/2'
        m12 = min_cost(P, P['a2'] * P['U'], allow_zero_x=False)
        # '1|2'
        best = None
        for D2 in range(1, P['U']):
            if (P['U'] - D2) % 3:
                continue
            v = s(P['U'] - D2) + min_cost(P, P['a2'] * D2, allow_zero_x=True)
            best = v if best is None else min(best, v)
        need = n + 2
        t46 = (q2 >= 3) and (2 * n >= q2 + 1)
        print(f"n={n} q=(1,{q2}) g={g} h={P['h']} l=({P['l1']},{P['l2']}): exact min cost '1/2' = {m12}, '1|2' = {best},"
              f" need n+2 = {need}  -> slack {m12 - need}, {None if best is None else best - need}"
              f"   (T0046 conditions {'hold' if t46 else 'fail'})", flush=True)

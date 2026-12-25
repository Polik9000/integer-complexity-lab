"""T0052: negative-sharing nodes Z = H*3^K - c in the exact table (exploratory / pre-registered test driver).

A node is negative-sharing if  delta(Z) < delta_st(H) - 0.93  (T0048 Důsledek 3), with delta_st(H) replaced by the observed
delta_st^obs(H) = min_j C(3^j H) - 3j - 3 log3 H over 3^j H <= LIM. Since delta_st^obs >= delta_st, a node found here is a
candidate (OBSERVATION), not a proof. W = K - len3(c) is its block length (a block of twos).
Heads: 2 <= H < hi, 3 does not divide H, lo <= H. Tails: 1 <= c <= CMAX, c < 3^K, 3 does not divide c (a restriction: for c = 3^v c0 the block length W
is the same but delta(Z) <= delta(Z/3^v), so such candidates need not be shifted copies; see README, red-team finding 11).
Reports per head the longest negative-sharing block, the side regime W >= len3 H + len3 c + 2, and W_neg^obs(d) by d.
Usage: python3 negshare.py <cost.bin> lo hi [CMAX]
"""
import sys, math
import numpy as np

LOG3 = math.log(3)


def len3(n):
    k = 0
    while n:
        n //= 3; k += 1
    return k


def main():
    C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
    LIM = len(C) - 1
    lo, hi = int(sys.argv[2]), int(sys.argv[3])
    CMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 242
    rows = []
    nodes = []          # (H, K, c, W, deltaZ, dst_obs, side, stable)
    npoints = 0
    nside_points = 0
    for H in range(max(lo, 2), hi):
        if H % 3 == 0:
            continue
        # observed stable cost
        best, j, n, last_change = None, 0, H, 0
        while n <= LIM:
            v = int(C[n]) - 3 * j
            if best is None or v < best:
                best, last_change = v, j
            j += 1
            n *= 3
        shifts = j
        stable = (shifts - 1 - last_change) >= 3   # PREREG rule: minimum attained >= 3 shifts before the table edge
        dst = best - 3 * math.log(H) / LOG3
        lH = len3(H)
        bestW, bestW_side = -1, -1
        K = 1
        while H * 3 ** K - 1 <= LIM:
            base = H * 3 ** K
            cs = np.arange(1, min(CMAX, 3 ** K - 1) + 1, dtype=np.int64)
            cs = cs[cs % 3 != 0]
            Z = base - cs
            ok = Z <= LIM
            cs, Z = cs[ok], Z[ok]
            if len(cs) == 0:
                K += 1
                continue
            cz = C[Z].astype(np.float64)
            dZ = cz - 3 * np.log(Z.astype(np.float64)) / LOG3
            lc = np.floor(np.log(cs.astype(np.float64)) / LOG3 + 1e-12).astype(int) + 1
            W = K - lc
            side = W >= lH + lc + 2
            npoints += len(cs)
            nside_points += int(side.sum())
            neg = dZ < dst - 0.93
            for idx in np.nonzero(neg)[0]:
                nodes.append((H, K, int(cs[idx]), int(W[idx]), float(dZ[idx]), dst, bool(side[idx]), stable))
                bestW = max(bestW, int(W[idx]))
                if side[idx]:
                    bestW_side = max(bestW_side, int(W[idx]))
            K += 1
        edge = K - 1 - 1   # largest K with c = 1 inside the table, minus len3(1)
        rows.append((H, dst, shifts, last_change, bestW, edge, bestW_side))
    print(f"heads {lo} <= H < {hi} (3 does not divide H), c <= {CMAX} (3 does not divide c)")
    print(f"points: {npoints}, side-regime points: {nside_points}")
    print(f"negative-sharing nodes (observed delta_st): {len(nodes)}, heads with one: {sum(1 for r in rows if r[4] >= 0)}")
    print(f"negative-sharing nodes in the side regime: {sum(1 for x in nodes if x[6])}")
    # W_neg^obs(d): max W over nodes with deltaZ + 0.93 < d
    print("W_neg^obs(d) = max W over nodes with delta(Z) < min(delta_st^obs(H), d) - 0.93:")
    for d in [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7]:
        ws = [x[3] for x in nodes if x[4] < d - 0.93]
        print(f"  d = {d:4}: W_neg^obs = {max(ws) if ws else '-'}   (nodes: {len(ws)})")
    # longest blocks
    nodes.sort(key=lambda x: (-x[3], x[0]))
    print("longest negative-sharing blocks (H, K, c, W, delta(Z), delta_st^obs(H), side):")
    for x in nodes[:25]:
        print("  ", x[0], x[1], x[2], x[3], f"{x[4]:.3f}", f"{x[5]:.3f}", x[6])
    # pre-registered predictions (T0052 PREREG.md)
    p1 = [x for x in nodes if x[6]]
    p2 = [x for x in nodes if x[3] >= 6]
    p3 = [x for x in nodes if x[3] > 3 * (x[4] + 0.93) - 5]
    p3b = [x for x in nodes if x[3] > 3 * (x[4] + 0.93) - 4]   # P3' (PREREG addendum)
    for name, lst in (('P1 (side regime)', p1), ('P2 (W >= 6)', p2), ('P3 (W > 3d - 5), withdrawn', p3), ("P3' (W > 3d - 4)", p3b)):
        print(f"{name}: candidates {len(lst)}, of which stable {sum(1 for x in lst if x[7])}")
        for x in lst[:10]:
            print("     ", x[0], x[1], x[2], x[3], f"{x[4]:.3f}", f"{x[5]:.3f}", 'stable' if x[7] else 'unstable')
    print(f"stable candidates overall: {sum(1 for x in nodes if x[7])} of {len(nodes)}")
    # censoring: heads whose longest block reaches the table edge
    cens = sum(1 for r in rows if r[4] >= 0 and r[4] >= r[5] - 1)
    print(f"heads with a node whose W is within 1 of the c = 1 edge: {cens}")


if __name__ == '__main__':
    main()

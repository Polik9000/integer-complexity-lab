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
from typing import NamedTuple

LOG3 = math.log(3)


def len3(n):
    k = 0
    while n:
        n //= 3; k += 1
    return k


class Observation(NamedTuple):
    best: int
    shifts: int  # number of available values, including j = 0
    first_min: int

    @property
    def shifts_after_observed_min_ge_3(self):
        return self.shifts - 1 - self.first_min >= 3

    @property
    def visible_drop(self):
        return self.first_min > 0


def observe(C, n):
    """Finite L_j profile of the given input. No inference about unobserved j."""
    if not 0 < n < len(C):
        raise ValueError("input outside the table")
    best, first_min, j = int(C[n]), 0, 0
    while n < len(C):
        v = int(C[n]) - 3*j
        if v < best:
            best, first_min = v, j
        j += 1
        n *= 3
    return Observation(best, j, first_min)


def main():
    import numpy as np

    C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
    LIM = len(C) - 1
    lo, hi = int(sys.argv[2]), int(sys.argv[3])
    CMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 242
    rows = []
    nodes = []          # (H, K, c, W, deltaZ, dst_obs, side, head shifts flag)
    npoints = 0
    nside_points = 0
    for H in range(max(lo, 2), hi):
        if H % 3 == 0:
            continue
        head = observe(C, H)
        best, shifts, last_change = head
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
                nodes.append((H, K, int(cs[idx]), int(W[idx]), float(dZ[idx]), dst, bool(side[idx]), head.shifts_after_observed_min_ge_3))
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
        print(f"{name}: candidates {len(lst)}, of which head shifts_after_observed_min_ge_3 {sum(1 for x in lst if x[7])}")
        for x in lst[:10]:
            print("     ", x[0], x[1], x[2], x[3], f"{x[4]:.3f}", f"{x[5]:.3f}", 'head shifts_after_observed_min_ge_3', x[7])
    print(f"head shifts_after_observed_min_ge_3 overall: {sum(1 for x in nodes if x[7])} of {len(nodes)}")
    heads_with_drop = [x[0] for x in nodes if observe(C, x[0]).visible_drop]
    node_drops = sum(observe(C, H*3**K - c).visible_drop for H, K, c, *_ in nodes)
    print(f"visible drops of H: {len(heads_with_drop)} rows ({len(set(heads_with_drop))} heads)")
    print(f"visible drops of Z: {node_drops} rows")
    # censoring: heads whose longest block reaches the table edge
    cens = sum(1 for r in rows if r[4] >= 0 and r[4] >= r[5] - 1)
    print(f"heads with a node whose W is within 1 of the c = 1 edge: {cens}")


if __name__ == '__main__':
    main()

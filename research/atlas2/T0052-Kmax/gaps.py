"""T0052: integer gap C(Z) - C*_obs(H) - 3K for the negative-sharing candidates of negshare.py, and its relation to C(c).
Usage: python3 gaps.py <cost.bin> lo hi
"""
import sys, math, collections
import numpy as np

LOG3 = math.log(3)


def main():
    C = np.memmap(sys.argv[1], dtype=np.uint8, mode='r')
    LIM = len(C) - 1
    lo, hi = int(sys.argv[2]), int(sys.argv[3])
    gap = collections.Counter()
    gap_vs_cc = collections.Counter()
    sumsplit = 0
    total = 0
    for H in range(max(lo, 2), hi):
        if H % 3 == 0:
            continue
        best, j, n = None, 0, H
        while n <= LIM:
            v = int(C[n]) - 3 * j
            best = v if best is None or v < best else best
            j += 1; n *= 3
        dst = best - 3 * math.log(H) / LOG3
        K = 1
        while H * 3 ** K - 1 <= LIM:
            for c in range(1, min(242, 3 ** K - 1) + 1):
                if c % 3 == 0:
                    continue
                Z = H * 3 ** K - c
                if Z > LIM:
                    continue
                dZ = int(C[Z]) - 3 * math.log(Z) / LOG3
                if dZ < dst - 0.93:
                    total += 1
                    g = int(C[Z]) - best - 3 * K
                    gap[g] += 1
                    gap_vs_cc[(g, int(C[c]))] += 1
                    # is 3^K H = Z + c a cheapest-split witness? (C(3^K H) = C(Z) + C(c))
                    if int(C[H * 3 ** K]) == int(C[Z]) + int(C[c]):
                        sumsplit += 1
            K += 1
    print(f"heads {lo} <= H < {hi}: candidates {total}")
    print("gap g = C(Z) - C*_obs(H) - 3K :", dict(sorted(gap.items())))
    print("(g, C(c)) :", dict(sorted(gap_vs_cc.items())))
    print(f"candidates with C(3^K H) = C(Z) + C(c): {sumsplit}")


if __name__ == '__main__':
    main()

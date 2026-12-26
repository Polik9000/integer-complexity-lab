"""T0052 red team: is the restriction 3 not | c in negshare.py harmless?  For c = 3^v c0 (v >= 1, 3 not | c0),
Z = H 3^K - c = 3^v (H 3^(K-v) - c0) has the same block length W, but delta(Z) <= delta(Z/3^v) (C(3x) <= C(x) + 3), so a
3 | c candidate need not be a shifted copy of a 3 not | c candidate. Counts the 3 | c candidates whose reduced node
(H, K - v, c0) is NOT a candidate, and the largest W among them.
Usage: python3 check3c.py <cost.bin> lo hi [cmax]
"""
import sys, math, mmap

L3 = math.log(3)


def len3(n):
    L, p = 0, 1
    while p <= n:
        p *= 3; L += 1
    return L


def main():
    path, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    cmax = int(sys.argv[4]) if len(sys.argv) > 4 else 728
    fh = open(path, 'rb')
    T = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
    LIM = len(T) - 1
    tot = new = 0
    newW = []
    for H in range(max(lo, 2), hi):
        if H % 3 == 0:
            continue
        Ls, n = [], H
        while n <= LIM:
            Ls.append(T[n] - 3 * len(Ls)); n *= 3
        thr = min(Ls) - 3 * math.log(H) / L3 - 0.93

        def cand(K, c):
            Z = H * 3 ** K - c
            return Z <= LIM and T[Z] - 3 * math.log(Z) / L3 < thr

        K = 1
        while H * 3 ** K - 1 <= LIM:
            for c in range(3, min(cmax, 3 ** K - 1) + 1, 3):
                if not cand(K, c):
                    continue
                tot += 1
                v, c0 = 0, c
                while c0 % 3 == 0:
                    c0 //= 3; v += 1
                if not cand(K - v, c0):
                    new += 1
                    newW.append((K - len3(c), H, K, c))
            K += 1
    newW.sort(reverse=True)
    print(f"heads {lo} <= H < {hi}, 3 | c <= {cmax}: candidates {tot}, not a shifted copy of a 3-free-c candidate: {new}")
    print("largest W among the new ones (W, H, K, c):", newW[:10])


if __name__ == '__main__':
    main()

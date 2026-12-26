"""T0052 red team: independent re-implementation of the negative-sharing scan (negshare.py), written without reading
its loop structure line by line: stdlib mmap instead of numpy, integer len3, explicit margin bookkeeping.

For heads lo <= H < hi, 3 does not divide H:
  Lstar(H) = min_j C(3^j H) - 3j over 3^j H <= LIM (observed stable cost), jmin = first argmin, J = last admissible j,
  stable  <=> J - jmin >= 3   (PREREG rule),
  node Z = H 3^K - c, 1 <= c <= cmax, c < 3^K, Z <= LIM, candidate <=> C(Z) - 3 log3 Z < Lstar(H) - 3 log3 H - 0.93,
  W = K - len3(c), side <=> W >= len3(H) + len3(c) + 2.
Variants: --with3c also allows 3 | c (reported separately); cmax may exceed 242.
Usage: python3 my_negshare.py <cost.bin> lo hi [cmax] [--with3c] [--dump FILE]
"""
import sys, math, mmap
from collections import Counter

L3 = math.log(3)


def len3(n):
    L, p = 0, 1
    while p <= n:
        p *= 3; L += 1
    return L


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    with3c = '--with3c' in sys.argv
    dump = None
    if '--dump' in sys.argv:
        dump = sys.argv[sys.argv.index('--dump') + 1]
        args = [a for a in args if a != dump]
    path, lo, hi = args[0], int(args[1]), int(args[2])
    cmax = int(args[3]) if len(args) > 3 else 242
    f = open(path, 'rb')
    T = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
    LIM = len(T) - 1
    pts = side_pts = w6_pts = 0
    nodes = []
    minmargin = float('inf')
    for H in range(max(lo, 2), hi):
        if H % 3 == 0:
            continue
        Ls, n = [], H
        while n <= LIM:
            Ls.append(T[n] - 3 * len(Ls)); n *= 3
        best = min(Ls)
        jmin = Ls.index(best)
        stable = (len(Ls) - 1 - jmin) >= 3
        thr = best - 3 * math.log(H) / L3 - 0.93
        lH = len3(H)
        K = 1
        while True:
            base = H * 3 ** K
            if base - 1 > LIM:
                break
            top = min(cmax, 3 ** K - 1)
            for c in range(1, top + 1):
                if c % 3 == 0 and not with3c:
                    continue
                Z = base - c
                if Z > LIM:
                    continue
                lc = len3(c)
                W = K - lc
                sd = W >= lH + lc + 2
                if c % 3 != 0:
                    pts += 1; side_pts += sd; w6_pts += (W >= 6)
                dZ = T[Z] - 3 * math.log(Z) / L3
                m = thr - dZ
                if abs(m) < minmargin:
                    minmargin = abs(m)
                if m > 0:
                    nodes.append((H, K, c, W, dZ, thr + 0.93, sd, stable, T[Z] - best - 3 * K, T[c]))
            K += 1
    main3 = [x for x in nodes if x[2] % 3 != 0]
    extra = [x for x in nodes if x[2] % 3 == 0]
    print(f"heads {lo} <= H < {hi}, cmax {cmax}, with3c {with3c}")
    print(f"points (3 not | c): {pts}, side-regime points: {side_pts}, points with W >= 6: {w6_pts}")
    print(f"min |margin| over all tested points: {minmargin:.3e}")
    for name, S in (('3 not | c', main3), ('3 | c (extra)', extra)):
        if not S and name.startswith('3 |') and not with3c:
            continue
        print(f"[{name}] candidates {len(S)}, heads {len(set(x[0] for x in S))}, side {sum(x[6] for x in S)}, "
              f"stable {sum(x[7] for x in S)}, W>=6 {sum(x[3] >= 6 for x in S)}, "
              f"P3' viol {sum(x[3] > 3 * (x[4] + 0.93) - 4 for x in S)}, P3 viol {sum(x[3] > 3 * (x[4] + 0.93) - 5 for x in S)}")
        print(f"   W histogram {dict(sorted(Counter(x[3] for x in S).items()))}")
        print(f"   gap g = C(Z)-Lstar-3K {dict(sorted(Counter(x[8] for x in S).items()))}")
        print(f"   max W - 3(delta(Z)+0.93): {max((x[3] - 3 * (x[4] + 0.93) for x in S), default=None)}")
        for d in (2, 2.5, 3, 3.5, 4, 4.5, 5, 6):
            ws = [x[3] for x in S if x[4] < d - 0.93]
            print(f"   d={d}: W_neg^obs={max(ws) if ws else '-'} ({len(ws)})")
        top = sorted(S, key=lambda x: (-x[3], x[0], x[1], x[2]))[:12]
        for x in top:
            print("     ", x[0], x[1], x[2], x[3], f"{x[4]:.3f}", f"{x[5]:.3f}", 'side' if x[6] else '-', 'stable' if x[7] else 'UNSTABLE')
    if dump:
        with open(dump, 'w') as g:
            for x in sorted(main3):
                g.write(f"{x[0]} {x[1]} {x[2]} {x[3]} {x[6]} {x[7]}\n")


if __name__ == '__main__':
    main()

"""Reconstruct Altman's 'around 3%' (A45 p. 10): table to 3^15, detect any drop
while data last; report several denominators. Reads the cost table (uint8)."""
import mmap, sys
T = 3**15
with open(sys.argv[1], 'rb') as fh:
    c = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
    det = det3 = 0; checkable = checkable3 = 0; coprime = 0
    for n in range(1, T + 1):
        t = n % 3 != 0
        coprime += t
        if 3 * n > T:
            continue
        checkable += 1; checkable3 += t
        L0 = c[n]; m = n; j = 0; hit = False
        while 3 * m <= T:
            m *= 3; j += 1
            if c[m] - 3 * j < L0:
                hit = True; break
        det += hit; det3 += hit and t
    print(f"table to 3^15 = {T}")
    print(f"detected unstable: {det} (3 !| n: {det3})")
    print(f"/ all n <= 3^15: {det/T:.4%}   / n <= 3^14 (>= 1 check): {det/checkable:.4%}")
    print(f"3 !| n: / all {det3/coprime:.4%}   / checkable {det3/checkable3:.4%}")

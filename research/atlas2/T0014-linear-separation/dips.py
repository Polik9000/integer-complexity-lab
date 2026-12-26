"""T0014, Věta 3: check C(3^k + b) <= 3k + p + q + 1 < 3k + s(b) for b = 3^m - 1 - 3^j, m = 2^p, k = j + m 2^q,
using the identity 3^k + b = (3^m - 1)(3^j R + 1), R = (3^{m 2^q} - 1)/(3^m - 1), and the exact table where 3^k + b fits.
Usage: python3 -I dips.py cost.bin"""
import mmap, sys
f = open(sys.argv[1], 'rb'); C = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); N = len(C) - 1
def s3(x):
    t = 0
    while x: t += x % 3; x //= 3
    return t
n_table = 0; ok = True
for p in (1, 2, 3, 4):
    m = 2**p
    for j in range(m):
        b = 3**m - 1 - 3**j; assert s3(b) == 2*m - 1
        for q in range(0, 2*m - p - 2):
            k = j + m * 2**q; R = (3**(m * 2**q) - 1) // (3**m - 1)
            if k > 200: break                       # identity check only for moderate k
            assert (3**m - 1) * (3**j * R + 1) == 3**k + b
            if 3**k + b <= N:
                n_table += 1; good = C[3**k + b] <= 3*k + p + q + 1 < 3*k + 2*m - 1; ok &= good
                print(f"p={p} j={j} b={b} q={q} k={k}: C={C[3**k+b]} bound={3*k+p+q+1} formula={3*k+2*m-1} {good}")
print('table cases', n_table, 'all consistent:', ok)

"""T0016: empirical onset of the single-drop formula for the T0007 family.
a = 3^l + c, c = sum_{i<r} 3^{l_i} + 11 (3 <= l_1 < ... < l_{r-1} < l), b = (a+1)/3, N = a 3^k + b.
Expected eventual value (T0007 Lemma 1, a stable): C(N) = 3k + C_*(a) + 2 + r.  For every family member in the 4e9 table
report onset = 1 + last k (1 <= k, N <= 4e9) where C(N) - 3k differs from C_*(a) + 2 + r (0 if never), with C_*(a)
approximated from above by the table minimum.  Usage: python3 -I famonset.py cost.bin R [lmin lmax]"""
import itertools, mmap, sys
f = open(sys.argv[1], 'rb'); C = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ); N = len(C) - 1
R = int(sys.argv[2]); lmin = int(sys.argv[3]) if len(sys.argv) > 3 else 3; lmax = int(sys.argv[4]) if len(sys.argv) > 4 else 20
def cs(x):
    b, p, j = 10**9, 1, 0
    while x * p <= N: b = min(b, C[x * p] - 3 * j); p *= 3; j += 1
    return b
for l in range(lmin, lmax + 1):
    for low in itertools.combinations(range(3, l), R - 1):
        c = 11 + sum(3**e for e in low); a = 3**l + c
        if a > N: continue
        b = (a + 1) // 3; target = cs(a) + 2 + R; onset = 0; kmax = 0; k = 1
        while a * 3**k + b <= N:
            kmax = k
            if C[a * 3**k + b] - 3 * k != target: onset = k + 1
            k += 1
        print(R, l, ' '.join(map(str, low)) or '-', kmax, onset, cs(a), C[a], target)

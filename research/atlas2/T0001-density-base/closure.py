"""Certified counterexamples to closure of the unstable set under multiplication.
An n is certified unstable by an observed drop; m*n is certified stable if for some
observed j no drop occurs in steps 1..j and delta(3^j m n) < delta(107)
(Altman, Integers 18 (2018) A45, Thm 9(2)); the comparison is exact in integers."""
import mmap, sys
with open(sys.argv[1], 'rb') as fh:
    c = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
N = len(c) - 1
def below107(m):              # delta(m) < delta(107), m != 1
    return m != 1 and 107**3 * 3**c[m] < 3**16 * m**3
def traj(n):
    L = [c[n]]; m = n
    while 3 * m <= N:
        m *= 3; L.append(c[m] - 3 * (len(L)))
    return L
def unstable_cert(n):
    L = traj(n); return any(L[j] < L[j-1] for j in range(1, len(L)))
def stable_cert(n):
    L = traj(n); m = n
    for j in range(len(L)):
        if j: m *= 3
        if j and L[j] < L[j-1]: return None
        if below107(m): return j
    return None
U = [n for n in range(1, 5000) if unstable_cert(n)]
print("certified-unstable n < 5000:", len(U), "first:", U[:12])
found = []
for n in U[:40]:
    for m in range(2, 200):
        if m % 3 == 0: continue
        j = stable_cert(m * n)
        if j is not None:
            found.append((n, m, m * n, j)); break
for n, m, p, j in found[:15]:
    print(f"n={n} unstable, m={m}, n*m={p} stable: delta(3^{j}*{p}) < delta(107), C={c[p]}, C(n)+C(m)={c[n]+c[m]}")
print("n with no multiplier found (m<200):", [n for n in U[:40] if n not in {f[0] for f in found}])

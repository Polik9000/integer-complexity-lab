"""T0039 data. For members a = 3^l + sum_i 3^{l_i} + 11 of the block family of T0034 (l_i = G(3+2i+t_i), t_i in {0,1},
i < n, l = G(3+2n)+1, r = n+1) compute:
  - coprime: gcd(a, prod_{m=1}^{l} (3^m - 1)) == 1, i.e. mu(a) >= 2 (Lemma 2 of README);
  - rough(y): no prime factor < y.
Usage: python3 mu_data.py G n samples seed
Members are drawn WITHOUT replacement (all 2^n members if 2^n <= samples); the line reports the number of distinct members.
(Red team T found that the first version drew with replacement.)
"""
import sys, random, math
G, n, S, seed = map(int, sys.argv[1:5])
l = G*(3+2*n)+1
PI = 1
for m in range(1, l+1): PI *= 3**m - 1
def primes(lim):
    s = bytearray([1])*(lim+1); s[0]=s[1]=0
    for i in range(2, int(lim**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(lim+1) if s[i]]
P = primes(10**5)
rng = random.Random(seed); cop = 0; rough = {100: 0, 10**4: 0, 10**5: 0}; both = 0
codes = range(2**n) if 2**n <= S else rng.sample(range(2**n), S)
S = len(codes)
for u in codes:
    a = 3**l + 11 + sum(3**(G*(3+2*i+((u >> i) & 1))) for i in range(n))
    c = math.gcd(a, PI) == 1; cop += c
    small = [p for p in P if a % p == 0]
    for y in rough: rough[y] += all(p >= y for p in small)
    both += c and all(p >= 100 for p in small)
print(f"G={G} n={n} l={l} r={n+1} distinct members={S}: coprime to prod(3^m-1) {cop}/{S}; rough y=100: {rough[100]}, y=1e4: {rough[10**4]}, y=1e5: {rough[10**5]}; coprime and 100-rough: {both}")

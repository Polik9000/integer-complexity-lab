/* T0014: product part of separation, cost formulation.  For N = a 3^k + b (a in [A0,A1], b in [B0,B1], b >= 1):
 * a tight product N = d f (C(d) + C(f) = C(N), 1 < d <= f) "crosses" if not (d | b and d | a 3^k).
 * onset(a,b) = 1 + last k with a crossing tight product (0 if none).  Output: a b kmax onset Cs(a) s(b) worst_d.
 * Exact table; factorization by trial division with primes up to 65536. */
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
static const uint8_t *C; static uint64_t N;
static int primes[7000], np;
static int cs(uint64_t x) { int b = 1 << 30; uint64_t p = 1; for (int j = 0; x * p <= N; ++j, p *= 3) { int L = (int)C[x*p] - 3*j; if (L < b) b = L; } return b; }
static int dsum(uint64_t b) { int s = 0; for (; b; b /= 3) s += b % 3; return s; }
/* returns smallest crossing tight divisor d (0 if none) */
static uint64_t crossing(uint64_t n, uint64_t A3, uint64_t b) {
    uint64_t f[64]; int e[64], nf = 0; uint64_t t = n;
    for (int i = 0; i < np && (uint64_t)primes[i]*primes[i] <= t; ++i) if (t % primes[i] == 0) { f[nf] = primes[i]; e[nf] = 0; while (t % primes[i] == 0) { t /= primes[i]; e[nf]++; } nf++; }
    if (t > 1) { f[nf] = t; e[nf++] = 1; }
    int idx[64] = {0}; uint64_t best = 0;
    for (;;) { uint64_t d = 1; for (int i = 0; i < nf; ++i) for (int k = 0; k < idx[i]; ++k) d *= f[i];
        if (d > 1 && d * d <= n && (int)C[d] + (int)C[n / d] == (int)C[n] && !(b % d == 0 && A3 % d == 0)) { if (!best || d < best) best = d; }
        int i = 0; while (i < nf && idx[i] == e[i]) { idx[i] = 0; ++i; } if (i == nf) break; idx[i]++; }
    return best;
}
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st); N = st.st_size - 1;
    C = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    for (int p = 2; p < 65536; ++p) { int ok = 1; for (int q = 2; q * q <= p; ++q) if (p % q == 0) { ok = 0; break; } if (ok) primes[np++] = p; }
    uint64_t A0 = atoll(argv[2]), A1 = atoll(argv[3]), B0 = atoll(argv[4]), B1 = atoll(argv[5]);
    for (uint64_t a = A0; a <= A1; ++a) { if (a % 3 == 0) continue; int ca = cs(a);
        for (uint64_t b = B0; b <= B1; ++b) {
            int km = 0, on = 0; uint64_t wd = 0, p = 3;
            for (int k = 1; a * p + b <= N; ++k, p *= 3) { km = k; uint64_t d = crossing(a*p + b, a*p, b); if (d) { on = k + 1; wd = d; } }
            printf("%llu %llu %d %d %d %d %llu\n", (unsigned long long)a, (unsigned long long)b, km, on, ca, dsum(b), (unsigned long long)wd);
        } }
    return 0;
}

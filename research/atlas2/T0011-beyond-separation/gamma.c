/* T0011 follow-up: the gamma-margin for the T0007 family a = 3^l + c, c = sum_{i<r} 3^{l_i} + 11 (3 <= l_1 < ... < l_{r-1} < l).
 * gamma(a) = min over divisors 1 < d < a of C*(d) + C*(a/d) - C*(a); C* approximated from above by the table minimum of
 * L_j over 3^j x <= N (for a itself this is C(a) when a > N/3). Needed in T0007 Lemma 1: gamma(a) > r + 2 = s(b).
 * Output per tuple: r l l_{r-1} gamma Cstar(a) C(a) (gamma = 999 if a is prime). */
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
static const uint8_t *C; static uint64_t N;
static int cs(uint64_t x) { int b = 1 << 30; uint64_t p = 1; for (int j = 0; x * p <= N; ++j, p *= 3) { int L = (int)C[x*p] - 3*j; if (L < b) b = L; } return b; }
static int primes[8000], np;
static int gam(uint64_t a) {
    uint64_t f[64]; int e[64], nf = 0; uint64_t t = a;
    for (int i = 0; i < np && (uint64_t)primes[i]*primes[i] <= t; ++i) if (t % primes[i] == 0) { f[nf] = primes[i]; e[nf] = 0; while (t % primes[i] == 0) { t /= primes[i]; e[nf]++; } nf++; }
    if (t > 1) { f[nf] = t; e[nf++] = 1; }
    if (nf == 1 && e[0] == 1) return 999;
    int best = 1 << 30; int idx[64] = {0};
    for (;;) { uint64_t d = 1; for (int i = 0; i < nf; ++i) for (int k = 0; k < idx[i]; ++k) d *= f[i];
        if (d > 1 && d < a && d * d <= a) { int v = cs(d) + cs(a / d); if (v < best) best = v; }
        int i = 0; while (i < nf && idx[i] == e[i]) { idx[i] = 0; ++i; } if (i == nf) break; idx[i]++; }
    return best - cs(a);
}
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st); N = st.st_size - 1;
    C = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    for (int p = 2; p < 70000; ++p) { int ok = 1; for (int q = 2; q * q <= p; ++q) if (p % q == 0) { ok = 0; break; } if (ok) primes[np++] = p; }
    int R = atoi(argv[2]);
    /* enumerate subsets of positions 3..19 of size r-1 for c, then l > max */
    for (uint32_t m = 0; m < (1u << 17); ++m) { if (__builtin_popcount(m) != R - 1) continue;
        uint64_t c = 11, p = 27; int top = 2;
        for (int i = 0; i < 17; ++i, p *= 3) if (m >> i & 1) { c += p; top = i + 3; }
        uint64_t q = 1; for (int i = 0; i <= top; ++i) q *= 3;   /* q = 3^{top+1} */
        for (int l = top + 1; ; ++l, q *= 3) { uint64_t a = q + c; if (a > N) break;
            printf("%d %d %d %d %d %d\n", R, l, top, gam(a), cs(a), (int)C[a]); }
    }
    return 0;
}

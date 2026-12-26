/* T0011 / H-0009: the subtraction inequality.
 * sigma(a,c,k) = C(a 3^k - c) - 3k - C*(a);  R*(c) = max_{b>=0} (s(b) - C(b+c)).
 * R*(c) is exact: b with ternary length L contributes at most 2L - 3(L-1) = 3 - L (C(b+c) >= 3 log3(b+c) > 3(L-1)),
 * so b is scanned by length until 3 - L < current maximum.
 * C*(a) is approximated from above by min_j L_j(a) over 3^j a <= N: this can only lower sigma (conservative).
 * Range: 1 <= c <= min(CM, 3^{k/2}).  Violation: sigma <= R*(c).
 * Mode R:   ./subtract table 0 0 CM            -> prints R*(c)
 * Mode A:   ./subtract table A0 A1 CM          -> per a: a kmax onset Cstar Kobs worst_c worst_sigma
 *           onset = 1 + last k with a violation (0 if none). */
#include <fcntl.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
static int dsum(uint64_t b) { int s = 0; for (; b; b /= 3) s += b % 3; return s; }
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *C = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    uint64_t A0 = strtoull(argv[2], 0, 10), A1 = strtoull(argv[3], 0, 10); int CM = atoi(argv[4]);
    static int R[4096];
    for (int c = 1; c <= CM; ++c) {
        int best = -(int)C[c];                      /* b = 0 */
        uint64_t lo = 1, hi = 3;                    /* lengths L = 1, 2, ...: b in [3^{L-1}, 3^L) */
        for (int L = 1; 3 - L >= best; ++L, lo = hi, hi *= 3) {
            if (hi + c > N) { fprintf(stderr, "R*(%d): table too small\n", c); return 1; }
            for (uint64_t b = lo; b < hi; ++b) { int v = dsum(b) - (int)C[b + c]; if (v > best) best = v; }
        }
        R[c] = best;
    }
    if (A0 == 0) { for (int c = 1; c <= CM; ++c) printf("%d %d\n", c, R[c]); return 0; }
    for (uint64_t a = A0; a <= A1; ++a) { if (a % 3 == 0) continue;
        int cs = 1 << 30, kobs = 0; uint64_t p = 1;
        for (int j = 0; a * p <= N; ++j, p *= 3) { int L = (int)C[a*p] - 3*j; if (L < cs) { cs = L; kobs = j; } }
        int kmax = 0, onset = 0, wc = 0, ws = 0; p = 3; uint64_t q = 1;      /* q = floor(3^{k/2}) tracked exactly */
        for (int k = 1; a * p <= N; ++k, p *= 3) {
            kmax = k; q = (uint64_t)floor(sqrt((double)p) + 1e-9); while ((q+1)*(q+1) <= p) ++q; while (q*q > p) --q;
            for (uint64_t c = 1; c <= (uint64_t)CM && c <= q && c < a*p; ++c) {
                int s = (int)C[a*p - c] - 3*k - cs;
                if (s <= R[c]) { onset = k + 1; wc = (int)c; ws = s; }
            }
        }
        printf("%llu %d %d %d %d %d %d\n", (unsigned long long)a, kmax, onset, cs, kobs, wc, ws);
    }
    return 0;
}

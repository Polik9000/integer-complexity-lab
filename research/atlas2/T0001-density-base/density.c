/* T0001: censored measurement of unstable numbers from an exact table C(1..N).
 * Input: uint8 cost table (byte n = C(n), byte 0 = 0), as written by
 * algorithms/c/complexity_table.c.  Output: JSON lines on stdout.
 *
 * L_j(n) = C(3^j n) - 3j is known for j <= Jmax(n) = max{j : 3^j n <= N}.
 * d_j = L_{j-1} - L_j.  A drop observed at j <= J certifies instability.
 * Stability certificate (Altman, Integers 18 (2018) A45, Thm 9(2)): every m != 1
 * with delta(m) < delta(107) is stable.  delta(m) < delta(107) is decided exactly:
 *   C(m) - 3 log3 m < 16 - 3 log3 107  <=>  107^3 * 3^C(m) < 3^16 * m^3.
 * If this holds for m = 3^j n (j observed), then all drops after j vanish, so
 * K(n), Delta(n) are known exactly ("resolved").
 */
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>

typedef unsigned __int128 u128;
#define JM 18
#define NB 40

static const uint8_t *c;
static uint64_t N;
static u128 pow3[90];

static int below107(uint64_t m) {          /* delta(m) < delta(107), m != 1 */
    /* 107^3 3^C(m) < 3^16 m^3, split by the sign of C(m) - 16 so that nothing
     * overflows for m <= 4.2e9 and C(m) <= 90 (both sides < 2^128). */
    u128 m3 = (u128)m*m*m;
    if (c[m] >= 16) return (u128)107*107*107 * pow3[c[m]-16] < m3;
    return (u128)107*107*107 < pow3[16-c[m]] * m3;
}

int main(int argc, char **argv) {
    if (argc < 2) return 2;
    int fd = open(argv[1], O_RDONLY); struct stat st;
    if (fd < 0 || fstat(fd, &st)) return 2;
    N = (uint64_t)st.st_size - 1;
    c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    if (c == MAP_FAILED) return 2;
    pow3[0] = 1; for (int i = 1; i < 90; ++i) pow3[i] = pow3[i-1]*3;

    /* counters indexed [horizon J][block b][class] ; class bit: 0 all n, 1 only 3 !| n */
    static uint64_t cnt[JM+1][NB][2], unst[JM+1][NB][2], resS[JM+1][NB][2], resU[JM+1][NB][2];
    static uint64_t first[JM+1][NB][2];      /* first drop at exactly j (no censoring for j<=Jmax) */
    static uint64_t atrisk[JM+1][NB][2];     /* n with Jmax>=j and no drop before j */
    static uint64_t firstK[JM+1][NB][2];     /* resolved unstable with K exactly k (uses all data) */
    static uint64_t anomaly = 0;
    uint64_t top = N/3;
    for (uint64_t n = 1; n <= top; ++n) {
        int b = 63 - __builtin_clzll(n);
        int t = (n % 3) != 0;
        int L[JM+2]; uint64_t m = n; int J = 0;
        L[0] = c[n];
        while (J < JM && m <= N/3) { m *= 3; ++J; L[J] = c[m] - 3*J; }
        /* J = Jmax(n) (capped at JM) */
        int fd_ = 0;            /* first drop index */
        int res = 0;            /* first j at which 3^j n certified stable (+1), 0 none */
        uint64_t mm = n;
        for (int j = 0; j <= J; ++j) {
            if (j) { mm *= 3; if (L[j] > L[j-1]) anomaly++; if (!fd_ && L[j] < L[j-1]) fd_ = j; }
            if (!res && mm != 1 && below107(mm)) res = j+1;
        }
        for (int j = 1; j <= J; ++j) {
            if (!fd_ || fd_ >= j) { atrisk[j][b][0]++; if (t) atrisk[j][b][1]++; }
            if (fd_ == j) { first[j][b][0]++; if (t) first[j][b][1]++; }
        }
        for (int H = 1; H <= J; ++H) {   /* horizon H: use steps <= H only */
            int u = fd_ && fd_ <= H;
            int r = res && res-1 <= H;
            cnt[H][b][0]++; if (t) cnt[H][b][1]++;
            if (u) { unst[H][b][0]++; if (t) unst[H][b][1]++; }
            if (r && !u) { resS[H][b][0]++; if (t) resS[H][b][1]++; }
            if (r && u) { resU[H][b][0]++; if (t) resU[H][b][1]++; }
        }
        if (res && fd_) {               /* exact K: last drop index <= res-1 */
            int K = 0; for (int j = 1; j < res && j <= J; ++j) if (L[j] < L[j-1]) K = j;
            if (K <= JM) { firstK[K][b][0]++; if (t) firstK[K][b][1]++; }
        }
    }
    printf("{\"N\":%" PRIu64 ",\"monotonicity_violations\":%" PRIu64 "}\n", N, anomaly);
    for (int H = 1; H <= JM; ++H) for (int b = 0; b < NB; ++b) for (int t = 0; t < 2; ++t) {
        if (!cnt[H][b][t] && !atrisk[H][b][t]) continue;
        printf("{\"H\":%d,\"block\":%d,\"coprime3\":%d,\"n\":%" PRIu64 ",\"unstable\":%" PRIu64
               ",\"stable_certified\":%" PRIu64 ",\"unstable_resolved\":%" PRIu64
               ",\"atrisk\":%" PRIu64 ",\"first\":%" PRIu64 ",\"resolvedK\":%" PRIu64 "}\n",
               H, b, t, cnt[H][b][t], unst[H][b][t], resS[H][b][t], resU[H][b][t],
               atrisk[H][b][t], first[H][b][t], firstK[H][b][t]);
    }
    return 0;
}

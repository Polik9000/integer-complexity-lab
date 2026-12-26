/* EXP-0021 (T0058): tightness shares, first-step hazard by defect, sum witnesses.
   Input: the exact table C(0..N), N = 4e9, one byte per n (EXP-0011, SHA-256 3e0f0db5...7284).
   Output: JSON lines on stdout. Single thread. Compile: cc -O2 -o stats stats.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <fcntl.h>
#include <unistd.h>
#include <sys/mman.h>

static uint64_t NTAB = 4000000000ULL;
#define NB 33
#define ND 40
#define JMAX 100

static uint8_t *C;

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: stats cost.bin [N]\n"); return 1; }
    if (argc > 2) NTAB = strtoull(argv[2], NULL, 10);
    int fd = open(argv[1], O_RDONLY);
    if (fd < 0) { perror("open"); return 1; }
    C = mmap(NULL, NTAB + 1, PROT_READ, MAP_PRIVATE, fd, 0);
    if (C == MAP_FAILED) { perror("mmap"); return 1; }
    printf("{\"sanity\":[%d,%d,%d,%d,%d,%d]}\n", C[1], C[2], C[6], C[107], C[299], C[897]);

    /* S1: tightness t_x(b) = share of n (3 does not divide n, x n <= N) with C(xn) = C(x) + C(n). */
    const uint64_t xs[] = {2, 4, 5, 7, 8, 10, 11, 107};
    for (int xi = 0; xi < 8; xi++) {
        uint64_t x = xs[xi], lim = NTAB / x;
        for (int b = 1; b < NB; b++) {
            uint64_t lo = 1ULL << b, hi = (1ULL << (b + 1)) - 1;
            if (lo > lim) break;
            int full = hi <= lim;
            if (!full) hi = lim;
            uint64_t tot = 0, tight = 0;
            for (uint64_t n = lo; n <= hi; n++) {
                if (n % 3 == 0) continue;
                tot++;
                if (C[x * n] == C[x] + C[n]) tight++;
            }
            printf("{\"S\":1,\"x\":%llu,\"b\":%d,\"full\":%d,\"tot\":%llu,\"tight\":%llu}\n",
                   (unsigned long long)x, b, full, (unsigned long long)tot, (unsigned long long)tight);
        }
    }
    fflush(stdout);

    /* S2, S3: for 3 does not divide n, 3n <= N. F1: C(3n) <= C(n) + 2. */
    static uint64_t tot[NB][ND], f1[NB][ND], cnt[NB], nf1[NB], w1[NB], wsum[NB];
    static double sdel[NB];
    const double l3 = log(3.0);
    uint64_t lim = NTAB / 3;
    for (uint64_t n = 2; n <= lim; n++) {
        if (n % 3 == 0) continue;
        int b = 63 - __builtin_clzll(n);
        double del = C[n] - 3.0 * log((double)n) / l3;
        int d = (int)floor(del);
        if (d < 0) d = 0;
        if (d >= ND) d = ND - 1;
        cnt[b]++; sdel[b] += del; tot[b][d]++;
        int cn = C[n];
        if (C[3 * n] <= cn + 2) {
            f1[b][d]++; nf1[b]++;
            uint64_t m = 3 * n;
            if (C[m - 1] + 1 <= cn + 2) w1[b]++;
            int ok = 0;
            for (uint64_t j = 1; j <= JMAX && j < m; j++)
                if (C[m - j] + C[j] <= cn + 2) { ok = 1; break; }
            if (ok) wsum[b]++;
        }
    }
    for (int b = 1; b < NB; b++) {
        if (!cnt[b]) continue;
        uint64_t hi = (1ULL << (b + 1)) - 1;
        printf("{\"S\":2,\"b\":%d,\"full\":%d,\"cnt\":%llu,\"mean_delta\":%.6f,\"f1\":%llu,\"w1\":%llu,\"wsum\":%llu,\"bins\":[",
               b, hi <= lim, (unsigned long long)cnt[b], sdel[b] / cnt[b], (unsigned long long)nf1[b],
               (unsigned long long)w1[b], (unsigned long long)wsum[b]);
        int first = 1;
        for (int d = 0; d < ND; d++) {
            if (!tot[b][d]) continue;
            printf("%s[%d,%llu,%llu]", first ? "" : ",", d, (unsigned long long)tot[b][d], (unsigned long long)f1[b][d]);
            first = 0;
        }
        printf("]}\n");
    }
    return 0;
}

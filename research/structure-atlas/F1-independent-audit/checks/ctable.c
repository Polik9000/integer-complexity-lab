/*
 * F1 audit: independent table of integer complexity C(n), 1 <= n <= N.
 *
 * Written for the F1 audit, separately from algorithms/c/complexity_table.c
 * and from the Atlas E checks.  Same mathematics (it is the definition):
 *
 *   C(1) = 1,
 *   C(n) = min( min_{d*e=n, 2<=d<=e} C(d)+C(e),  min_{1<=x<=n/2} C(x)+C(n-x) ).
 *
 * Products are pushed forward from finalized entries.  Sums are scanned for
 * x = 1, 2, ... and the scan stops as soon as no further split can beat the
 * current best: a formula with c leaves has value <= 3^(c/3), so
 * C(x)+C(n-x) >= 3 log_3(x(n-x)), and x(n-x) increases on [1, n/2].
 * A split can only help if C(x)+C(n-x) <= best-1, which needs
 * (x(n-x))^3 <= 3^(best-1).  We test this exactly in 128-bit arithmetic
 * by comparing x(n-x) with icbrt(3^(best-1)).
 *
 * Usage: ctable N OUTFILE  (OUTFILE gets N+1 bytes; byte n = C(n), byte 0 = 0)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef unsigned __int128 u128;

/* floor(cuberoot(v)) for v < 2^128, overflow-free: mid^3 <= v  <=>  mid^2 <= floor(v/mid) */
static int cube_le(uint64_t mid, u128 v) {
    if (mid == 0) return 1;
    return (u128)mid * mid <= v / mid;
}
static uint64_t icbrt_floor(u128 v) {
    uint64_t lo = 0, hi = 1ULL << 43;      /* (2^43)^3 = 2^129 > v */
    while (hi - lo > 1) {
        uint64_t mid = lo + (hi - lo) / 2;
        if (cube_le(mid, v)) lo = mid; else hi = mid;
    }
    return lo;
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s N OUT\n", argv[0]); return 2; }
    uint64_t N = strtoull(argv[1], NULL, 10);
    if (N < 2 || N > 2000000000ULL) { fprintf(stderr, "bad N\n"); return 2; }
    /* cap[c] = floor(cuberoot(3^c)) for c <= 80 */
    uint64_t cap[81];
    u128 p = 1;
    for (int c = 0; c <= 80; c++) { cap[c] = icbrt_floor(p); p *= 3; }

    uint8_t *C = malloc(N + 1);
    if (!C) { fprintf(stderr, "oom\n"); return 1; }
    for (uint64_t i = 0; i <= N; i++) C[i] = 255;
    C[0] = 0; C[1] = 1;
    for (uint64_t n = 2; n <= N; n++) {
        unsigned best = C[n];                /* from pushed products */
        unsigned c1 = (unsigned)C[n - 1] + 1;
        if (c1 < best) best = c1;
        for (uint64_t x = 2; x <= n / 2; x++) {
            if (best < 2) break;
            u128 prod = (u128)x * (n - x);
            if (prod > cap[best - 1]) break;
            unsigned c = (unsigned)C[x] + C[n - x];
            if (c < best) best = c;
        }
        C[n] = (uint8_t)best;
        /* push products n*m with 2 <= m <= n (both finalized) */
        for (uint64_t m = 2; m <= n && n * m <= N; m++) {
            unsigned c = (unsigned)C[n] + C[m];
            if (c < C[n * m]) C[n * m] = (uint8_t)c;
        }
    }
    /* products with m == n handled above; products d*e with d<e where e>n
       are pushed when e is processed (d <= e).  */
    FILE *f = fopen(argv[2], "wb");
    if (!f) { fprintf(stderr, "open\n"); return 1; }
    fwrite(C, 1, N + 1, f);
    fclose(f);
    uint64_t h = 1469598103934665603ULL;
    unsigned mx = 0;
    for (uint64_t i = 1; i <= N; i++) { h ^= C[i]; h *= 1099511628211ULL; if (C[i] > mx) mx = C[i]; }
    printf("N=%llu max=%u fnv1a=%016llx\n", (unsigned long long)N, mx, (unsigned long long)h);
    return 0;
}

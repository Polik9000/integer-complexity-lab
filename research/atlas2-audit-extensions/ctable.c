/* Third, independent table of integer complexity C(n), 0 <= n <= N.
 * Written for the review of PR #33 without reading table.cpp's loop structure in detail.
 * Output format: one byte per n, c[0] = 0, so the file is comparable by SHA-256 with EXP-0011.
 *
 * Correctness argument (all n >= 2):
 *   C(n) = min( min_{d | n, 2 <= d <= sqrt n} C(d) + C(n/d),  min_{1 <= a <= n/2} C(a) + C(n-a) ).
 * Products: segmented sieve over blocks [L, H) with H <= 2L, so every factor is < L and final.
 * Sums: let u be the best cost found so far (products and a = 1). A sum of cost t <= u - 1 has a
 * summand y of smaller cost i <= t/2, so y <= E(i) and n <= E(i) + E(t - i) <= E(i) + E(u - 1 - i),
 * where E(j) is the largest integer of complexity <= j (E(3m)=3^m, E(3m+1)=4*3^(m-1), E(3m+2)=2*3^m).
 * The smaller value a of the sum satisfies a <= y. Hence it suffices to try a <= E(imax), where
 * imax is the largest i <= (u-1)/2 with E(i) + E(u-1-i) >= n. Any a found lowers u; the bound
 * computed from the initial u stays valid because a smaller u only shrinks the admissible set.
 * A full O(n) check of all sums and divisors runs for n <= CHECK.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define CHECK 30000ULL

static uint64_t E[128];

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: ctable N out\n"); return 2; }
    uint64_t N = strtoull(argv[1], 0, 10);
    unsigned char *c = malloc(N + 1);
    if (!c) return 3;
    E[0] = 0; E[1] = 1; E[2] = 2; E[3] = 3; E[4] = 4;
    for (int j = 5; j < 128; j++) E[j] = E[j - 3] > (UINT64_MAX / 4) ? UINT64_MAX / 2 : 3 * E[j - 3];
    c[0] = 0; c[1] = 1;
    uint64_t L = 2;
    while (L <= N) {
        uint64_t H = 2 * L;
        if (H > L + (1ULL << 24)) H = L + (1ULL << 24);
        if (H > N + 1) H = N + 1;
        memset(c + L, 255, H - L);
        for (uint64_t d = 2; d * d < H; d++) {
            uint64_t m = (L + d - 1) / d;
            if (m < d) m = d;
            unsigned cd = c[d];
            for (uint64_t x = d * m; x < H; x += d, m++) {
                unsigned v = cd + c[m];
                if (v < c[x]) c[x] = (unsigned char)v;
            }
        }
        for (uint64_t x = L; x < H; x++) {
            unsigned u = c[x];
            if (c[x - 1] + 1u < u) u = c[x - 1] + 1u;
            int imax = 0;
            for (int i = 1; 2 * i <= (int)u - 1; i++)
                if (E[i] + E[u - 1 - i] >= x) imax = i;
            uint64_t cap = imax ? E[imax] : 0;
            if (cap > x / 2) cap = x / 2;
            for (uint64_t a = 2; a <= cap; a++) {
                unsigned v = c[a] + c[x - a];
                if (v < u) u = v;
            }
            c[x] = (unsigned char)u;
            if (x <= CHECK) {
                unsigned w = 255;
                for (uint64_t a = 1; a <= x / 2; a++) {
                    if (c[a] + c[x - a] < w) w = c[a] + c[x - a];
                    if (a >= 2 && x % a == 0 && c[a] + c[x / a] < w) w = c[a] + c[x / a];
                }
                if (w != u) { fprintf(stderr, "mismatch at %llu\n", (unsigned long long)x); return 4; }
            }
        }
        L = H;
    }
    FILE *f = fopen(argv[2], "wb");
    if (!f || fwrite(c, 1, N + 1, f) != N + 1) return 5;
    fclose(f);
    return 0;
}

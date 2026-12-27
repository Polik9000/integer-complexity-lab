/*
 * Audit of PR #34 (upper bound), agent review-upper.
 *
 * Reads an exact complexity table (byte n = ||n||, produced by
 * algorithms/c/complexity_table.c) and enumerates ALL optimal sum
 * decompositions n = x + y, 1 <= x <= y, C(n) = C(x) + C(y), for 4 <= n <= N.
 * For each one it checks the arithmetic facts used in UPPER.md / Lean:
 *
 *   gains          : 9 n^3 <= 8 * 3^C(x) * y^3               (exact, u128 with saturation)
 *   tight_sum_small: 3 len3(x) <= D + 4, D = Dmin(n)            (exact)
 *   sum_bridge     : 2 v3(n) <= s(y) + 2 len3(x)                (exact)
 *   large_addition : 3^(d-1) n^(3d) <= 3^(C(x) d) y^(3d), d = Dmin(n)+2, when y >= 12 d
 *                    (checked in the equivalent d-th-root form with long double logs;
 *                     the minimal slack is reported, cases with slack < 1e-9 are flagged)
 *   DefectLe.sum   : 3^C(y) <= 3^D y^3 with D = Dmin(n)        (exact via e3)
 *
 * Dmin(n) = least integer D >= 0 with 3^C(n) <= 3^D n^3 = max(0, C(n) - e3(n)),
 * e3(n) = max{e : 3^e <= n^3}.
 *
 * Enumeration of all optimal sums is complete: C(x)+C(y) >= 3 log3(x y)
 * (Selfridge), so an optimal sum needs (x(n-x))^3 <= 3^C(n); x(n-x) increases
 * on [1, n/2], so the loop stops at the first x violating it.
 *
 * Usage: optsum TABLE N     Output: summary on stdout.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>

typedef unsigned __int128 u128;
static const u128 SAT = ~(u128)0;

static u128 mul_sat(u128 a, u128 b) {
    if (a == 0 || b == 0) return 0;
    if (a > SAT / b) return SAT;
    return a * b;
}

static int len3(uint64_t n) { int l = 0; while (n) { n /= 3; l++; } return l; }
static int s3(uint64_t n) { int s = 0; while (n) { s += n % 3; n /= 3; } return s; }
static int v3(uint64_t n) { int v = 0; while (n && n % 3 == 0) { n /= 3; v++; } return v; }

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s TABLE N\n", argv[0]); return 2; }
    uint64_t N = strtoull(argv[2], NULL, 10);
    FILE *f = fopen(argv[1], "rb");
    if (!f) { perror("table"); return 1; }
    uint8_t *c = malloc(N + 1);
    if (!c || fread(c, 1, N + 1, f) != N + 1) { fprintf(stderr, "read failed\n"); return 1; }
    fclose(f);

    /* lim[k] = largest P with P^3 <= 3^k (k <= 80) */
    uint64_t lim[81];
    u128 p3 = 1;
    for (int k = 0; k <= 80; k++) {
        uint64_t lo = 0, hi = 1ULL << 43;
        while (lo < hi) {
            uint64_t mid = lo + (hi - lo + 1) / 2;
            u128 cc = (u128)mid * mid * mid;
            if (cc <= p3) lo = mid; else hi = mid - 1;
        }
        lim[k] = lo; p3 *= 3;
    }
    u128 pow3[81]; pow3[0] = 1;
    for (int k = 1; k <= 80; k++) pow3[k] = mul_sat(pow3[k-1], 3);

    uint64_t nsums = 0, nx1 = 0, nx2 = 0, nlarge = 0;
    uint64_t bad_gains = 0, bad_tight = 0, bad_bridge = 0, bad_large = 0, bad_dsum = 0, flagged = 0;
    long double min_ratio = 1e30L; uint64_t arg_ratio_n = 0, arg_ratio_x = 0;
    long double min_large_slack = 1e30L; uint64_t arg_large_n = 0, arg_large_x = 0; int arg_large_d = 0;
    int max_tight = -1000; uint64_t arg_tight_n = 0, arg_tight_x = 0;
    int max_bridge = -1000; uint64_t arg_bridge_n = 0, arg_bridge_x = 0;
    int maxD = 0;
    const long double L3 = logl(3.0L);

    for (uint64_t n = 4; n <= N; n++) {
        int cn = c[n];
        /* e3(n) = max e with 3^e <= n^3 (exact, u128) */
        u128 n3 = (u128)n * n * n;
        int e3 = 0; while (e3 < 80 && pow3[e3 + 1] <= n3) e3++;
        int D = cn - e3; if (D < 0) D = 0;
        if (D > maxD) maxD = D;
        if (cn > 80) { fprintf(stderr, "C too large\n"); return 1; }
        for (uint64_t x = 1; 2 * x <= n; x++) {
            uint64_t y = n - x;
            if ((u128)x * y > lim[cn]) break;      /* (x y)^3 > 3^C(n): no optimal sum */
            if (c[x] + c[y] != cn) continue;
            nsums++;
            if (x == 1) nx1++; else if (x == 2) nx2++;
            /* gains: 9 n^3 <= 8 * 3^C(x) * y^3 */
            u128 lhs = (u128)9 * n * n * n;
            u128 rhs = mul_sat(mul_sat(8, pow3[c[x]]), (u128)y * y * y);
            if (lhs > rhs) bad_gains++;
            long double ratio = powl(3.0L, c[x]) * (long double)y * y * y / ((long double)n * n * n);
            if (ratio < min_ratio) { min_ratio = ratio; arg_ratio_n = n; arg_ratio_x = x; }
            /* DefectLe.sum: 3^C(y) <= 3^D y^3  <=>  C(y) - D <= e3(y) */
            u128 y3 = (u128)y * y * y;
            int e3y = 0; while (e3y < 80 && pow3[e3y + 1] <= y3) e3y++;
            if (c[y] - D > e3y) bad_dsum++;
            /* tight_sum_small */
            int tt = 3 * len3(x) - (D + 4);
            if (tt > 0) bad_tight++;
            if (tt > max_tight) { max_tight = tt; arg_tight_n = n; arg_tight_x = x; }
            /* sum_bridge */
            int bb = 2 * v3(n) - s3(y) - 2 * len3(x);
            if (bb > 0) bad_bridge++;
            if (bb > max_bridge) { max_bridge = bb; arg_bridge_n = n; arg_bridge_x = x; }
            /* large_addition, d = D + 2, when y >= 12 d:
               d-th root form: ((d-1)/d) ln3 + 3 ln(n/y) <= C(x) ln3 */
            int d = D + 2;
            if (y >= (uint64_t)12 * d) {
                nlarge++;
                long double slack = c[x] * L3 - ((long double)(d - 1) / d) * L3
                                    - 3.0L * logl((long double)n / (long double)y);
                if (slack < 0) bad_large++;
                if (slack < 1e-9L) flagged++;
                if (slack < min_large_slack) { min_large_slack = slack; arg_large_n = n; arg_large_x = x; arg_large_d = d; }
            }
        }
    }
    printf("N=%llu  maxDmin=%d\n", (unsigned long long)N, maxD);
    printf("optimal sums (x<=y, n>=4): %llu  (x=1: %llu, x=2: %llu)\n",
           (unsigned long long)nsums, (unsigned long long)nx1, (unsigned long long)nx2);
    printf("gains violations: %llu; min 3^C(x) y^3/n^3 = %.10Lf at n=%llu x=%llu (9/8 = 1.125)\n",
           (unsigned long long)bad_gains, min_ratio, (unsigned long long)arg_ratio_n, (unsigned long long)arg_ratio_x);
    printf("DefectLe.sum violations: %llu\n", (unsigned long long)bad_dsum);
    printf("tight_sum_small violations: %llu; max 3len3(x)-(Dmin+4) = %d at n=%llu x=%llu\n",
           (unsigned long long)bad_tight, max_tight, (unsigned long long)arg_tight_n, (unsigned long long)arg_tight_x);
    printf("sum_bridge violations: %llu; max 2v3(n)-s(y)-2len3(x) = %d at n=%llu x=%llu\n",
           (unsigned long long)bad_bridge, max_bridge, (unsigned long long)arg_bridge_n, (unsigned long long)arg_bridge_x);
    printf("large sums (y>=12(Dmin+2)): %llu; large_addition violations: %llu; flagged(slack<1e-9): %llu\n",
           (unsigned long long)nlarge, (unsigned long long)bad_large, (unsigned long long)flagged);
    printf("min large_addition slack (natural-log units) = %.12Lf at n=%llu x=%llu d=%d\n",
           min_large_slack, (unsigned long long)arg_large_n, (unsigned long long)arg_large_x, arg_large_d);
    free(c);
    return (bad_gains || bad_tight || bad_bridge || bad_large || bad_dsum) ? 3 : 0;
}

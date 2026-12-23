/* T0004: two-sided bounds on least witnesses from an exact table C(1..N).
 * Status of n (n <= N/3): L_j for j <= J(n), drops d_j.  Resolved at r if 3^r n != 1 and
 * delta(3^r n) < delta(107) (Altman A45 Thm 9(2): then 3^r n is stable), so the full
 * pattern of n is d_1..d_r, 0, 0, ...  For unresolved unstable-or-not n, Thm 9(3) gives
 * C_*(n) >= 3 log3 n + delta(2049) if n is unstable (n != 1), so
 * Delta(n) in [L_0 - L_J, floor(delta(n) - delta(2049))] when an extra drop is possible.
 * Lower bounds come from the least n compatible with the target; upper bounds from the
 * least resolved n with the target.  All comparisons with log3 are exact integer tests. */
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>
typedef unsigned __int128 u128;
#define JM 20
#define KP 6            /* prefix/pattern length handled */
#define BASE 8          /* drop values 0..7 (7 = ">= 7") */
static u128 p3[100];
static const uint8_t *c;
/* r^3 3^a < 3^b m^3 without overflow (a, b <= 95, m <= 1.4e9, r <= 2049) */
static int LESS(u128 r3, int a, int b, u128 m3) {
    return a >= b ? r3 * p3[a-b] < m3 : r3 < p3[b-a] * m3;
}
static uint64_t pw8[KP+2];
int main(int argc, char **argv) {
    (void)argc;
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    p3[0] = 1; for (int i = 1; i < 100; ++i) p3[i] = p3[i-1]*3;
    pw8[0] = 1; for (int i = 1; i <= KP+1; ++i) pw8[i] = pw8[i-1]*BASE;
    /* tables indexed [variant t: 0 all, 1 coprime3][len][code] */
    uint64_t *lprefix[2][KP+1], *lfull[2][KP+1], *lobs[2][KP+1];
    for (int t = 0; t < 2; ++t) for (int k = 1; k <= KP; ++k) {
        lprefix[t][k] = calloc(pw8[k], 8); lfull[t][k] = calloc(pw8[k], 8); lobs[t][k] = calloc(pw8[k], 8);
    }
    /* K and Delta targets up to 10 */
    static uint64_t K_lb[2][11], K_ub[2][11], D_lb[2][11], D_ub[2][11], KD_lb[2][11][11], KD_ub[2][11][11];
    uint64_t top = N/3, unresolved = 0;
    for (uint64_t n = 1; n <= top; ++n) {
        int t1 = n % 3 != 0;
        int L[JM+2]; uint64_t m = n; int J = 0; L[0] = c[n];
        while (J < JM && m <= N/3) { m *= 3; ++J; L[J] = c[m] - 3*J; }
        int d[JM+2] = {0}; int Kobs = 0, Dobs = L[0] - L[J];
        for (int j = 1; j <= J; ++j) { d[j] = L[j-1] - L[j]; if (d[j] > 0) Kobs = j; }
        int res = -1; uint64_t mm = n;
        for (int j = 0; j <= J; ++j) {
            if (j) mm *= 3;
            if (mm != 1) { u128 m3 = (u128)mm*mm*mm; if (LESS((u128)107*107*107, c[mm], 16, m3)) { res = j; break; } }
        }
        /* prefix codes */
        uint64_t code = 0;
        for (int k = 1; k <= J && k <= KP; ++k) {
            int v = d[k] > BASE-1 ? BASE-1 : d[k];
            code = code*BASE + v;
            for (int t = 0; t <= t1; ++t) if (!lprefix[t][k][code]) lprefix[t][k][code] = n;
        }
        /* observed pattern (zeros through the whole horizon) */
        if (Kobs >= 1 && Kobs <= KP) {
            uint64_t oc = 0; for (int k = 1; k <= Kobs; ++k) oc = oc*BASE + (d[k] > BASE-1 ? BASE-1 : d[k]);
            for (int t = 0; t <= t1; ++t) if (!lobs[t][Kobs][oc]) lobs[t][Kobs][oc] = n;
        }
        int Kc = Kobs, Dc = Dobs;   /* exact if resolved */
        if (res >= 0) {
            if (Kc >= 1 && Kc <= KP) {
                uint64_t fc = 0; for (int k = 1; k <= Kc; ++k) fc = fc*BASE + (d[k] > BASE-1 ? BASE-1 : d[k]);
                for (int t = 0; t <= t1; ++t) if (!lfull[t][Kc][fc]) lfull[t][Kc][fc] = n;
            }
            for (int t = 0; t <= t1; ++t) {
                if (Kc <= 10 && !K_ub[t][Kc]) K_ub[t][Kc] = n;
                if (Dc <= 10 && !D_ub[t][Dc]) D_ub[t][Dc] = n;
                if (Kc <= 10 && Dc <= 10 && !KD_ub[t][Kc][Dc]) KD_ub[t][Kc][Dc] = n;
                if (Kc <= 10 && !K_lb[t][Kc]) K_lb[t][Kc] = n;
                if (Dc <= 10 && !D_lb[t][Dc]) D_lb[t][Dc] = n;
                if (Kc <= 10 && Dc <= 10 && !KD_lb[t][Kc][Dc]) KD_lb[t][Kc][Dc] = n;
            }
        } else {
            ++unresolved;
            /* largest possible Delta if n is unstable (n != 1): floor(delta(n) - delta(2049)) */
            int Dmax = Dobs;
            if (n != 1) {
                u128 n3 = (u128)n*n*n;
                /* Delta = t possible only if C(n) - t >= 3log3 n + delta(2049), i.e. not LESS(2049^3, C-t, 23, n3) */
                for (int tt = Dobs + 1; tt <= L[0]; ++tt)
                    if (!LESS((u128)2049*2049*2049, L[0]-tt, 23, n3)) Dmax = tt; else break;
            }
            for (int t = 0; t <= t1; ++t) {
                /* K(n) = Kobs with Delta = Dobs (no later drop), or K > J with Delta in [Dobs+1, Dmax] */
                if (Kobs <= 10 && !K_lb[t][Kobs]) K_lb[t][Kobs] = n;
                if (Dobs <= 10 && !D_lb[t][Dobs]) D_lb[t][Dobs] = n;
                if (Kobs <= 10 && Dobs <= 10 && !KD_lb[t][Kobs][Dobs]) KD_lb[t][Kobs][Dobs] = n;
                if (Dmax > Dobs) {
                    for (int k = J+1; k <= 10; ++k) if (!K_lb[t][k]) K_lb[t][k] = n;
                    for (int dd = Dobs+1; dd <= Dmax && dd <= 10; ++dd) {
                        if (!D_lb[t][dd]) D_lb[t][dd] = n;
                        for (int k = J+1; k <= 10; ++k) if (!KD_lb[t][k][dd]) KD_lb[t][k][dd] = n;
                    }
                }
            }
        }
    }
    printf("{\"N\":%" PRIu64 ",\"top\":%" PRIu64 ",\"unresolved\":%" PRIu64 "}\n", N, top, unresolved);
    for (int t = 0; t < 2; ++t) {
        for (int k = 0; k <= 10; ++k) printf("{\"t\":%d,\"kind\":\"K\",\"k\":%d,\"lb\":%" PRIu64 ",\"ub\":%" PRIu64 "}\n", t, k, K_lb[t][k], K_ub[t][k]);
        for (int dd = 0; dd <= 10; ++dd) printf("{\"t\":%d,\"kind\":\"D\",\"d\":%d,\"lb\":%" PRIu64 ",\"ub\":%" PRIu64 "}\n", t, dd, D_lb[t][dd], D_ub[t][dd]);
        for (int k = 0; k <= 10; ++k) for (int dd = 0; dd <= 10; ++dd) if (KD_lb[t][k][dd] || KD_ub[t][k][dd])
            printf("{\"t\":%d,\"kind\":\"KD\",\"k\":%d,\"d\":%d,\"lb\":%" PRIu64 ",\"ub\":%" PRIu64 "}\n", t, k, dd, KD_lb[t][k][dd], KD_ub[t][k][dd]);
        for (int k = 1; k <= KP; ++k) for (uint64_t cd = 0; cd < pw8[k]; ++cd) {
            if (cd % BASE == 0) continue;               /* pattern must end with a positive drop */
            uint64_t lp = lprefix[t][k][cd], lf = lfull[t][k][cd], lo = lobs[t][k][cd];
            if (!lp && !lf && !lo) continue;
            /* lower bound: max over m of least n with prefix (d, 0^m), or N/3^(k+m)+1 if none */
            uint64_t lb = 0, cc = cd;
            for (int mm2 = 0; k + mm2 <= KP; ++mm2) {
                uint64_t x = lprefix[t][k+mm2][cc];
                uint64_t lim = N; for (int q = 0; q < k+mm2; ++q) lim /= 3;
                uint64_t v = x ? x : lim + 1;
                if (v > lb) lb = v;
                cc *= BASE;
            }
            printf("{\"t\":%d,\"kind\":\"P\",\"len\":%d,\"code\":%" PRIu64 ",\"lb\":%" PRIu64 ",\"ub\":%" PRIu64 ",\"obs\":%" PRIu64 "}\n", t, k, cd, lb, lf, lo);
        }
    }
    return 0;
}

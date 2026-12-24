/* Read pairs "C r t m_1 c_1 ... m_t c_t" (sparse multilinear coefficients:
   monomial bitmask m_i, coefficient c_i)
   from stdin; for each pair enumerate exponent vectors n with
   N = f(3^n) < N_table and print "N pairindex" whenever ||N|| == C + 3*sum(n)
   (efficient 3-representation).  Uses __int128 to avoid overflow. */
#include <stdio.h>
#include <stdlib.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
typedef __int128 i128;
static unsigned char *T; static long long NT;
static int C, r, nt; static long long coef[1 << 16]; static unsigned long long mask[1 << 16];
static long long pw[64]; static int e[64];
static long long idx;
static i128 evalf(void) {
    i128 s = 0;
    for (int q = 0; q < nt; q++) {
        unsigned long long m = mask[q];
        i128 v = coef[q];
        for (int i = 0; i < r; i++) if (m >> i & 1) { v *= pw[e[i]]; if (v > (i128)4e18) return (i128)4e18; }
        s += v; if (s > (i128)4e18) return (i128)4e18;
    }
    return s;
}
static void rec(int i, int sum) {
    if (i == r) {
        i128 N = evalf();
        if (N < NT && T[(long long)N] == C + 3 * sum) printf("%lld %lld\n", (long long)N, idx);
        return;
    }
    for (e[i] = 0; e[i] < 40; e[i]++) {
        for (int j = i + 1; j < r; j++) e[j] = 0;
        if (evalf() >= NT) break;
        rec(i + 1, sum + e[i]);
    }
    e[i] = 0;
}
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    T = mmap(0, st.st_size, PROT_READ, MAP_PRIVATE, fd, 0); NT = st.st_size;
    if (argc > 2) { long long lim = atoll(argv[2]); if (lim < NT) NT = lim; }
    pw[0] = 1; for (int i = 1; i < 40; i++) pw[i] = pw[i - 1] * 3;
    idx = 0;
    while (scanf("%d %d", &C, &r) == 2) {
        if (scanf("%d", &nt) != 1 || r > 60 || nt > (1 << 16)) { fprintf(stderr, "bad input\n"); return 1; }
        for (int q = 0; q < nt; q++) if (scanf("%llu %lld", &mask[q], &coef[q]) != 2) return 2;
        for (int i = 0; i < r; i++) e[i] = 0;
        rec(0, 0);
        idx++;
    }
    return 0;
}

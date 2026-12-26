/* Consistency of the exact table with Altman A45 Thm 9 (censored data can only
 * contradict, never confirm, the theorem):
 *  (1) no n in 2..106 has an observed drop;
 *  (2) no n != 1 with delta(n) < delta(107) has an observed drop;
 *  (3) no observed-unstable n other than 1 has L_J(n) - 3log3 n < delta(2049).
 * All comparisons exact: delta(m) < delta(r) <=> r^3 3^C(m) < 3^C(r) m^3,
 * and L_J(n) - 3log3 n < delta(2049) <=> 2049^3 3^L < 3^23 n^3. */
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <sys/mman.h>
#include <sys/stat.h>
typedef unsigned __int128 u128;
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    u128 p3[100]; p3[0] = 1; for (int i = 1; i < 100; ++i) p3[i] = p3[i-1]*3;
    /* delta-type comparison r^3 3^a < 3^b n^3 without overflow (a, b <= 90, n <= 1.4e9) */
    #define LESS(r3, a, b, n3) ((a) >= (b) ? (r3) * p3[(a)-(b)] < (n3) : (r3) < p3[(b)-(a)] * (n3))
    uint64_t v1 = 0, v2 = 0, v3 = 0, unst = 0, low107 = 0;
    for (uint64_t n = 2; n <= N/3; ++n) {
        uint64_t m = n; int j = 0, L0 = c[n], L = L0, drop = 0;
        while (m <= N/3) { m *= 3; ++j; L = c[m] - 3*j; if (L < L0) drop = 1; }
        u128 n3 = (u128)n*n*n;
        int lt107 = LESS((u128)107*107*107, c[n], 16, n3);
        low107 += lt107;
        if (drop) {
            ++unst;
            if (n <= 106) ++v1;
            if (lt107) ++v2;
            if (LESS((u128)2049*2049*2049, L, 23, n3)) ++v3;
        }
    }
    printf("{\"N\":%" PRIu64 ",\"observed_unstable\":%" PRIu64 ",\"n_with_delta_lt_delta107\":%" PRIu64
           ",\"viol1\":%" PRIu64 ",\"viol2\":%" PRIu64 ",\"viol3\":%" PRIu64 "}\n", N, unst, low107, v1, v2, v3);
    return 0;
}

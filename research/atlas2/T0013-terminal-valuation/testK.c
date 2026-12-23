/* H-0008 test T1: for n <= N/3, n != 1, with an observed drop, check
 * K_obs(n) <= 2 (L_J(n) - 3 log3 n) - 2.  Reports violations and the smallest slacks.
 * binary64 with margin; near cases are re-checked exactly by check_exact.py. */
#include <fcntl.h>
#include <inttypes.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc, char **argv) {
    (void)argc;
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    uint64_t tested = 0, viol = 0, near = 0; double minslack = 1e9; uint64_t argmin = 0;
    double l3 = log(3.0);
    for (uint64_t n = 2; n <= N/3; ++n) {
        uint64_t m = n; int j = 0, L = c[n], K = 0;
        while (m <= N/3) { m *= 3; ++j; int Lj = (int)c[m] - 3*j; if (Lj < L) K = j; L = Lj; }
        if (!K) continue;
        ++tested;
        double slack = 2.0*(L - 3.0*log((double)n)/l3) - 2.0 - K;
        if (slack < minslack) { minslack = slack; argmin = n; }
        if (slack < 1e-6) { ++near; printf("near n=%" PRIu64 " K_obs=%d L_J=%d slack=%.9f\n", n, K, L, slack); }
        if (slack < -1e-6) ++viol;
    }
    printf("{\"tested\":%" PRIu64 ",\"violations\":%" PRIu64 ",\"near\":%" PRIu64 ",\"min_slack\":%.6f,\"argmin\":%" PRIu64 "}\n", tested, viol, near, minslack, argmin);
    return 0;
}

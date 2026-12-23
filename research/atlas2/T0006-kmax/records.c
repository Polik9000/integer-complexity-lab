/* T0006: rigorous lower bounds for K_max(N) and D_max(N) from the exact table:
 * least n with d_h(n) > 0 (then K(n) >= h) for each h, and least n with observed total
 * saving L_0 - L_J >= G (then Delta(n) >= G).  Both conditions involve only observed steps. */
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc, char **argv) {
    (void)argc;
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    uint64_t dh[32] = {0}, tot[32] = {0}, joint[32] = {0};
    for (uint64_t n = 1; n <= N/3; ++n) {
        uint64_t m = n; int j = 0, L0 = c[n], L = L0, last = 0;
        while (m <= N/3) { m *= 3; ++j; int Lj = (int)c[m] - 3*j; if (Lj < L) { last = j; if (!dh[j]) dh[j] = n; } L = Lj; }
        int D = L0 - L; if (D > 31) D = 31;
        for (int g = 1; g <= D; ++g) if (!tot[g]) tot[g] = n;
        int q = last < D ? last : D;              /* both K >= q and Delta >= q */
        for (int g = 1; g <= q; ++g) if (!joint[g]) joint[g] = n;
    }
    for (int i = 1; i < 32; ++i) if (dh[i] || tot[i] || joint[i])
        printf("{\"i\":%d,\"least_dh_pos\":%" PRIu64 ",\"least_total_ge\":%" PRIu64 ",\"least_min_K_Delta_ge\":%" PRIu64 "}\n", i, dh[i], tot[i], joint[i]);
    return 0;
}

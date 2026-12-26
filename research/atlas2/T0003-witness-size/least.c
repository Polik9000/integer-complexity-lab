/* Least observed witnesses (T0003 comparison data): for G = 1..8 the least n with
 * d_1(n) >= G, and the least n with observed total saving L_0 - L_J >= G (J = Jmax(n)),
 * and for h = 1..10 the least n with first observed drop at h.  Observed = lower bounds
 * on the true K, Delta; a smaller witness with a later (unobserved) drop is possible. */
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
    uint64_t d1[16] = {0}, tot[16] = {0}, fst[16] = {0};
    for (uint64_t n = 1; n <= N/3; ++n) {
        int g = (int)c[n] + 3 - (int)c[3*n];
        for (int G = 1; G <= g && G < 16; ++G) if (!d1[G]) d1[G] = n;
        uint64_t m = n; int j = 0, L0 = c[n], L = L0, f = 0;
        while (m <= N/3) { m *= 3; ++j; int Lj = (int)c[m] - 3*j; if (Lj < L && !f) f = j; L = Lj; }
        int D = L0 - L;
        for (int G = 1; G <= D && G < 16; ++G) if (!tot[G]) tot[G] = n;
        if (f && f < 16 && !fst[f]) fst[f] = n;
    }
    for (int G = 1; G < 16; ++G) if (d1[G] || tot[G] || fst[G])
        printf("{\"k\":%d,\"least_d1_ge\":%" PRIu64 ",\"least_total_ge\":%" PRIu64 ",\"least_first_drop_at\":%" PRIu64 "}\n", G, d1[G], tot[G], fst[G]);
    return 0;
}

/* Exploratory (T0002): P(d_1(n) > 0) for 3 !| n as a function of the block b and of
 * the defect delta(n) = C(n) - 3 log3 n in bins of width 0.25 (binary64; statistics only). */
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
    static uint64_t tot[40][80], hit[40][80];
    for (uint64_t n = 2; n <= N/3; ++n) {
        if (n % 3 == 0) continue;
        int b = 63 - __builtin_clzll(n);
        double d = c[n] - 3.0*log((double)n)/log(3.0);
        int k = (int)(d*4); if (k < 0) k = 0; if (k > 79) k = 79;
        tot[b][k]++; hit[b][k] += c[3*n] < c[n] + 3;
    }
    for (int b = 0; b < 40; ++b) for (int k = 0; k < 80; ++k) if (tot[b][k])
        printf("{\"block\":%d,\"dbin\":%d,\"n\":%" PRIu64 ",\"drop1\":%" PRIu64 "}\n", b, k, tot[b][k], hit[b][k]);
    return 0;
}

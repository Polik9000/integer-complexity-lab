/* T0011 probe: for fixed u, the share of v in [2^b, 2^{b+1}) with a tight product
 * C(u v) = C(u) + C(v), and the mean excess C(u)+C(v)-C(uv), by dyadic block. */
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    for (int a = 2; a < argc; ++a) {
        uint64_t u = strtoull(argv[a], 0, 10);
        uint64_t cnt[40] = {0}, tight[40] = {0}, exc[40] = {0};
        for (uint64_t v = 1; v*u <= N; ++v) {
            int b = 63 - __builtin_clzll(v);
            int e = (int)c[u] + (int)c[v] - (int)c[u*v];
            cnt[b]++; tight[b] += e == 0; exc[b] += e;
        }
        printf("u=%" PRIu64 " C(u)=%d\n", u, c[u]);
        for (int b = 4; b < 40; ++b) if (cnt[b] == (1ull << b))
            printf("  b=%2d tight=%.4f mean_excess=%.4f\n", b, (double)tight[b]/cnt[b], (double)exc[b]/cnt[b]);
    }
    return 0;
}

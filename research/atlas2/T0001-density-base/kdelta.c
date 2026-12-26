/* Histogram of observed (K_H, Delta_H) at fixed horizon H for 3 !| n, by block.
 * K_H = last drop index <= H, Delta_H = L_0 - L_H: both are lower bounds for K, Delta. */
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc, char **argv) {
    int H = atoi(argv[2]);
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    uint64_t p = 1; for (int i = 0; i < H; ++i) p *= 3;
    static uint64_t h[40][20][40];
    for (uint64_t n = 2; n <= N/p; ++n) {
        if (n % 3 == 0) continue;
        int b = 63 - __builtin_clzll(n), K = 0, L = c[n], L0 = c[n];
        uint64_t m = n;
        for (int j = 1; j <= H; ++j) { m *= 3; int Lj = c[m] - 3*j; if (Lj < L) K = j; L = Lj; }
        int D = L0 - L; if (D > 39) D = 39;
        h[b][K][D]++;
    }
    for (int b = 0; b < 40; ++b) for (int K = 0; K < 20; ++K) for (int D = 0; D < 40; ++D) if (h[b][K][D])
        printf("{\"H\":%d,\"block\":%d,\"K\":%d,\"D\":%d,\"count\":%" PRIu64 "}\n", H, b, K, D, h[b][K][D]);
    return 0;
}

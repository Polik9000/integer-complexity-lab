/* H-0008 test T2: every terminal w (no tight product, w != 3) with 3 | w, w <= N, has
 * nu3(w) <= 2 delta(w) - 2.  Reports violations, smallest slack, and maxima of nu3. */
#include <fcntl.h>
#include <inttypes.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc, char **argv) {
    (void)argc;
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    uint8_t *tp = calloc(N/8 + 1, 1);
    for (uint64_t x = 2; x*x <= N; ++x)
        for (uint64_t y = x, n = x*x; n <= N; ++y, n += x)
            if (c[x] + c[y] == c[n]) tp[n>>3] |= 1u << (n&7);
    uint64_t tested = 0, viol = 0; double minslack = 1e9; uint64_t argmin = 0; int maxv = 0; uint64_t argv_ = 0;
    double l3 = log(3.0);
    for (uint64_t w = 6; w <= N; w += 3) {
        if (tp[w>>3] >> (w&7) & 1) continue;
        int v = 0; uint64_t t = w; while (t % 3 == 0) { t /= 3; ++v; }
        ++tested;
        double d = c[w] - 3.0*log((double)w)/l3, slack = 2*d - 2 - v;
        if (slack < minslack) { minslack = slack; argmin = w; }
        if (slack < -1e-6) { ++viol; if (viol <= 20) printf("violation w=%" PRIu64 " nu3=%d C=%d delta=%.6f\n", w, v, c[w], d); }
        if (v > maxv) { maxv = v; argv_ = w; }
    }
    printf("{\"tested\":%" PRIu64 ",\"violations\":%" PRIu64 ",\"min_slack\":%.6f,\"argmin\":%" PRIu64 ",\"max_nu3\":%d,\"argmax\":%" PRIu64 "}\n", tested, viol, minslack, argmin, maxv, argv_);
    return 0;
}

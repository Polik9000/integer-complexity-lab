/* Exploratory: terminal factors (no tight product, w != 3) divisible by 3 in C(1..N):
 * maximal nu_3(w) per defect bin (width 0.5), and the extreme witnesses.  Lemma 2.2 of
 * the manuscript bounds nu_3(w) by B(delta)+M(delta)/2, exponential in delta(w). */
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
    uint8_t *tp = calloc(N/8 + 1, 1);                 /* bit: has a tight product */
    for (uint64_t x = 2; x*x <= N; ++x)
        for (uint64_t y = x, n = x*x; n <= N; ++y, n += x)
            if (c[x] + c[y] == c[n]) tp[n>>3] |= 1u << (n&7);
    int maxv[40] = {0}; uint64_t arg[40] = {0}, cnt[40][24] = {{0}};
    for (uint64_t w = 6; w <= N; w += 3) {
        if (tp[w>>3] >> (w&7) & 1) continue;
        int v = 0; uint64_t t = w; while (t % 3 == 0) { t /= 3; ++v; }
        double d = c[w] - 3.0*log((double)w)/log(3.0);
        int b = (int)(d*2); if (b > 39) b = 39;
        if (v > maxv[b]) { maxv[b] = v; arg[b] = w; }
        if (v < 24) cnt[b][v]++;
    }
    for (int b = 0; b < 40; ++b) if (arg[b]) {
        printf("delta in [%.1f,%.1f): max nu3 = %d at w = %" PRIu64 " (C=%d); counts by nu3:", b/2.0, (b+1)/2.0, maxv[b], arg[b], c[arg[b]]);
        for (int v = 1; v < 24; ++v) if (cnt[b][v]) printf(" %d:%" PRIu64, v, cnt[b][v]);
        printf("\n");
    }
    return 0;
}

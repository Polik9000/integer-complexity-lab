/* T0001 part 3: inherited vs own instability, and hazards by step.
 * fd[n] = first observed drop index of n (0 = none within Jmax(n)), for n <= N/3.
 * n (3 !| n) with first drop f is "inherited" if some tight product n = x*y,
 * 1 < x <= y, C(n) = C(x) + C(y), has a factor z in {x,y} with a drop by step f
 * (then C(3^f n) <= C(3^f z) + C(n/z) < C(n) + 3f).  Otherwise "own".
 * Output: per block b, per f: counts of first drops, inherited first drops.
 */
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
#define JM 18
int main(int argc, char **argv) {
    if (argc < 2) return 2;
    int fd = open(argv[1], O_RDONLY); struct stat st;
    if (fd < 0 || fstat(fd, &st)) return 2;
    uint64_t N = (uint64_t)st.st_size - 1, top = N/3;
    const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    uint8_t *f = calloc(top+1, 1), *inh = calloc(top/8+1, 1);   /* inh: bitset */
    for (uint64_t n = 1; n <= top; ++n) {
        uint64_t m = n; int j = 0, L0 = c[n];
        while (m <= N/3 && j < JM) { m *= 3; ++j; if ((int)c[m] - 3*j < L0) { f[n] = j; break; } }
    }
    uint64_t pairs = 0;
    for (uint64_t x = 2; x*x <= top; ++x)
        for (uint64_t y = x, n = x*x; n <= top; ++y, n += x) {
            if (!f[n] || n % 3 == 0) continue;
            if (c[x] + c[y] != c[n]) continue;
            ++pairs;
            if ((f[x] && f[x] <= f[n]) || (f[y] && f[y] <= f[n])) inh[n>>3] |= (uint8_t)(1u << (n&7));
        }
    static uint64_t tot[40][JM+1], ih[40][JM+1];
    for (uint64_t n = 2; n <= top; ++n) if (f[n] && n % 3) {
        int b = 63 - __builtin_clzll(n);
        int in = inh[n>>3] >> (n&7) & 1;
        tot[b][f[n]]++; ih[b][f[n]] += in;
    }
    printf("{\"N\":%" PRIu64 ",\"tight_pairs_checked\":%" PRIu64 "}\n", N, pairs);
    for (int b = 0; b < 40; ++b) for (int j = 1; j <= JM; ++j) if (tot[b][j])
        printf("{\"block\":%d,\"f\":%d,\"first\":%" PRIu64 ",\"inherited\":%" PRIu64 "}\n", b, j, tot[b][j], ih[b][j]);
    /* smallest own and smallest inherited examples per f */
    for (int j = 1; j <= 8; ++j) {
        uint64_t so = 0, si = 0;
        for (uint64_t n = 2; n <= top && (!so || !si); ++n) if (f[n] == j && n % 3) {
            int in = inh[n>>3] >> (n&7) & 1;
            if (in && !si) si = n;
            if (!in && !so) so = n;
        }
        printf("{\"f\":%d,\"least_own\":%" PRIu64 ",\"least_inherited\":%" PRIu64 "}\n", j, so, si);
    }
    return 0;
}

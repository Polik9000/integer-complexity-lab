/* Independent check that a uint8 table equals integer complexity C(1..N).
 * Adapted from research/structure-atlas/A-data/compact.c (Atlas A, commit 70d0c62,
 * PR #21): same checks, 64-bit length, no flags output, N up to 4.2e9.
 * By strong induction on n the checks prove c[n] = C(n):
 *   (lower) no product x*y and no sum a+(n-a) is cheaper than c[n]; sums with
 *           a(n-a) > lim[c[n]] are excluded by Selfridge's bound m <= 3^(C(m)/3);
 *   (upper) some product or sum attains c[n];
 *   (sanity) n <= lim[c[n]] (Selfridge for n itself).
 */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 wide;
static int fail(const char *msg, uint64_t n) { fprintf(stderr, "FAIL %s at %" PRIu64 "\n", msg, n); return 1; }
int main(int argc, char **argv) {
    if (argc != 2) return 2;
    FILE *f = fopen(argv[1], "rb");
    if (!f || fseeko(f, 0, SEEK_END)) return 2;
    off_t len = ftello(f);
    if (len < 2 || len > 4200000001LL) return 2;
    rewind(f);
    uint64_t top = (uint64_t)len - 1;
    uint8_t *c = malloc(len), *ok = calloc(len/8 + 1, 1);   /* bitset */
    if (!c || !ok || fread(c, 1, len, f) != (size_t)len || fclose(f)) return 2;
    if (c[0] != 0 || c[1] != 1) return fail("seed", 1);
    wide power[91] = {1}; uint64_t lim[91] = {1};
    for (unsigned k = 1; k <= 90; ++k) {
        power[k] = power[k-1]*3;
        uint64_t a = 1, b = UINT64_C(1) << 43;
        while (a+1 < b) { uint64_t m = (a+b)/2; if ((wide)m*m <= power[k]/m) a = m; else b = m; }
        lim[k] = a;
    }
    uint64_t mult = 0, add = 0;
    for (uint64_t x = 2; x*x <= top; ++x)
        for (uint64_t y = x, n = x*x; n <= top; ++y, n += x) {
            unsigned v = c[x]+c[y];
            if (v < c[n]) return fail("cheaper product", n);
            if (v == c[n]) { ++mult; ok[n>>3] |= (uint8_t)(1u << (n&7)); }
        }
    for (uint64_t n = 2; n <= top; ++n) {
        unsigned k = c[n];
        if (!k || k > 90 || n > lim[k]) return fail("cost", n);
        uint64_t stop = 2*lim[k]/n;
        if (stop > n/2) stop = n/2;
        uint64_t sums = 0;
        for (uint64_t a = 1; a <= stop; ++a) {
            unsigned v = c[a]+c[n-a];
            if (v < k) return fail("cheaper sum", n);
            sums += v == k;
        }
        add += sums;
        if (!sums && !(ok[n>>3] >> (n&7) & 1)) return fail("no tight root", n);
    }
    printf("{\"N\":%" PRIu64 ",\"verified\":true,\"tight_products\":%" PRIu64 ",\"tight_sums\":%" PRIu64 "}\n", top, mult, add);
    return 0;
}

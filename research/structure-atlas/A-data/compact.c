/* Independent recurrence check and fixed-width flags, no root lists.
 * Input uint8 costs as written by complexity_table.c. Output byte 0 unused.
 * Bit 0 tight sum, bit 1 tight product, bit 2 tight +1, bit 3 only +1.
 */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef unsigned __int128 wide;

static int fail(const char *msg, uint64_t n) {
    fprintf(stderr, "%s at %" PRIu64 "\n", msg, n);
    return 1;
}

int main(int argc, char **argv) {
    if (argc != 3) return 2;
    FILE *f = fopen(argv[1], "rb");
    if (!f || fseek(f, 0, SEEK_END)) return 2;
    long len = ftell(f);
    if (len < 2 || len > 400000001L) return 2;
    rewind(f);
    uint64_t top = (uint64_t)len - 1;
    uint8_t *c = malloc(len), *flags = calloc(len, 1);
    if (!c || !flags || fread(c, 1, len, f) != (size_t)len || fclose(f)) return 2;
    if (c[0] != 0 || c[1] != 1) return fail("seed", 1);

    /* Division avoids even a speculative overflowing cube at the top end. */
    wide power[81] = {1};
    uint64_t lim[81] = {1};
    for (unsigned k = 1; k <= 80; ++k) {
        power[k] = power[k-1] * 3;
        uint64_t a = 1, b = UINT64_C(1) << 43;
        while (a+1 < b) {
            uint64_t m = (a+b)/2;
            if ((wide)m*m <= power[k]/m) a = m;
            else b = m;
        }
        lim[k] = a;
    }
    uint64_t mult = 0, add = 0, unit = 0, mandatory = 0, classes[4] = {1,0,0,0};
    uint64_t drop = 0, small_defect = 0;
    for (uint64_t x = 2; x*x <= top; ++x) {
        for (uint64_t y = x, n = x*x; n <= top; ++y, n += x) {
            unsigned v = c[x]+c[y];
            if (v < c[n]) return fail("cheaper product", n);
            if (v == c[n]) {
                ++mult;
                flags[n] |= 2;
            }
        }
    }
    for (uint64_t n = 2; n <= top; ++n) {
        unsigned k = c[n];
        if (!k || k > 80 || n > lim[k]) return fail("cost", n);
        /* a(n-a) >= an/2, a <= n/2. Test a superset independently. */
        uint64_t stop = 2*lim[k]/n;
        if (stop > n/2) stop = n/2;
        uint64_t sums = 0;
        for (uint64_t a = 1; a <= stop; ++a) {
            unsigned v = c[a]+c[n-a];
            if (v < k) return fail("cheaper sum", n);
            sums += v == k;
        }
        add += sums;
        if (sums) flags[n] |= 1;
        if (!flags[n]) return fail("no tight root", n);
        ++classes[flags[n]];
        if (1+c[n-1] == (int)k) {
            ++unit;
            if (sums == 1 && flags[n] == 1) {
                ++mandatory;
                flags[n] |= 8;
            }
            flags[n] |= 4;
        }
        small_defect += n > lim[k-1];
    }
    for (uint64_t n = 1; 3*n <= top; ++n) {
        if (c[3*n] > c[n]+3) return fail("triple", n);
        drop += c[3*n] < c[n]+3;
    }
    f = fopen(argv[2], "wb");
    if (!f || fwrite(flags, 1, len, f) != (size_t)len || fclose(f)) return 2;
    printf("{\"leaf\":1,\"add-only\":%" PRIu64 ",\"mul-only\":%" PRIu64
           ",\"both\":%" PRIu64 ",\"add\":%" PRIu64 ",\"mul\":%" PRIu64
           ",\"plus_one\":%" PRIu64 ",\"required\":%" PRIu64
           ",\"triple_drop\":%" PRIu64 ",\"defect_lt_one\":%" PRIu64 "}\n",
           classes[1], classes[2], classes[3], add, mult, unit, mandatory, drop, small_defect);
    free(c);
    free(flags);
    return 0;
}

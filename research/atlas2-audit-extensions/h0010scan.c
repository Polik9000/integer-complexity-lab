/* Finite consistency check of the sharp H-0010 theorem proposed in PR #37 (addendum of the review of PR #33).
 * For every 1 <= n <= M (table size) compute v(n) = log2 s3(n) - delta(n), delta(n) = C(n) - 3 log3 n,
 * and report the maximum, its argument, and every n with v(n) > c_3 - 1e-6.
 * Claimed: v(n) < c_inf = 4 - 15e - 3 log3(1 - 3^-10) = 2.391885156050858991... for all n.
 * Double precision suffices here: the gap c_inf - c_3 is about 7.8e-10, far above rounding (~1e-15).
 * Usage: h0010scan TABLE
 */
#include <fcntl.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>

int main(int argc, char **argv) {
    if (argc != 2) { fprintf(stderr, "usage: h0010scan TABLE\n"); return 2; }
    int fd = open(argv[1], O_RDONLY);
    struct stat st; fstat(fd, &st);
    const unsigned char *C = mmap(0, st.st_size, PROT_READ, MAP_PRIVATE, fd, 0);
    uint64_t M = st.st_size - 1;
    enum { B = 59049 };  /* 3^10 */
    static unsigned char T[B];
    for (int i = 1; i < B; i++) T[i] = T[i / 3] + i % 3;
    const double e = 2 - 3 * log(2.0) / log(3.0);
    const double cinf = 4 - 15 * e - 3 * log(1 - pow(3, -10)) / log(3.0);
    const double c3 = 4 - 15 * e + 3 * log(1 + pow(3, -10)) / log(3.0);
    double best = -1e9; uint64_t arg = 0; long near = 0;
    const double l3 = 3 / log(3.0);
    for (uint64_t n = 1; n <= M; n++) {
        uint64_t q = n / B;
        int s = T[n % B] + T[q % B] + T[q / B];
        double v = log2((double)s) - C[n] + l3 * log((double)n);
        if (v > best) { best = v; arg = n; }
        if (v > c3 - 1e-6) { near++; printf("near n=%lu v=%.15f\n", n, v); }
    }
    printf("M %lu max v %.15f at n=%lu  c_3 %.15f  c_inf %.15f  margin c_inf-max %.3e  near %ld  %s\n",
           M, best, arg, c3, cinf, cinf - best, near, best < cinf ? "BELOW c_inf" : "VIOLATION");
    return best < cinf ? 0 : 1;
}

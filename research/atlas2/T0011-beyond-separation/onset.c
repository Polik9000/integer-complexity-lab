/* T0011: empirical onset of the affine formula. For a <= A (3 ∤ a), b <= B, L(k) = C(a 3^k + b) - 3k
 * for all k with a 3^k + b <= N. onset = 1 + last k with L(k) != L(kmax). Prints pairs with a plateau of
 * length >= 3 (kmax - onset >= 2): a b kmax onset L(kmax). */
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    int A = atoi(argv[2]), B = atoi(argv[3]);
    for (int a = 1; a <= A; ++a) { if (a % 3 == 0) continue;
        for (int b = 0; b <= B; ++b) {
            int L[64], km = -1; uint64_t p = 1;
            for (int k = 0; k < 40; ++k, p *= 3) { uint64_t n = (uint64_t)a*p + b; if (n > N) break; L[k] = (int)c[n] - 3*k; km = k; }
            int on = 0; for (int k = km; k >= 0; --k) if (L[k] != L[km]) { on = k + 1; break; }
            if (km - on >= 2) printf("%d %d %d %d %d\n", a, b, km, on, L[km]);
        } }
    return 0;
}

/* Scan the exact complexity table and output all leaders N <= LIMIT with
   delta(N) < thr + 1e-7   (thr = Kmax * delta(2)), as records (uint32 N, uint8 cost).
   Leader: 3 !| N  or  ||N|| < ||N/3|| + 3.
   delta(N) < thr  <=>  ||N|| < 3 log3 N + thr  <=>  N > 3^((||N|| - thr)/3).
   Exact boundary decisions are redone in Python. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: scan table Kmax out\n"); return 1; }
    int fd = open(argv[1], O_RDONLY);
    struct stat st; fstat(fd, &st);
    uint64_t L = st.st_size - 1;
    const uint8_t *t = mmap(0, st.st_size, PROT_READ, MAP_PRIVATE, fd, 0);
    madvise((void*)t, st.st_size, MADV_SEQUENTIAL);
    double alpha = 2.0 - 3.0 * log(2.0) / log(3.0);
    double thr = atoi(argv[2]) * alpha + 1e-7;
    double T[256];
    for (int c = 0; c < 256; c++) T[c] = pow(3.0, (c - thr) / 3.0);
    FILE *o = fopen(argv[3], "wb");
    uint64_t cnt = 0;
    for (uint64_t n = 1; n <= L; n++) {
        uint8_t c = t[n];
        if ((double)n > T[c]) {
            if (n % 3 == 0 && !(c < t[n / 3] + 3)) continue;
            uint32_t nn = (uint32_t)n;
            fwrite(&nn, 4, 1, o); fwrite(&c, 1, 1, o);
            cnt++;
        }
    }
    fclose(o);
    printf("%llu\n", (unsigned long long)cnt);
    return 0;
}

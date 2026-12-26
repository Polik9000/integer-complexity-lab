/* Scan cost.bin and print every leader n < N with delta(n) < K*delta(2)
   (candidates with a float margin; the Python side re-checks exactly). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc, char **argv) {
    int K = atoi(argv[2]);
    long long lim = argc > 3 ? atoll(argv[3]) : -1;
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    unsigned char *c = mmap(0, st.st_size, PROT_READ, MAP_PRIVATE, fd, 0);
    long long N = st.st_size; if (lim > 0 && lim < N) N = lim;
    long double a = K * (2.0L - 3.0L * logl(2.0L) / logl(3.0L)) + 1e-9L;
    long double thr[256];   /* n is a candidate iff n > thr[C] = 3^((C - a)/3) */
    for (int C = 0; C < 256; C++) thr[C] = powl(3.0L, (C - a) / 3.0L);
    for (long long n = 1; n < N; n++) {
        int C = c[n];
        if ((long double)n > thr[C]) {
            if (n % 3 == 0 && c[n] >= c[n / 3] + 3) continue;   /* not a leader */
            printf("%lld %d\n", n, C);
        }
    }
    return 0;
}

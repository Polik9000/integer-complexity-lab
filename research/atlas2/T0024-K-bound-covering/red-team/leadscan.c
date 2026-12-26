/* Direct table check (independent of any covering): for every leader m <= N-1 with 3 | m, m != 3,
   delta(m) < 43 delta(2): nu3(m) <= 2 delta(m) - 2 ?  Also reports, per nu, the min slack and count.
   usage: leadscan cost.bin */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    unsigned long long N = st.st_size;
    unsigned char *T = mmap(0, N, PROT_READ, MAP_SHARED, fd, 0);
    long double d2 = 2.0L - 3.0L * log2l(2.0L) / log2l(3.0L) * 1.0L; /* placeholder, fixed below */
    d2 = 2.0L - 3.0L * (logl(2.0L) / logl(3.0L));
    long double s = 43.0L * d2, L3 = logl(3.0L);
    unsigned long long cnt[64] = {0}, viol = 0, nearz = 0; long double mins[64];
    for (int i = 0; i < 64; i++) mins[i] = 1e9L;
    for (unsigned long long m = 6; m < N; m += 3) {
        int c = T[m], c3 = T[m / 3];
        if (!(c < c3 + 3)) continue;              /* not a leader */
        long double del = c - 3.0L * logl((long double)m) / L3;
        if (del >= s) continue;
        int nu = 0; unsigned long long r = m; while (r % 3 == 0) { r /= 3; nu++; }
        long double sl = 2 * del - 2 - nu;
        cnt[nu]++; if (sl < mins[nu]) mins[nu] = sl;
        if (fabsl(sl) < 1e-9L) nearz++;
        if (sl < -1e-12L) { viol++; if (viol < 20) printf("VIOLATION m=%llu C=%d nu=%d delta=%.6Lf\n", m, c, nu, del); }
    }
    for (int i = 1; i < 20; i++) if (cnt[i]) printf("nu=%d leaders=%llu min slack=%.6Lf\n", i, cnt[i], mins[i]);
    printf("violations %llu near-zero %llu (N=%llu)\n", viol, nearz, N);
    return 0;
}

/* C cover check: mark every v = f(3^e) <= X with T[v] == C + 3 sum e; then list leaders n <= X with
   delta(n) < D0 (long double; near-ties within 1e-9 printed for exact recheck) that are not marked */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <sys/stat.h>
static unsigned char *T, *rep; static long X;
static int d, nm, C; static long mk[64], co[64]; static int pw[8];
static long p3[64];
static long evalp(int upto) { /* exponents pw[0..upto-1], others 0 */
    __int128 s = 0;
    for (int k = 0; k < nm; k++) { __int128 v = co[k]; for (int j = 0; j < upto; j++) if ((mk[k] >> j) & 1) { v *= p3[pw[j]]; if (v > X) return X + 1; } s += v; if (s > X) return X + 1; }
    return (long)s;
}
static void rec(int i, int esum) {
    if (i == d) { long v = evalp(d); if (v <= X && T[v] == C + 3 * esum) rep[v] = 1; return; }
    for (int e = 0;; e++) { pw[i] = e; if (evalp(i + 1) > X) break; rec(i + 1, esum + e); }
    pw[i] = 0;
}
int main(int argc, char **argv) {
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    T = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    X = atol(argv[3]); long double D0 = strtold(argv[4], 0);
    rep = calloc(X + 1, 1); p3[0] = 1; for (int i = 1; i < 40; i++) p3[i] = p3[i-1] * 3;
    FILE *f = fopen(argv[2], "r"); long np = 0;
    while (fscanf(f, "%d %d %d", &C, &d, &nm) == 3) {
        for (int k = 0; k < nm; k++) if (fscanf(f, "%ld %ld", &mk[k], &co[k]) != 2) return 2;
        memset(pw, 0, sizeof pw); rec(0, 0); np++;
    }
    long double L3 = logl(3.0L); long nlead = 0, miss = 0, ties = 0;
    for (long n = 1; n <= X; n++) {
        if (!(n % 3 || T[n] < T[n / 3] + 3)) continue;
        long double dl = (long double)T[n] - 3.0L * logl((long double)n) / L3;
        if (fabsl(dl - D0) < 1e-9L) { ties++; printf("tie %ld\n", n); }
        if (dl < D0) { nlead++; if (!rep[n]) { miss++; if (miss <= 20) printf("MISS %ld cost %d delta %.6Lf\n", n, T[n], dl); } }
    }
    printf("pairs %ld X %ld D0 %.4Lf leaders %ld missing %ld ties %ld\n", np, X, D0, nlead, miss, ties);
    return 0;
}

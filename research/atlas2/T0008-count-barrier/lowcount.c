/* Sanity check (not part of the proof): #{n <= X : delta(n) <= s} from the exact table
 * versus the bound (s/e+1)(8*3^(s/3))^(s/e)(log3 X + 1)^(s/e+1) of T0008. binary64 is enough here. */
#include <fcntl.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc, char **argv) {
    (void)argc;
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    double S[] = {0.5, 1, 1.5, 2, 3, 4}; uint64_t cnt[6] = {0};
    for (uint64_t n = 1; n <= N; ++n) { double d = c[n] - 3.0*log((double)n)/log(3.0); for (int i = 0; i < 6; ++i) if (d <= S[i] + 1e-9) cnt[i]++; }
    double e = 2 - 3*log(2)/log(3), L = log((double)N)/log(3.0);
    for (int i = 0; i < 6; ++i) { double s = S[i];
        double lb = log(s/e+1) + (s/e)*log(8*pow(3, s/3)) + (s/e+1)*log(L+1);
        printf("s=%.1f count=%llu  ln(count)=%.2f  ln(bound)=%.2f\n", s, (unsigned long long)cnt[i], log((double)cnt[i]), lb); }
    return 0;
}

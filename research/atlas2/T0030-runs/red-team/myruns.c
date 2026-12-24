/* independent rescan: certified-unstable flag, maximal runs with end flush,
   least start of a run of length >= L, first maximal run of exactly L */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
int main(int argc, char **argv){
  int fd = open(argv[1], O_RDONLY); if (fd < 0) { perror("open"); return 1; }
  uint64_t sz = (uint64_t)lseek(fd, 0, SEEK_END);
  const uint8_t *C = mmap(0, sz, PROT_READ, MAP_SHARED, fd, 0);
  if (C == MAP_FAILED) { perror("mmap"); return 1; }
  uint64_t NMAX = sz - 1, lim = NMAX / 3;
  uint64_t leastge[80] = {0}, firstexact[80] = {0}, cnt[80] = {0};
  uint64_t runlen = 0, runstart = 0, best = 0, beststart = 0;
  for (uint64_t n = 1; n <= lim + 1; n++) {
    int u = 0;
    if (n <= lim) {
      uint64_t p = 3 * n; int j = 1;
      for (; p <= NMAX; p *= 3, j++) {
        if (C[p] + 0 < C[n] + 3 * j) { u = 1; break; }
        if (p > NMAX / 3) break;
      }
    }
    if (u) { if (!runlen) runstart = n; runlen++; }
    else if (runlen) {
      uint64_t Lr = runlen < 79 ? runlen : 79;
      cnt[Lr]++; if (!firstexact[Lr]) firstexact[Lr] = runstart;
      for (uint64_t L = 1; L <= Lr; L++) if (!leastge[L]) leastge[L] = runstart;
      if (runlen > best) { best = runlen; beststart = runstart; }
      if (n == lim + 1) printf("run touching lim: len=%llu start=%llu\n", (unsigned long long)runlen, (unsigned long long)runstart);
      runlen = 0;
    }
  }
  printf("NMAX=%llu lim=%llu longest=%llu start=%llu\n", (unsigned long long)NMAX, (unsigned long long)lim, (unsigned long long)best, (unsigned long long)beststart);
  for (int L = 1; L < 80; L++) if (leastge[L] || cnt[L])
    printf("L=%d exact_count=%llu first_exact=%llu least_start_len>=L=%llu\n", L, (unsigned long long)cnt[L], (unsigned long long)firstexact[L], (unsigned long long)leastge[L]);
  return 0;
}

// F(a,b) by recurrence (10) with C_*(a') ~ min_{j: 3^j a' <= NMAX} L_j(a'), and comparison
// with C(a 3^k + b) - 3k for all a<=AMAX, 1<=b<=BMAX, k>=1, N<=NMAX.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <string.h>
static uint8_t *C; static long NMAX;
int main(int argc, char **argv) {
  NMAX = atol(argv[1]); int AMAX = atoi(argv[3]); int BMAX = atoi(argv[4]);
  C = malloc(NMAX + 1); FILE *f = fopen(argv[2], "rb");
  if (fread(C, 1, NMAX + 1, f) != (size_t)(NMAX + 1)) return 1; fclose(f);
  // Cstar approx and K approx
  int *Cs = malloc(sizeof(int) * (AMAX + 1)), *Ka = malloc(sizeof(int) * (AMAX + 1)), *Jm = malloc(sizeof(int)*(AMAX+1));
  for (int a = 1; a <= AMAX; a++) {
    long m = a; int best = 1000, K = 0, j = 0;
    while (m <= NMAX) { int L = C[m] - 3 * j; if (L < best) { best = L; K = j; } j++; m *= 3; }
    Cs[a] = best; Ka[a] = K; Jm[a] = j - 1;
  }
  // divisor lists for b<=BMAX
  int *dcount = calloc(BMAX + 1, sizeof(int));
  for (int d = 2; d <= BMAX; d++) for (int m = d; m <= BMAX; m += d) dcount[m]++;
  int **divs = malloc(sizeof(int *) * (BMAX + 1)); int *dfill = calloc(BMAX + 1, sizeof(int));
  for (int b = 0; b <= BMAX; b++) divs[b] = malloc(sizeof(int) * (dcount[b] + 1));
  for (int d = 2; d <= BMAX; d++) for (int m = d; m <= BMAX; m += d) divs[m][dfill[m]++] = d;
  // x lists by cost
  int maxc = 0; for (int x = 1; x <= BMAX; x++) if (C[x] > maxc) maxc = C[x];
  int *cnt = calloc(maxc + 2, sizeof(int)); for (int x = 1; x <= BMAX; x++) cnt[C[x]]++;
  int **xl = malloc(sizeof(int *) * (maxc + 2)); int *xf = calloc(maxc + 2, sizeof(int));
  for (int c = 0; c <= maxc + 1; c++) xl[c] = malloc(sizeof(int) * (cnt[c] + 1));
  for (int x = 1; x <= BMAX; x++) { int c = C[x]; xl[c][xf[c]++] = x; }
  // F table
  int16_t **F = malloc(sizeof(int16_t *) * (AMAX + 1));
  for (int a = 1; a <= AMAX; a++) {
    F[a] = malloc(sizeof(int16_t) * (BMAX + 1));
    F[a][0] = Cs[a]; int runmin = Cs[a];
    for (int b = 1; b <= BMAX; b++) {
      int best = 30000;
      for (int c = 1; c <= maxc && c + runmin < best; c++)
        for (int i = 0; i < xf[c]; i++) { int x = xl[c][i]; if (x > b) break; int v = c + F[a][b - x]; if (v < best) best = v; }
      for (int i = 0; i < dfill[b]; i++) {
        int d = divs[b][i]; int u = d, r = 0; while (u % 3 == 0) { u /= 3; r++; }
        if (a % u) continue;
        int v = C[d] - 3 * r + F[a / u][b / d]; if (v < best) best = v;
      }
      F[a][b] = best; if (best < runmin) runmin = best;
    }
  }
  // print some F for sanity
  fprintf(stderr, "F(1,17)=%d F(1,13)=%d Cs(107)=%d K(107)=%d\n", F[1][17], F[1][13], AMAX>=107?Cs[107]:-1, AMAX>=107?Ka[107]:-1);
  // comparison
  FILE *out = fopen(argv[5], "w");
  long tot = 0, mis = 0;
  for (int a = 1; a <= AMAX; a++) {
    long p = 3; for (int k = 1; (long)a * p + 1 <= NMAX; k++, p *= 3) {
      for (int b = 1; b <= BMAX && (long)a * p + b <= NMAX; b++) {
        long N = (long)a * p + b; int lhs = C[N] - 3 * k; tot++;
        if (lhs != F[a][b]) {
          mis++;
          double delta = C[N] - 3.0 * log((double)N) / log(3.0);
          fprintf(out, "%d %d %d %d %d %.4f %d %d\n", a, k, b, lhs, F[a][b], delta, Ka[a], Jm[a]);
        }
      }
    }
  }
  fclose(out);
  fprintf(stderr, "tested %ld triples, mismatches %ld\n", tot, mis);
  return 0;
}

// Exact integer complexity C(n) for n <= NMAX, own implementation.
// Products: pushed when the larger factor is finalized. Sums: for n, only x <= 2*3^{ub/3}/n
// (Lemma 2.1: smaller operand of a tight sum satisfies x <= 2*3^{C(n)/3}/n).
// Output: binary file of uint8 C[0..NMAX].
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
int main(int argc, char **argv) {
  long NMAX = atol(argv[1]);
  uint8_t *C = malloc(NMAX + 1);
  for (long i = 0; i <= NMAX; i++) C[i] = 255;
  C[1] = 1;
  for (long n = 2; n <= NMAX; n++) {
    int ub = C[n];
    // sums
    long xmax = n / 2;
    for (long x = 1; x <= xmax; x++) {
      int c = C[x] + C[n - x];
      if (c < ub) ub = c;
      double lim = 2.0 * pow(3.0, ub / 3.0) / (double)n;
      if ((double)x > lim) break;
    }
    C[n] = ub;
    // push products n*d for d<=n
    for (long d = 2; d <= n && d * n <= NMAX; d++) {
      int c = C[d] + C[n];
      if (c < C[d * n]) C[d * n] = c;
    }
  }
  FILE *f = fopen(argv[2], "wb");
  fwrite(C, 1, NMAX + 1, f);
  fclose(f);
  return 0;
}

/* Own minimality scan for prescribed drop patterns (review of PR #33, item 3). Independent of tails.py.
 *
 * For n with 3^j n <= M (table size) the visible columns are L_j = C(3^j n) - 3j. They are non-increasing,
 * drops d_j = L_{j-1} - L_j >= 0. The visible pattern is d_1 .. d_t with d_t the last nonzero visible drop.
 * The true pattern of n is P exactly when the visible pattern is P and no hidden drop occurs.
 *
 * Queries on the command line:
 *   P:w   pattern P (decimal digits, one per drop) with claimed minimum w. Prints every n < w whose visible
 *         pattern equals P (each needs a proof of a hidden drop), checks that w has visible pattern P and
 *         that all columns up to |P| are visible for every n < w.
 *   K:k:w claimed minimum w of K = k. Prints every n < w with visible K = k (each needs a hidden drop).
 *   D:d:X claim Delta(n) < d for all n < X. Prints every n < X with visible Delta >= d and writes
 *         "n:C(n)-d+1" for every n < X to the target file (the hidden part is left to tailcert.py).
 * Usage: patscan TABLE TARGETFILE query...
 */
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <sys/stat.h>

enum { QP, QK, QD };
typedef struct { int type; char pat[32]; int k, d; uint64_t w; long bad; } query;

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage\n"); return 2; }
    int fd = open(argv[1], O_RDONLY);
    struct stat st; fstat(fd, &st);
    const unsigned char *C = mmap(0, st.st_size, PROT_READ, MAP_PRIVATE, fd, 0);
    uint64_t M = st.st_size - 1;
    FILE *tf = fopen(argv[2], "w");
    int nq = argc - 3;
    query *q = calloc(nq, sizeof *q);
    uint64_t X = 0;
    for (int i = 0; i < nq; i++) {
        char *a = argv[i + 3];
        if (a[0] == 'K') { q[i].type = QK; sscanf(a, "K:%d:%lu", &q[i].k, &q[i].w); }
        else if (a[0] == 'D') { q[i].type = QD; sscanf(a, "D:%d:%lu", &q[i].d, &q[i].w); }
        else { q[i].type = QP; char *c = strchr(a, ':'); *c = 0; strcpy(q[i].pat, a); q[i].w = strtoull(c + 1, 0, 10); q[i].k = strlen(a); }
        if (q[i].w > X) X = q[i].w;
    }
    char pat[64];
    for (uint64_t n = 1; n <= X; n++) {
        int L[64], J = 0;
        uint64_t m = n;
        L[0] = C[n];
        while (m <= M / 3) { m *= 3; J++; L[J] = C[m] - 3 * J; }
        int t = 0, delta = L[0] - L[J];
        for (int j = 1; j <= J; j++) if (L[j] < L[j - 1]) t = j;
        for (int j = 1; j <= t; j++) {
            int d = L[j - 1] - L[j];
            if (d > 9) { fprintf(stderr, "drop > 9 at %lu\n", n); return 1; }
            pat[j - 1] = '0' + d;
        }
        pat[t] = 0;
        for (int i = 0; i < nq; i++) {
            query *Q = &q[i];
            if (Q->type == QP) {
                if (n < Q->w && J < Q->k) { printf("P %s: columns not visible at n=%lu\n", Q->pat, n); Q->bad++; }
                if (n < Q->w && !strcmp(pat, Q->pat)) { printf("P %s: smaller visible match n=%lu\n", Q->pat, n); Q->bad++; }
                if (n == Q->w && strcmp(pat, Q->pat)) { printf("P %s: witness %lu has visible %s\n", Q->pat, n, pat); Q->bad++; }
            } else if (Q->type == QK) {
                if (n < Q->w && J < Q->k) { printf("K %d: columns not visible at n=%lu\n", Q->k, n); Q->bad++; }
                if (n < Q->w && t == Q->k) { printf("K %d: smaller visible K at n=%lu\n", Q->k, n); Q->bad++; }
                if (n == Q->w && t != Q->k) { printf("K %d: witness %lu has visible K %d\n", Q->k, n, t); Q->bad++; }
            } else if (n < Q->w) {
                if (delta >= Q->d) { printf("D %d: visible Delta %d at n=%lu\n", Q->d, delta, n); Q->bad++; }
                fprintf(tf, "%lu:%d\n", n, L[0] - Q->d + 1);
            }
        }
    }
    fclose(tf);
    long bad = 0;
    for (int i = 0; i < nq; i++) bad += q[i].bad;
    printf("queries %d scanned up to %lu, items needing a hidden-drop proof or failing: %ld\n", nq, X, bad);
    return 0;
}

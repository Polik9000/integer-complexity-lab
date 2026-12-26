/* s(m) = least n with C(n) = m, for all m reached in the table (A005520). */
#include <fcntl.h>
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc, char **argv) {
    (void)argc;
    int fd = open(argv[1], O_RDONLY); struct stat st; fstat(fd, &st);
    uint64_t N = st.st_size - 1; const uint8_t *c = mmap(0, st.st_size, PROT_READ, MAP_SHARED, fd, 0);
    uint64_t s[256] = {0};
    for (uint64_t n = 1; n <= N; ++n) if (!s[c[n]]) s[c[n]] = n;
    for (int m = 1; m < 256; ++m) if (s[m]) printf("%d %" PRIu64 "\n", m, s[m]);
    return 0;
}

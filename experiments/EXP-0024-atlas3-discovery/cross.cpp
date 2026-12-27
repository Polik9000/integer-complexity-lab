// Second pass, independent of the histogram code. Keep only the possible
// two-drop candidates identified by comparing the endpoints.
#include <cstdio>
#include <fcntl.h>
#include <unistd.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <cstdint>

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    int fd = open(argv[1], O_RDONLY);
    struct stat s{};
    if (fd < 0 || fstat(fd,&s) || s.st_size != 4000000001LL) return 1;
    auto c = static_cast<const unsigned char*>(
        mmap(nullptr, s.st_size, PROT_READ, MAP_PRIVATE, fd, 0));
    if (c == MAP_FAILED) return 1;
    close(fd);
    int pairs = 0, strict = 0;
    puts("n,Cn,C2n,C4n");
    for (uint64_t n=1; n<=1000000000; ++n) {
        if (c[n] < c[n*4]+2) continue;
        ++pairs;
        strict += c[n]>c[2*n] && c[2*n]>c[4*n];
        printf("%llu,%u,%u,%u\n", (unsigned long long)n,
               unsigned(c[n]), unsigned(c[2*n]), unsigned(c[4*n]));
    }
    fprintf(stderr, "candidates=%d strict=%d\n", pairs, strict);
    munmap(const_cast<unsigned char*>(c), s.st_size);
    return 0;
}

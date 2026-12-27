// Joint histograms for EXP-0022. Inputs are cost.bin and exact bin endpoints on stdin.
#include <cstdint>
#include <cstdio>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
#include <vector>

#ifdef RAW_COST
constexpr int Q = 1;
#else
constexpr int Q = 20;
#endif
constexpr int bins = 320, max_step = 6, blocks = 32;
struct Cell {
    uint64_t before, after, hit, first, at_risk, amount;
};
static Cell data[blocks][max_step+1][2][bins];

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    int fd = open(argv[1], O_RDONLY);
    struct stat st{};
    if (fd < 0 || fstat(fd, &st) || st.st_size < 4 || st.st_size > 4000000001LL) return 2;
    uint64_t N = st.st_size - 1;
    auto c = static_cast<const uint8_t *>(mmap(nullptr, st.st_size, PROT_READ, MAP_PRIVATE, fd, 0));
    close(fd);
    if (c == MAP_FAILED || c[0] != 0 || c[1] != 1) return 2;
    int j = 0;
#ifndef RAW_COST
    std::vector<uint64_t> ends;
    unsigned long long v;
    while (std::scanf("%llu", &v) == 1) {
        if (!ends.empty() && v < ends.back()) return 2;
        ends.push_back(v);
    }
    if (ends.empty() || ends[0] != 1 || ends.back() < N/3) return 2;
#endif
    for (uint64_t n = 1; n <= N/3; ++n) {
#ifndef RAW_COST
        while (n > ends[j]) ++j;
#endif
        const int b = 63 - __builtin_clzll(n), cop = n % 3 != 0;
        const int a = c[n] * Q - j;
        if (a < 0 || a >= bins) return 3;
        uint64_t z = n;
        int previous = 0;
        for (int h = 1; h <= max_step && z <= N/3; ++h) {
            z *= 3;
            const int d = c[n] + 3*h - c[z];
            if (d < previous || a < Q*d) return 4;
            Cell *row = data[b][h][cop];
            row[a].before++;
            row[a-Q*d].after++;
            row[a].hit += d > 0;
            row[a].first += d > 0 && previous == 0;
            row[a].at_risk += previous == 0;
            row[a].amount += d;
            previous = d;
        }
    }
    std::puts("b,h,coprime,k,before,after,hit,first,at_risk,amount");
    for (int b = 0; b < blocks; ++b) {
        for (int h = 1; h <= max_step; ++h) {
            for (int cop = 0; cop < 2; ++cop) {
                for (int k = 0; k < bins; ++k) {
                    auto x = data[b][h][cop][k];
                    if (x.before || x.after) {
                        std::printf("%d,%d,%d,%d,%lu,%lu,%lu,%lu,%lu,%lu\n", b,h,cop,k,
                                    (unsigned long)x.before, (unsigned long)x.after,
                                    (unsigned long)x.hit, (unsigned long)x.first,
                                    (unsigned long)x.at_risk, (unsigned long)x.amount);
                    }
                }
            }
        }
    }
    return std::ferror(stdout) ? 5 : 0;
}

// Standalone all-values DP for EXP-0023. No project data or floating point.
// Compile with g++ -std=c++17 -O3 -Wall -Wextra scan.cpp -o /tmp/atlas3-scan
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U = std::uint32_t;
using Wide = __uint128_t;
using Byte = std::uint8_t;
static Wide cube(U n) { return Wide(n)*n*n; }

int main(int argc, char **argv) {
    if (argc != 4) {
        std::cerr << "usage: scan N price.bin cells.csv\n";
        return 2;
    }
    const auto arg = std::stoull(argv[1]);
    if (arg < 2 || arg > 200000000) throw std::invalid_argument("N outside 2..200000000");
    const U N = U(arg);
    // M[k] = min(N, floor(3^(k/3))). Compute by exact integer bisection.
    // 3^78 < 2^128 and 3^78 > N^3.
    std::array<U, 79> M{};
    Wide power = 1;
    for (U k = 0; k < M.size(); ++k) {
        U lo = 1, hi = N;
        while (lo < hi) {
            U mid = lo + (hi-lo+1)/2;
            if (cube(mid) <= power) lo = mid;
            else hi = mid-1;
        }
        M[k] = lo;
        power *= 3;
    }
    std::array<std::array<U, 48>, 81> largest{}, counts{};
    std::vector<Byte> c(N+1, 255);
    c[0] = 0; // file padding only
    c[1] = 1;
    constexpr U block = 19683;
    std::array<U, block> trits{};
    for (U i=1; i<block; ++i) trits[i] = trits[i/3] + i%3;
    std::uint64_t products = 0, sums = 0, terminals = 0;
    U first = 0, maxval = 0, witness = 0;
    U lower = 0;
    for (U n=1; n<=N; ++n) {
        if (n > 1) {
            const U product = c[n]; // all factor pairs 2 <= i <= j < n seen
            U best = std::min(product, U(c[n-1])+1);
            // Any improving split i+(n-i), i <= n-i, needs
            // C(i) <= best-1-ceil(3 log_3 ceil(n/2)).
            while (M.at(lower) < (n+1)/2) ++lower;
            const U limit = (best <= lower+1) ? 0 :
                std::min(n/2, M.at(best-1-lower));
            for (U i=2; i<=limit; ++i)
                best = std::min(best, U(c[i])+c[n-i]);
            sums += std::max(U(1), limit);
            c[n] = Byte(best);
            if (best < product && n%3 == 0 && n > 3) {
                ++terminals;
                if (!first) first = n;
                U v = 0;
                for (U u=n; u%3 == 0; u/=3) ++v;
                if (v > maxval) { maxval = v; witness = n; }
            }
        }
        const U s = trits[n/block] + trits[n%block];
        largest.at(c[n]).at(s) = n;
        ++counts.at(c[n]).at(s);
        if (n <= N/2) {
            const U limit = std::min(n, N/n);
            for (U i=2; i<=limit; ++i)
                c[n*i] = std::min(c[n*i], Byte(c[n]+c[i]));
            if (limit >= 2) products += limit-1;
        }
    }
    std::ofstream prices(argv[2], std::ios::binary);
    prices.write(reinterpret_cast<const char*>(c.data()), c.size());
    prices.close();
    std::ofstream table(argv[3]);
    table << "price,digit_sum,count,largest\n";
    for (U cost=0; cost<largest.size(); ++cost)
        for (U s=0; s<largest[cost].size(); ++s)
            if (largest[cost][s])
                table << cost << ',' << s << ',' << counts[cost][s]
                      << ',' << largest[cost][s] << '\n';
    table.close();
    if (!prices || !table) throw std::runtime_error("output error");
    std::cout << "N " << N << " product pairs " << products
              << " sum pairs " << sums << '\n'
              << "Terminal multiples of 3 above 3: " << terminals
              << " first " << first << " highest valuation " << maxval
              << " first witness " << witness << '\n';
}

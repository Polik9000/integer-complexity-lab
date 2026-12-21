// Exploratory extension after Theorem E. Each row describes a finite prefix.
// Record a prefix at every observed positive drop, including non-final ones.
#include <array>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

struct Stats {
    int hits = 0, first = 0, with_two = 0, flat_two = 0, last = 0;
};

int main(int argc, char **argv) {
    constexpr int top = 400000000;
    constexpr int limit = top / 3;
    if (argc != 2) return 2;
    std::vector<unsigned char> cost(top + 1);
    std::ifstream input(argv[1], std::ios::binary);
    if (!input.read(reinterpret_cast<char*>(cost.data()), top + 1)) return 2;
    std::vector<bool> prime(limit + 1, true);
    prime[0] = prime[1] = false;
    for (int p = 2; p * p <= limit; ++p) {
        if (prime[p]) {
            for (int i = p * p; i <= limit; i += p) prime[i] = false;
        }
    }

    std::map<std::string, std::array<Stats, 2>> counts;
    int eligible[20][2]{};
    for (int n = 2; n <= limit; ++n) {
        if (n % 3 == 0) continue;
        int kind = prime[n];
        std::string pattern;
        Stats *last = nullptr;  // map insertions preserve references
        for (int x = n; x <= limit; x *= 3) {
            int saving = cost[x] + 3 - cost[3*x];
            if (saving < 0 || saving > 9) throw std::runtime_error("digit encoding");
            pattern.push_back(char('0' + saving));
            if (pattern.size() >= 20) throw std::runtime_error("length");
            ++eligible[pattern.size()][kind];
            if (!saving) continue;
            Stats &s = counts[pattern][kind];
            last = &s;
            if (!s.hits++) s.first = n;
            int y = 3*x;
            if (y <= top/9) {
                ++s.with_two;
                if (cost[3*y] == cost[y]+3 && cost[9*y] == cost[y]+6) ++s.flat_two;
            }
        }
        if (last) ++last->last;
    }

    std::cout << "drops,prime,eligible,hits,least,with_two,flat_two,last_observed\n";
    for (const auto &[pattern, both] : counts) {
        for (int kind = 0; kind <= 1; ++kind) {
            const Stats &s = both[kind];
            std::cout << pattern << ',' << kind << ',' << eligible[pattern.size()][kind]
                      << ',' << s.hits << ',' << s.first << ',' << s.with_two << ','
                      << s.flat_two << ',' << s.last << '\n';
        }
    }
}

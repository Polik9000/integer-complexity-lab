// Read only the preflighted 400m byte arrays. No root enumeration here.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

constexpr int N = 400000000;
using Bytes = std::vector<unsigned char>;
Bytes read_table(const std::string &name) {
    std::ifstream in(name, std::ios::binary);
    Bytes v(N + 1);
    if (!in.read(reinterpret_cast<char *>(v.data()), N + 1) || in.peek() != EOF)
        throw std::runtime_error("wrong table length");
    return v;
}

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    const auto c = read_table(std::string(argv[1]) + "/cost.bin");
    const auto flags = read_table(std::string(argv[1]) + "/flags.bin");
    using Steps = std::vector<int>;
    struct Row { int count = 0, least = 0; };
    std::map<Steps, Row> rows;
    int seeds = 0, edges = 0, drops = 0, prod = 0, adjacent = 0, joint = 0;
    int first_decrease = 0, last_first = 0, first_seed = 0;
    Steps steps;
    steps.reserve(20);
    for (int n = 1; n <= N / 3; ++n) {
        if (n % 3 == 0) continue;
        ++seeds;
        steps.clear();
        int total = 0, last = 0;
        for (int x = n; x <= N / 3; x *= 3) {
            int d = c[x] + 3 - c[3*x];
            if (d < 0 || (x > 1 && d == 0 && !(flags[3*x] & 2)))
                throw std::runtime_error("tripling construction");
            ++edges;
            steps.push_back(d);
            if (!d) continue;
            if (d > 3 && !first_decrease) first_decrease = x;
            if (!total && int(steps.size()) > last_first) {
                last_first = int(steps.size());
                first_seed = n;
            }
            ++drops;
            prod += bool(flags[3*x] & 2);
            if (last > 0 && last+1 == int(steps.size())) ++adjacent;
            last = int(steps.size());
            total += d;
            if (total != c[n] + 3*last - c[3*x])
                throw std::runtime_error("non-telescoping savings");
            auto &r = rows[steps];
            if (!r.count++) r.least = n;
        }
        joint += last >= 3 && total >= 3;
    }
    if (edges != N / 3 || drops != 5489673 || joint != 27)
        throw std::runtime_error("incomplete coverage or ledger disagreement");
    std::cout << "seeds " << seeds << " edges " << edges << " drops " << drops
              << " product_possible_at_drop_target " << prod
              << " adjacent_pairs " << adjacent << " joint_lower " << joint << '\n'
              << "latest_first " << last_first << " least_seed " << first_seed
              << " first_price_decrease_in_chain_order " << first_decrease << '\n'
              << "prefix count least_seed ordinary_costs_through_prefix\n";
    for (const auto &[seq, r] : rows) {
        for (int d : seq) std::cout << d;
        std::cout << ' ' << r.count << ' ' << r.least << ' ' << int(c[r.least]);
        int x = r.least;
        for (int d : seq) {
            x *= 3;
            if (d >= 10) throw std::runtime_error("ambiguous prefix encoding");
            std::cout << ',' << int(c[x]);
        }
        std::cout << '\n';
    }
}

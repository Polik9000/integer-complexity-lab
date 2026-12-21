// Check the ternary block lemma on every proper split through one million.
// Tightness is only used for a breakdown of the arithmetic experiment.
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

constexpr int limit = 1000000;
using List = std::vector<unsigned char>;

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    List cost(limit+1), weight(limit+1), high(limit+1), low(limit+1);
    std::ifstream input(argv[1], std::ios::binary);
    if (!input.read(reinterpret_cast<char *>(cost.data()), limit+1) || input.peek() != EOF)
        throw std::runtime_error("dense length");
    for (int n=1; n<=limit; ++n) {
        weight[n] = weight[n/3]+n%3;
        high[n] = n >= 3 ? 1+high[n/3] : 0;
        low[n] = n%3 == 0 ? 1+low[n/3] : 0;
    }
    int64_t pairs=0, tight=0, projections=0, certified=0, useful=0, with_carry=0;
    int64_t sharp=0, ignoring=0;
    int first=limit+1;
    std::vector<int> witness;
    for (int d=2; d*d<=limit; ++d) {
        const int span=high[d]-low[d];
        for (int f=d; d*f<=limit; ++f) {
            const int n=d*f;
            const bool optimal=cost[d]+cost[f]==cost[n];
            ++pairs;
            tight+=optimal;
            int loss=weight[d]*weight[f]-weight[n];
            if (loss<0 || loss%2) throw std::runtime_error("carry count");
            int moves=loss/2;
            for (int k=1, power=3; power<n; ++k, power*=3) {
                int b=n%power;
                if (!b) continue;
                ++projections;
                int gap=k-high[b];
                if (gap-moves>span) {
                    if (b%d || (n-b)%d) throw std::runtime_error("wrong block");
                    ++certified;
                    if (optimal && weight[d]>1) {
                        ++useful;
                        with_carry+=moves>0;
                    }
                } else if (optimal && b%d) {
                    sharp+=gap-moves==span;
                    ignoring+=gap>span;
                    if (gap-moves==span && gap>span && span>0 && k>=4 && n<first) {
                        witness={n,d,f,k,n/power,b,span,moves,gap};
                        first=n;
                    }
                }
            }
        }
    }
    if (tight!=3864022 || !useful || !with_carry || witness.empty())
        throw std::runtime_error("coverage or negative control");
    std::cout << "pairs " << pairs << " tight " << tight
              << " nonzero projections " << projections << '\n'
              << "separated " << certified << " tight_nonpure " << useful
              << " tight_nonpure_carry " << with_carry << '\n'
              << "tight violations if weak " << sharp << " if no carry " << ignoring << '\n'
              << "example n d f k a b span carries gap";
    for (int v : witness) std::cout << ' ' << v;
    std::cout << '\n';
}

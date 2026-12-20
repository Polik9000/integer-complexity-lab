// Independent destination-block DP for Atlas B2. g++ -O3 -std=c++17
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U = uint64_t;
using Byte = uint8_t;
using Wide = unsigned __int128;
using namespace std;

static void save(const string &path, const vector<Byte> &data) {
    ofstream out(path, ios::binary);
    out.exceptions(ios::failbit | ios::badbit);
    out.write(reinterpret_cast<const char*>(data.data()), data.size());
}

// E(k), the largest product of positive parts of k. See REPORT.md.
static U maximum(unsigned k) {
    if (k < 5) return k;
    return 3 * maximum(k - 3);
}

struct Totals {
    U cat[4]{1,0,0,0}, adds=0, muls=0, plus=0, alone=0, drop=0, low=0;
    void print(unsigned n, unsigned peak) const {
        cout << n << ' ' << peak;
        for (auto v:cat) cout << ' ' << v;
        cout << ' ' << adds << ' ' << muls << ' ' << plus << ' ' << alone
             << ' ' << drop << ' ' << low << endl;
    }
};

int main(int argc, char **argv) {
    if (argc != 3) throw invalid_argument("usage: wide_ref N existing-output-directory");
    auto limit = stoull(argv[1]);
    if (limit < 1 || limit > 400000000) throw out_of_range("N");
    const unsigned N = limit, dense = min(N,1000000u);
    const string dest = string(argv[2]) + "/";
    array<U,81> cap{};
    array<Wide,81> power{};
    power[0]=1;
    for (unsigned k=1; k<=80; ++k) {
        cap[k]=maximum(k);
        power[k]=3*power[k-1];
    }
    vector<Byte> cost(N+1), flags(N+1), counts(4*(dense+1));
    cost[1]=1;
    Totals t;
    unsigned peak=1;
    if (N==1) t.print(1,1);
    // All nontrivial product children in this block are < lo.
    for (unsigned lo=2,hi; lo<=N; lo=hi+1) {
        hi=min({N,2*lo-1,lo+65535});
        vector<Byte> product(hi-lo+1,255);
        vector<uint16_t> ways(hi-lo+1);
        for (unsigned x=2; x*x<=hi; ++x) {
            unsigned y=max(x,(lo+x-1)/x);
            const unsigned price=cost[x];
            for (unsigned i=x*y-lo; i<ways.size(); i+=x, ++y) {
                unsigned k=price+cost[y];
                if (k<product[i]) {
                    product[i]=k;
                    ways[i]=1;
                } else if (k==product[i]) {
                    ++ways[i];
                }
            }
        }
        for (unsigned n=lo; n<=hi; ++n) {
            unsigned p=product[n-lo], one=1+cost[n-1];
            unsigned best=min(p,one);
            if (best>80) throw overflow_error("increase bound on k");
            unsigned a_count=(best==one);
            for (unsigned x=2; x<=n/2; ++x) {
                unsigned y=n-x;
                if (U(x)*y>cap[best]) break;
                unsigned k=cost[x]+cost[y];
                if (k<best) {
                    best=k;
                    a_count=1;
                } else if (k==best) {
                    ++a_count;
                }
            }
            unsigned m_count=(best==p ? ways[n-lo] : 0);
            if (!a_count && !m_count) throw logic_error("no witness");
            cost[n]=best;
            peak=max(peak,best);
            unsigned cls=(a_count!=0)+2*(m_count!=0);
            bool plus=(best==one), alone=plus && a_count+m_count==1;
            flags[n]=cls+4*plus+8*alone;
            if (n<=dense) {
                if (max(a_count,m_count)>65535) throw overflow_error("root counts");
                counts[4*n]=a_count & 255;
                counts[4*n+1]=a_count >> 8;
                counts[4*n+2]=m_count & 255;
                counts[4*n+3]=m_count >> 8;
            }
            ++t.cat[cls];
            t.adds+=a_count;
            t.muls+=m_count;
            t.plus+=plus;
            t.alone+=alone;
            t.drop+=(n%3==0 && best<cost[n/3]+3u);
            t.low+=(Wide(n)*n*n>power[best-1]);
            if (n==N || n==10000 || n==100000 || n==1000000 ||
                n==10000000 || n==100000000) t.print(n,peak);
        }
    }
    save(dest+"cost.bin",cost);
    save(dest+"flags.bin",flags);
    save(dest+"counts.bin",counts);
    // Independently sieve all primes; use no prime rank or threshold as input.
    vector<bool> composite(N+1);
    for (unsigned p=2; p*p<=N; ++p)
        if (!composite[p])
            for (unsigned j=p*p; j<=N; j+=p) composite[j]=true;
    unsigned rank=0, failures=0;
    for (unsigned p=2; p<=N; ++p) if (!composite[p]) {
        ++rank;
        if (cost[p]!=cost[p-1]+1) {
            ++failures;
            cout << "exception " << p << ' ' << rank << ' ' << int(cost[p])
                 << ' ' << int(cost[p-1]) << endl;
        }
    }
    cout << "primes " << rank << ' ' << failures << endl;
}

// Last observed drop and cumulative saving at the 400M horizon.
// A 3-free seed is visited exactly once. Index 1 is excluded.
#include <fstream>
#include <iostream>
#include <vector>
#include <stdexcept>
using namespace std;

int main(int argc, char **argv) {
    constexpr int top = 400000000;
    if (argc != 2) return 2;
    vector<unsigned char> c(top + 1);
    ifstream in(argv[1], ios::binary);
    if (!in.read(reinterpret_cast<char*>(c.data()), top+1)) return 2;
    int count[20][61]{}, first[20][61]{}, witness[20][61]{};
    for (int n=2; n<=top/3; ++n) {
        if (n%3 == 0) continue;
        int x=n, idx=0, last=0, saving=0;
        while (x <= top/3) {
            ++idx;
            int dc=c[x]+3-c[3*x];
            if (dc<0) throw runtime_error("cost increase");
            saving+=dc;
            if (dc) last=idx;
            x*=3;
        }
        if (last>=20 || saving>=61) throw runtime_error("histogram overflow");
        if (!count[last][saving]++) {
            first[last][saving]=n;
            witness[last][saving]=x;
        }
    }
    for (int i=0; i<20; ++i) for (int g=0; g<61; ++g) if (count[i][g]) {
        int n=first[i][g];
        cout << i << ' ' << g << ' ' << count[i][g] << ' ' << n;
        for (int j=0; n<=witness[i][g]; n*=3, ++j) cout << ' ' << c[n]-3*j;
        cout << '\n';
    }
}

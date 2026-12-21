// Contiguous flag / price analyses only. Run via wide.py after preflight.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using i64 = int64_t;
using Bytes = vector<uint8_t>;
constexpr int cut = 10000000;
constexpr int mod = 210;
struct Cell {
    int pos=0, total=0;
    void see(bool x) {++total; pos += x;}
    bool predict() const {return pos*2 > total;}
};
struct Pair {
    i64 total=0, diff=0, wins=0, ties=0, distance=0;
    void see(int d, int gap) {
        ++total; diff+=d; wins+=d>0; ties+=d==0; distance+=gap;
    }
};
struct Run {
    int prior=0, now=0, best=0, start=0;
    void see(int n, bool hit) {
        now=hit ? now+1 : 0;
        if(now>best) {best=now; start=n-now+1;}
        prior+=hit;
    }
};

Bytes read_prefix(const string &path, int hi) {
    ifstream in(path,ios::binary);
    Bytes v(hi+1);
    if(!in.read(reinterpret_cast<char*>(v.data()),hi+1)) throw runtime_error(path);
    return v;
}

int main(int argc, char** argv) {
    if(argc!=3) return 2;
    const bool test = string(argv[2])=="high";
    const int lo=test?cut+1:2, hi=test?400000000:cut;
    const string base(argv[1]);
    auto c=read_prefix(base+"/cost.bin",hi), f=read_prefix(base+"/flags.bin",hi);
    vector<bool> composite(hi+1);
    for(int p=2;p*p<=hi;++p) if(!composite[p])
        for(int u=p*p;u<=hi;u+=p) composite[u]=true;
    // Small digit tables and integer-only digit cutpoints.
    constexpr int radix=19683;
    array<int,radix> w{};
    for(int i=1;i<radix;++i) w[i]=w[i/3]+i%3;
    auto s3=[&](int n){int t=n/radix;return w[n%radix]+w[t%radix]+t/radix;};
    auto s2=[](int n){return __builtin_popcount(unsigned(n));};
    auto L2=[](int n){return 32-__builtin_clz(unsigned(n));};
    vector<int> p3{1};
    while(p3.back()<=hi) p3.push_back(3*p3.back());
    auto bin=[](int z){return z<-2 ? 0 : z>2 ? 2 : 1;};
    auto id=[&](int n,int l3){
        return 9*(n%mod)+3*bin(2*s2(n)-L2(n)-1)+bin(s3(n)-l3);
    };
    Cell global, byres[mod], bydigits[mod*9];
    int l3=1;
    for(int n=2;n<=cut;++n) {
        if(n==p3[l3]) ++l3;
        bool forced=f[n]&8;
        global.see(forced); byres[n%mod].see(forced); bydigits[id(n,l3)].see(forced);
    }
    int confusion[3][2][2]={};
    Pair pairs[2][2][2];
    int diff[82]={}, first[82]={}, byflag[2][16]={}, local[3]={};
    int gain[6][83]={}, at[6][83]={};
    const int primes[]={2,3,5,7,11,13};
    Run runs[5];
    int firstStrict=0;
    l3=1;
    for(int n=lo;n<=hi;++n) {
        while(n>=p3[l3]) ++l3;
        auto flag=f[n];
        bool forced=flag&8;
        bool pred[]={global.predict(),byres[n%mod].predict(),bydigits[id(n,l3)].predict()};
        for(int j=0;j<3;++j) ++confusion[j][forced][pred[j]];
        ++byflag[composite[n]][flag];
        if((flag&1) && !(flag&4)) {
            cout<<"exception "<<n<<" "<<(int)c[n]<<" "<<(int)flag<<"\n";
            if(!(flag&2) && !firstStrict) firstStrict=n;
        }
        runs[0].see(n,(flag&3)==1); runs[1].see(n,(flag&3)==2);
        runs[2].see(n,(flag&3)==3); runs[3].see(n,forced); runs[4].see(n,flag&4);
        if(n>lo) {
            int d=c[n-1]-c[n]+1;
            if(!diff[d]++) first[d]=n;
        }
        if(n>lo && n<hi) {
            ++local[0]; local[1]+=c[n]<min(c[n-1],c[n+1]);
            local[2]+=c[n]>max(c[n-1],c[n+1]);
        }
        // Each candidate belongs to exactly one aligned pair before matching.
        if(n>=100000 && n%420<210 && n+210<=hi && n+210<p3[l3] && L2(n)==L2(n+210)) {
            int d[]={s2(n+210)-s2(n),s3(n+210)-s3(n)};
            bool rough=(n%2 && n%3 && n%5 && n%7);
            for(int j=0;j<2;++j) if(d[j] && !d[1-j])
                pairs[j][rough][d[j]>0].see((d[j]>0?1:-1)*(c[n+210]-c[n]),abs(d[j]));
        }
    }
    for(int i=0;i<6;++i) {
        int p=primes[i];
        for(int n=max(2,(lo+p-1)/p);n<=hi/p;++n) {
            int g=c[n]+c[p]-c[n*p];
            if(g<0 || g>=83) throw runtime_error("gain");
            if(!gain[i][g]++) at[i][g]=n;
        }
    }
    // First and last observable strict changes at positive powers of 3,
    // grouped by 3-free seed and endpoint of the whole in-range chain.
    int depth[20][20]={}, example[20][20]={};
    for(int n=2;n<=hi/3;++n) if(n%3) {
        int x=n,j=0,u=0,v=0;
        while(x<=hi/3) {
            ++j;
            if(c[3*x]<c[x]+3) {
                if(!u) u=j;
                v=j;
            }
            x*=3;
        }
        if(x>=lo && !depth[u][v]++) example[u][v]=n;
    }
    cout<<"interval "<<lo<<" "<<hi<<"\nfirstStrict "<<firstStrict<<"\n";
    for(int i=0;i<2;++i) for(int j=0;j<16;++j)
        if(byflag[i][j]) cout<<"flag "<<i<<" "<<j<<" "<<byflag[i][j]<<"\n";
    for(int i=0;i<3;++i) {
        cout<<"predict "<<i;
        for(auto &row:confusion[i]) for(int v:row) cout<<" "<<v;
        cout<<"\n";
    }
    for(int i=0;i<2;++i) for(int r=0;r<2;++r) for(int o=0;o<2;++o) {
        auto z=pairs[i][r][o];
        cout<<"match "<<i+2<<" "<<r<<" "<<o<<" "<<z.total<<" "<<z.diff
            <<" "<<z.wins<<" "<<z.ties<<" "<<z.distance<<"\n";
    }
    for(int i=0;i<5;++i) cout<<"run "<<i<<" "<<runs[i].prior<<" "
        <<runs[i].best<<" "<<runs[i].start<<"\n";
    for(int i=0;i<82;++i) if(diff[i]) cout<<"difference "<<i-1<<" "<<diff[i]<<" "<<first[i]<<"\n";
    cout<<"extrema "<<local[0]<<" "<<local[1]<<" "<<local[2]<<"\n";
    for(int i=0;i<6;++i) for(int j=0;j<83;++j) if(gain[i][j])
        cout<<"gain "<<primes[i]<<" "<<j<<" "<<gain[i][j]<<" "<<at[i][j]<<"\n";
    for(int i=0;i<20;++i) for(int j=0;j<20;++j) if(depth[i][j])
        cout<<"depth "<<i<<" "<<j<<" "<<depth[i][j]<<" "<<example[i][j]<<"\n";
}

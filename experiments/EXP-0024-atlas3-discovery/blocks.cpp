// EXP-0024. Exact factor and representation statistics for fixed source blocks.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>
using namespace std;
using U = uint64_t;

int weight(U n,int base) {
    int w=0;
    for (;n;n/=base) w+=n%base;
    return w;
}
int zeck(U n) {
    static const vector<U> fib=[](){
        vector<U> f{1,2};
        while(f.back()<=4000000000ULL) f.push_back(f.back()+f[f.size()-2]);
        return f;
    }();
    int w=0;
    for (auto it=fib.rbegin();it!=fib.rend();++it) if(n>=*it) {
        ++w;
        n-=*it;
    }
    return w;
}
struct Cell {
    U count=0,sum=0,tight=0,strict=0,zero=0;
    void add(int c,int d) {
        ++count;
        sum+=c;
        tight+=d==0;
        strict+=d>2;
        zero+=d==2;
    }
};
int main(int argc,char** argv) try {
    if(argc!=4) throw runtime_error("usage: blocks cost.bin START LENGTH");
    U start=stoull(argv[2]), len=stoull(argv[3]);
    if(!start || start>2000000000 || !len || len>1000000 || start+len-1>2000000000)
        throw runtime_error("range");
    ifstream in(argv[1],ios::binary);
    auto read=[&](U pos,U size) {
        vector<unsigned char> data(size);
        in.seekg(pos);
        if(!in.read(reinterpret_cast<char*>(data.data()),size))
            throw runtime_error("incomplete input");
        return data;
    };
    auto a=read(start,len), b=read(2*start,2*len-1);
    // Segmented factor sieve. The unsieved cofactor, if any, is prime.
    vector<U> rem(len);
    vector<int> omega(len), big(len);
    for(U i=0;i<len;++i) rem[i]=start+i;
    for(U p=2;p*p<start+len;++p)
        for(U i=(p-start%p)%p;i<len;i+=p) if(rem[i]%p==0) {
            ++omega[i];
            do { ++big[i]; rem[i]/=p; } while(rem[i]%p==0);
        }
    Cell table[7][100]{};
    for(U i=0;i<len;++i) {
        U n=start+i;
        int cost=a[i], save=cost+2-b[2*i];
        if(!cost || cost>72 || !b[2*i] || save<0) throw runtime_error("invalid cost");
        if(rem[i]>1) { ++omega[i]; ++big[i]; }
        int features[]={omega[i],big[i],weight(n,2),weight(n,3),zeck(n),int(n%6),cost};
        for(int j=0;j<7;++j) table[j][features[j]].add(cost,save);
    }
    const char* names[]={"omega","Omega","binary","ternary","Zeckendorf","mod6","cost"};
    cout<<"start,feature,value,count,sum_C,tight,strict_drop,equal\n";
    for(int j=0;j<7;++j) for(int v=0;v<100;++v) {
        auto z=table[j][v];
        if(z.count) cout<<start<<','<<names[j]<<','<<v<<','<<z.count<<','<<z.sum<<','
                        <<z.tight<<','<<z.strict<<','<<z.zero<<'\n';
    }
} catch(const exception& e) { cerr<<e.what()<<'\n'; return 1; }

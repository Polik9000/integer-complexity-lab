// EXP-0024. Read a zero-indexed price table. A window is (lo, hi] on TARGETS.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
#include <unistd.h>
using U = uint64_t;
using namespace std;

struct Band {
    U count=0, first=0, last=0;
    void add(U n) {
        if (!count) first=n;
        ++count;
        last=n;
    }
    void dump(const char* type, int a, int b, int c) const {
        if (count) cout << type << ',' << a << ',' << b << ',' << c << ','
                        << count << ',' << first << ',' << last << '\n';
    }
};
static Band fibres[100], runs[100], steps[100][4], jumps[2][201], multi[100][100];
static Band triples[100][100], heights[20];
static const int qs[]={2,3,4,5,6,7,8,10,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};

void scan(const unsigned char* C, U lo, U hi) {
    int ht[100]={};
    for (int i=6; i<100 && U(i)<=hi; ++i) ht[i]=1+ht[C[i]];
    // Count each clipped stretch once. Collatz uses a source window.
    for (U n=lo+1; n<=hi;) {
        int c=C[n];
        U begin=n;
        do {
            fibres[c].add(n);
            heights[ht[c]+(n>5)].add(n);
            if (!(n&1)) jumps[0][100+C[n/2]-c].add(n);
            else if ((3*n+1)/2<=hi) jumps[1][100+C[(3*n+1)/2]-c].add(n);
            ++n;
        } while (n<=hi && C[n]==c);
        runs[min<U>(n-begin,99)].add(begin);
    }
    for (int q: qs) {
        if (U(q)>hi) continue;
        int record=-1;
        for (U n=lo/q+1; n<=hi/q; ++n) {
            int d=C[n]+C[q]-C[q*n];
            if (d<0 || d>=100) throw runtime_error("invalid saving");
            multi[q][d].add(n);
            if (d>record) {
                record=d;
                cout << "record," << q << ',' << d << ',' << int(C[n]) << ",1," << n << ',' << q*n << '\n';
            }
        }
        // Two consecutive strict decreases, and two consecutive non-increases.
        U square=U(q)*q;
        for (U n=lo/square+1; n<=hi/square; ++n) {
            int i=int(C[n])-C[q*n], j=int(C[q*n])-C[square*n];
            if (i>=0 && j>=0) {
                steps[q][(i>0)+2*(j>0)].add(n);
                if (q==2) triples[i][j].add(n);
            }
        }
    }
    for (int i=0;i<100;++i) {
        fibres[i].dump("fibre",i,0,0);
        runs[i].dump("run",i,0,0);
        if(i<20) heights[i].dump("height",i,0,0);
        for(int j=0;j<100;++j) {
            multi[i][j].dump("saving",i,j,0);
            triples[i][j].dump("double",i,j,0);
        }
        for(int j=0;j<4;++j) steps[i][j].dump("pair",i,j,0);
    }
    for(int p=0;p<2;++p) for(int j=0;j<=200;++j)
        jumps[p][j].dump("collatz",p,j-100,0);
}
int main(int argc,char** argv) try {
    if(argc!=4) throw runtime_error("usage: scan cost.bin LO HI");
    U lo=stoull(argv[2]), hi=stoull(argv[3]);
    int fd=open(argv[1],O_RDONLY);
    struct stat s{};
    if (fd<0 || fstat(fd,&s) || lo>=hi || hi>4000000000ULL || U(s.st_size)<=hi)
        throw runtime_error("bad range or table");
    void* ptr=mmap(nullptr,hi+1,PROT_READ,MAP_PRIVATE,fd,0);
    if(ptr==MAP_FAILED) throw runtime_error("mmap");
    close(fd);
    auto C=static_cast<const unsigned char*>(ptr);
    if(C[0] || C[1]!=1) throw runtime_error("bad header");
    for(U n=1;n<=hi;n++) if(!C[n] || C[n]>min<U>(n,72)) throw runtime_error("bad cost");
    cout << "type,a,b,c,count,first,last\n";
    scan(C,lo,hi);
    munmap(ptr,hi+1);
} catch(const exception& e) { cerr << e.what() << '\n'; return 1; }

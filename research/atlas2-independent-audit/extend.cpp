// Check the literal H-0006 at horizon three. Only 50 million extra costs.
#include <cstdint>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
#include <fcntl.h>
#include <sys/mman.h>
using namespace std;
using I=uint64_t;
int main(int argc,char**argv){
 assert(argc==2);constexpr I M=4000000000, H=4050000000;
 int fd=open(argv[1],O_RDONLY);assert(fd>=0);
 auto c=(unsigned char*)mmap(nullptr,M+1,PROT_READ,MAP_PRIVATE,fd,0);assert(c!=MAP_FAILED);
 vector<unsigned char> more(H-M,100);
 auto val=[&](I n){return n<=M?c[n]:more[n-M-1];};
 I E[101]={0,1,2,3,4};for(int i=5;i<=100;i++)E[i]=3*E[i-3];
 for(I d=2;d*d<=H;d++){
   I m=max(d,M/d+1);
   for(I x=d*m;x<=H;x+=d,m++)if(more[x-M-1]>c[d]+c[m])more[x-M-1]=c[d]+c[m];
 }
 for(I n=M+1;n<=H;n++){
   int u=min(int(val(n)),1+val(n-1));assert(u<=100);
   int i=(u-1)/2;while(i>1 && E[i]+E[u-1-i]<n)--i;
   for(I j=2;j<=min(n/2,E[i]);j++)u=min(u,val(j)+val(n-j));
   more[n-M-1]=u;
 }
 I first[500]={};
 for(I n=1;n<=H/27;n++){
   int x=val(n)+3-val(3*n),y=val(3*n)+3-val(9*n),z=val(9*n)+3-val(27*n);
   assert(min({x,y,z})>=0);
   if(z && x+y+z<=4 && !first[100*x+10*y+z])first[100*x+10*y+z]=n;
 }
 for(int x=0;x<4;x++)for(int y=0;y<4-x;y++)for(int z=1;z<=4-x-y;z++)
    cout<<x<<y<<z<<" "<<first[100*x+10*y+z]<<"\n";
}

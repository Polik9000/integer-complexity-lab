// c[0] = 0 for comparison. No input file or heuristic bound.
// E[j] = largest integer with cost <= j (Selfridge). For a cheaper
// sum, sort by cost, not by value. For i <= floor((u-1)/2), its
// value is at most E[i]+E[u-1-i]. Test all j <= E[i_max].
// Product sieve operates on [L,H) with H <= 2L so both factors are final.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <cassert>
#include <fcntl.h>
#include <sys/mman.h>
#include <unistd.h>
using I = uint64_t;
using namespace std;
int main(int argc,char**argv){
 if(argc!=3) return 2;
 I N=strtoull(argv[1],nullptr,10); assert(N>=2&&N<=4000000000ULL);
 int fd=open(argv[2],O_RDWR|O_CREAT|O_EXCL,0600);
 if(fd<0||ftruncate(fd,N+1)) return 3;
 auto c=(unsigned char*)mmap(nullptr,N+1,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0);
 assert(c!=MAP_FAILED);
 I E[102]={0,1,2,3,4}; for(int i=5;i<=100;i++) E[i]=3*E[i-3];
 I mx[101][51]={};
 for(int u=2;u<=100;u++)
 for(int i=(u-1)/2;i>0;i--)mx[u][i]=max(mx[u][i+1],E[i]+E[u-1-i]);
 c[0]=0;c[1]=1;
 for(I L=2,H;L<=N;L=H){
  H=min({2*L,L+(1UL<<20),N+1});
  fill(c+L,c+H,101);
  for(I d=2;d*d<H;d++){
   I m=max(d,(L+d-1)/d); int cd=c[d];
   for(I x=d*m;x<H;x+=d,m++) if(c[x]>cd+c[m]) c[x]=cd+c[m];
  }
  for(I x=L;x<H;x++){
   int u=min((int)c[x],1+c[x-1]); assert(u<=100);
   int i=1;while(mx[u][i+1]>=x)i++;
   I cap=min(E[i],x/2);
   for(I j=2;j<=cap;j++)u=min(u,c[j]+c[x-j]);
   c[x]=u;
   if(x<=20000){
    int v=100;for(I j=1;j<=x/2;j++){
     v=min(v,c[j]+c[x-j]);if(j>=2 && !(x%j))v=min(v,c[j]+c[x/j]);
    }assert(v==u);
   }
  }
  if((L>>27)!=(H>>27)||H==N+1)fprintf(stderr,"%lu %d\n",H-1,c[H-1]);
 }
 munmap(c,N+1);close(fd);
}

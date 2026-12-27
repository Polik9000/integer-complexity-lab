// EXP-0024. Fresh segmented reconstruction. Never replace an existing file.
// The right endpoint is at most twice the left, so both product factors
// have already been priced. Addition uses the exact Selfridge cutoff.
#include <sys/mman.h>
#include <unistd.h>
#include <algorithm>
#include <fcntl.h>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using U=uint64_t;
using Wide=unsigned __int128;
int main(int argc,char** argv){
 if(argc!=3)return 1;
 U N=strtoull(argv[2],nullptr,10);
 if(N<1||N>4000000000ULL)return 1;
 int fd=open(argv[1],O_CREAT|O_EXCL|O_RDWR,0600);
 if(fd<0||ftruncate(fd,N+1))return 1;
 auto c=static_cast<uint8_t*>(mmap(nullptr,N+1,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0));
 if(c==MAP_FAILED)return 1;
 U bound[81];
 Wide power=1;
 for(int k=0;k<=80;++k,power*=3){
   U l=0,h=1ULL<<43;
   while(l+1<h){
      U t=(l+h)/2;
      if(Wide(t)*t*t<=power)l=t;else h=t;
   }
   bound[k]=l;
 }
 c[0]=0;c[1]=1;
 for(U l=2;l<=N;){
  U end=std::min({N+1,2*l,l+524288});
  std::fill(c+l,c+end,255);
  for(U d=2;d*d<end;++d){
     U f=std::max(d,(l+d-1)/d);
     auto cd=c[d];
     for(U x=f*d;x<end;x+=d,++f){
        uint8_t v=cd+c[f];
        c[x]=std::min(v,c[x]);
     }
  }
  for(U n=l;n<end;++n){
     int best=std::min<int>(c[n],1+c[n-1]);
     if(best>81)return 2;
     for(U a=2;2*a<=n && a*(n-a)<=bound[best-1];++a)
         best=std::min(best,c[a]+c[n-a]);
     c[n]=best;
  }
  if(end/100000000>l/100000000)fprintf(stderr,"done through %llu\n",(unsigned long long)end-1);
  l=end;
 }
 munmap(c,N+1);
 close(fd);
}

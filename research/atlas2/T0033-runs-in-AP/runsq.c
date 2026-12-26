// Longest runs of consecutive certified-unstable terms in the progressions rho + q*N (T0033 illustration).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
int main(int argc,char**argv){
  const char*f=getenv("ICL_COST_BIN"); int fd=open(f,O_RDONLY); off_t sz=lseek(fd,0,SEEK_END);
  const uint8_t*C=mmap(0,sz,PROT_READ,MAP_SHARED,fd,0); uint64_t NMAX=sz-1, lim=NMAX/3;
  int qs[]={2,3,4,5}; 
  for(int qi=0;qi<4;qi++){ int q=qs[qi];
    for(int rho=0;rho<q;rho++){ uint64_t best=0,start=0,cur=0,cs=0;
      for(uint64_t n=(rho?rho:q);n<=lim;n+=q){
        int u=0; uint64_t m=n; int j=0;
        while(m<=NMAX/3){ m*=3; j++; if((int)C[m]<(int)C[n]+3*j){u=1;break;} }
        if(u){ if(!cur) cs=n; cur++; if(cur>best){best=cur;start=cs;} } else cur=0;
      }
      printf("q=%d rho=%d longest=%llu start=%llu\n",q,rho,(unsigned long long)best,(unsigned long long)start);
    }
  }
  return 0;
}

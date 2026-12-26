// Longest runs of consecutive certified-unstable n (a drop C(3^j n) < C(n)+3j seen in the exact table, 3^j n <= NMAX).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
int main(int argc,char**argv){
  const char*f=getenv("ICL_COST_BIN"); if(!f) f="cost.bin"; /* exact table of R-0303 */
  int fd=open(f,O_RDONLY); off_t sz=lseek(fd,0,SEEK_END);
  const uint8_t*C=mmap(0,sz,PROT_READ,MAP_SHARED,fd,0); if(C==MAP_FAILED){perror("mmap");return 1;}
  uint64_t NMAX=sz-1, lim=NMAX/3;
  uint64_t best=0,start=0,cur=0,cs=0; uint64_t hist[64]={0};
  uint64_t firstlen[64]={0};
  for(uint64_t n=1;n<=lim;n++){
    int u=0; uint64_t m=n; int j=0;
    while(m<=NMAX/3){ m*=3; j++; if((int)C[m] < (int)C[n]+3*j){u=1;break;} }
    if(u){ if(cur==0) cs=n; cur++; }
    else { if(cur){ if(cur<64){hist[cur]++; if(!firstlen[cur]) firstlen[cur]=cs;} if(cur>best){best=cur;start=cs;} } cur=0; }
  }
  if(cur){ if(cur<64){hist[cur]++; if(!firstlen[cur]) firstlen[cur]=cs;} if(cur>best){best=cur;start=cs;} } /* run still open at lim */
  printf("NMAX=%llu lim=%llu longest=%llu start=%llu\n",(unsigned long long)NMAX,(unsigned long long)lim,(unsigned long long)best,(unsigned long long)start);
  for(int L=1;L<64;L++) if(hist[L]) printf("L=%d count=%llu first=%llu\n",L,(unsigned long long)hist[L],(unsigned long long)firstlen[L]);
  /* least start of a run of length >= L: minimum over the first maximal runs of length >= L */
  for(int L=1;L<64;L++){ uint64_t m=0; for(int l=L;l<64;l++) if(firstlen[l] && (!m || firstlen[l]<m)) m=firstlen[l];
    if(m) printf("least start of a run of length >= %d: %llu\n",L,(unsigned long long)m); }
  return 0;
}

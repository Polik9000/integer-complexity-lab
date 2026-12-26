// T0035: check Lemma W1 (leaders with delta < 1) over the whole exact table of R-0303 (n <= 4e9).
// A leader is n with 3 ∤ n, or 3 | n and C(n) < 3 + C(n/3). delta(n) = C(n) - 3 log_3 n < 1.
// Prints every leader with delta < 1 that is NOT in {3, 2^a (a<=9), 5*2^a (a<=3), 7*2^a (a<=2), 13, 19, 3^j+1},
// and the total count of leaders with delta < 1.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
static int listed(uint64_t n){
  if(n==3||n==13||n==19) return 1;
  for(int a=0;a<=9;a++) if(n==(1ULL<<a)) return 1;
  for(int a=0;a<=3;a++) if(n==5ULL*(1ULL<<a)) return 1;
  for(int a=0;a<=2;a++) if(n==7ULL*(1ULL<<a)) return 1;
  uint64_t p=3; while(p+1<=n){ if(n==p+1) return 1; p*=3; }
  return 0;
}
int main(void){
  const char*f=getenv("ICL_COST_BIN"); int fd=open(f,O_RDONLY); off_t sz=lseek(fd,0,SEEK_END);
  const uint8_t*C=mmap(0,sz,PROT_READ,MAP_SHARED,fd,0); uint64_t N=sz-1;
  const double L3=log(3.0); uint64_t cnt=0,bad=0;
  // delta < 1 iff C(n) < 1 + 3 log3 n; precompute threshold per n only when C(n) is small enough
  for(uint64_t n=2;n<=N;n++){
    int c=C[n];
    double d=c-3.0*log((double)n)/L3;
    if(d>=1.0-1e-12) continue;
    int leader = (n%3) ? 1 : (C[n] < 3 + C[n/3]);
    if(!leader) continue;
    cnt++;
    if(!listed(n)){ bad++; printf("UNLISTED leader n=%llu C=%d delta=%.6f\n",(unsigned long long)n,c,d); }
  }
  printf("N=%llu leaders with delta<1 (n>=2): %llu, unlisted: %llu\n",(unsigned long long)N,(unsigned long long)cnt,(unsigned long long)bad);
  return bad?1:0;
}

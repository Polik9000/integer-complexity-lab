/* own scanner: leaders n < N with C(n) - 3 log3 n < K*delta(2) + 1e-6 (float margin; exact recheck in python) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <fcntl.h>
#include <sys/mman.h>
#include <sys/stat.h>
int main(int argc,char**argv){
  int K=atoi(argv[2]); int fd=open(argv[1],O_RDONLY); struct stat st; fstat(fd,&st);
  unsigned char*c=mmap(0,st.st_size,PROT_READ,MAP_PRIVATE,fd,0); long long N=st.st_size;
  double s=K*(2.0-3.0*log(2.0)/log(3.0))+1e-6; double lo[256];
  for(int C=0;C<256;C++) lo[C]=pow(3.0,(C-s)/3.0)*(1-1e-12);
  for(long long n=1;n<N;n++){int C=c[n]; if((double)n>lo[C]){ if(n%3==0 && c[n]==c[n/3]+3) continue; printf("%lld %d\n",n,C);} }
  return 0;}

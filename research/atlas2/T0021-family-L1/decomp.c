// decomp: for each N on stdin, print all tight products d*(N/d) (d<=sqrt N) and tight sums x+(N-x) (x<=N/2).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <sys/stat.h>
int main(int argc,char**argv){int fd=open(argv[1],O_RDONLY);struct stat st;fstat(fd,&st);
 unsigned char*C=mmap(0,st.st_size,PROT_READ,MAP_SHARED,fd,0);
 uint64_t N; int maxsum=argc>2?atoi(argv[2]):20;
 while(scanf("%lu",&N)==1){int c=C[N];printf("N=%lu C=%d\n",N,c);
  for(uint64_t d=2;d*d<=N;d++) if(N%d==0 && C[d]+C[N/d]==c) printf("  prod %lu * %lu  (%d+%d)\n",d,N/d,C[d],C[N/d]);
  int ns=0; for(uint64_t x=1;2*x<=N;x++) if(C[x]+C[N-x]==c){ if(ns<maxsum) printf("  sum %lu + %lu  (%d+%d)\n",x,N-x,C[x],C[N-x]); ns++;}
  printf("  #sums %d\n",ns);}
}

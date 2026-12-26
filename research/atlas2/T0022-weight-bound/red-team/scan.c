// scan cost.bin: max of log2 s(n) - delta(n) by defect band (bands of width delta(2) multiples)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
#include <omp.h>
#define NB 64
int main(int argc,char**argv){
  const char*path=argv[1]; long N=atol(argv[2]);
  int fd=open(path,O_RDONLY); unsigned char*c=mmap(0,N+1,PROT_READ,MAP_SHARED,fd,0);
  double e=2-3*log(2)/log(3);
  // band k: delta in [ (k-1)e, k e ) ; record max value and argmax
  double best[NB]; long arg[NB]; for(int k=0;k<NB;k++){best[k]=-1e9;arg[k]=0;}
  int T=omp_get_max_threads();
  double *tb=malloc(sizeof(double)*NB*T); long*ta=malloc(sizeof(long)*NB*T);
  for(int i=0;i<NB*T;i++){tb[i]=-1e9;ta[i]=0;}
  #pragma omp parallel
  {
    int t=omp_get_thread_num();
    long lo=1+(N*t)/T, hi=(N*(t+1))/T; // inclusive range lo..hi
    int d[40]={0}; int s=0; long x=lo; int L=0;
    while(x){d[L++]=x%3; s+=x%3; x/=3;}
    double*b=tb+NB*t; long*a=ta+NB*t;
    double l3=1.0/log(3), l2=1.0/log(2);
    for(long n=lo;n<=hi;n++){
      double del=c[n]-3*log((double)n)*l3;
      int k=(int)floor(del/e)+1; if(k<0)k=0; if(k>=NB)k=NB-1;
      double v=log((double)s)*l2-del;
      if(v>b[k]){b[k]=v;a[k]=n;}
      // increment ternary
      int i=0; while(d[i]==2){d[i]=0;s-=2;i++;} d[i]++; s++; if(i>=L)L=i+1;
    }
  }
  for(int t=0;t<T;t++)for(int k=0;k<NB;k++) if(tb[NB*t+k]>best[k]){best[k]=tb[NB*t+k];arg[k]=ta[NB*t+k];}
  double run=-1e9; long runa=0;
  for(int k=0;k<NB;k++){ if(best[k]>run){run=best[k];runa=arg[k];}
    if(arg[k]) printf("band k=%2d delta<%.4f: band max %.6f at n=%ld (C=%d) | cumulative max over delta<k*e: %.6f at %ld\n",k,k*e,best[k],arg[k],c[arg[k]],run,runa);}
  return 0;
}

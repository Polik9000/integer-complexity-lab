/* Exact integer complexity C(n) for n<=N by DP.
   Multiplicative part: push products when n is final.
   Additive part: smaller summand x<=n/2 can improve T0 only if
   C(x) < T0 - 3log3(n-x) <= T0 - 3log3(n/2), and C(x)>=3log3 x gives x <= 3^{(T0-3log3(n/2))/3}.
   Writes C as uint8 array to file. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
int main(int argc,char**argv){
  long N=atol(argv[1]);
  uint8_t *C=malloc(N+1);
  for(long i=0;i<=N;i++) C[i]=255;
  C[1]=1;
  for(long n=1;n<=N;n++){
    if(n>1){
      int T0=C[n]; /* from products pushed earlier */
      if(C[n-1]+1<T0) T0=C[n-1]+1;
      double lim=T0-3.0*log((double)n/2.0)/log(3.0); /* C(x) < lim */
      double xb=pow(3.0,lim/3.0)+2.0; /* safety margin */
      long xmax=n/2; if(xb<xmax) xmax=(long)xb;
      for(long x=2;x<=xmax;x++){int v=C[x]+C[n-x]; if(v<T0) T0=v;}
      C[n]=T0;
    }
    /* push products n*d for d in [2..n] */
    for(long d=2; d<=n && d*n<=N; d++){int v=C[n]+C[d]; long m=n*d; if(v<C[m]) C[m]=v;}
  }
  FILE*f=fopen(argv[2],"wb"); fwrite(C,1,N+1,f); fclose(f);
  return 0;
}

// integer complexity table up to N, output byte array C[n] at offset n (C[0]=0 unused)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
int main(int argc,char**argv){
  long N=atol(argv[1]);
  unsigned char*C=malloc(N+1); memset(C,255,N+1);
  // lists by complexity
  int T=64; long *cnt=calloc(T,sizeof(long)); long **lst=malloc(T*sizeof(long*)); long *cap=calloc(T,sizeof(long));
  for(int t=0;t<T;t++){cap[t]=16;lst[t]=malloc(16*sizeof(long));}
  double l3=log(3.0);
  C[1]=1;
  for(long n=1;n<=N;n++){
    if(n>1){
      int best=C[n];
      // additive: a<=n/2
      int lb_half=(int)ceil(3*log((double)(n-n/2))/l3-1e-9);
      for(int t=1;t<T;t++){
        if(t+lb_half>=best) break;
        for(long i=0;i<cnt[t];i++){long a=lst[t][i]; if(a>n/2) continue; int v=t+C[n-a]; if(v<best)best=v;}
      }
      C[n]=best;
    }
    int t=C[n]; if(cnt[t]==cap[t]){cap[t]*=2;lst[t]=realloc(lst[t],cap[t]*sizeof(long));} lst[t][cnt[t]++]=n;
    for(long m=2;m<=n && m*n<=N;m++){int v=C[n]+C[m]; if(v<C[n*m])C[n*m]=v;}
  }
  FILE*f=fopen(argv[2],"wb"); fwrite(C,1,N+1,f); fclose(f);
  return 0;
}

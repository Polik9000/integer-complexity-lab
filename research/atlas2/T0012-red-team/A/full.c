#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){long N=atol(argv[1]);uint8_t*C=malloc(N+1);FILE*f=fopen(argv[2],"rb");uint8_t*D=malloc(N+1);fread(D,1,N+1,f);
C[1]=1;for(long n=2;n<=N;n++){int b=255;for(long x=1;x<=n/2;x++){int c=C[x]+C[n-x];if(c<b)b=c;}for(long d=2;d*d<=n;d++)if(n%d==0){int c=C[d]+C[n/d];if(c<b)b=c;}C[n]=b;}
long bad=0;for(long n=1;n<=N;n++)if(C[n]!=D[n])bad++;printf("mismatches %ld up to %ld\n",bad,N);}

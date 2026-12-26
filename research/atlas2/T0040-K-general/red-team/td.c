#include <stdio.h>
#include <stdlib.h>
int main(int c,char**v){unsigned long long n=strtoull(v[1],0,10);if(n%2==0){puts("even");return 0;}
for(unsigned long long i=3;i*i<=n;i+=2) if(n%i==0){printf("factor %llu\n",i);return 0;} puts("prime");return 0;}

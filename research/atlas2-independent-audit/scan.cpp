#include <bits/stdc++.h>
#include <gmpxx.h>
#include <sys/mman.h>
#include <fcntl.h>
using namespace std;
using cpp_int=mpz_class;
using I=uint64_t;
const I N=4000000000;
I maxroot[200],low[100],first[32],anydrop[32],mag[10],minboth[10],pattern[5][10000];
I obs,term,eligible[4][33],eventcount[4][33],nleaders;
int main(int argc,char**argv){
 assert(argc==2);int fd=open(argv[1],O_RDONLY);assert(fd>=0);
 auto c=(unsigned char*)mmap(nullptr,N+1,PROT_READ,MAP_PRIVATE,fd,0); assert(c!=MAP_FAILED);
 // x^6 <= 3^p iff x <= maxroot[p].
 cpp_int a=1;for(int p=0;p<200;p++,a*=3){
   I l=0,h=N+1;while(h-l>1){I m=(h+l)/2;cpp_int z=cpp_int(m)*m*m;if(z*z<=a)l=m;else h=m;}maxroot[p]=l;
 }
 int best=0,run=0;
 for(I n=1;n<=N;n++){
   int u=c[n];assert(u<=72);if(!low[u])low[u]=n;
   if((n%3||c[n/3]+3>u)&&u<=100&&n>1&&n>maxroot[2*(u-1)]){cout<<"leader "<<n<<" "<<u<<"\n";nleaders++;}
   if(n>N/3)continue;
   int h=0,K=0,f=0,m=0,last=u,acc=0;
   int b=63-__builtin_clzll(n);
   for(I x=n;x<=N/3;){
     x*=3;++h; int v=c[x],d=last+3-v; assert(d>=0&&d<=9);last=v;acc+=d;
     if(h<=4)m=10*m+d;
     if(d){
       if(!f){f=h;if(!first[h])first[h]=n;}
       K=h;if(!anydrop[h])anydrop[h]=n;
       if(h==1)for(int z=1;z<=d;z++)if(!mag[z])mag[z]=n;
       if(h<=4&&!pattern[h][m])pattern[h][m]=n;
     }
     if(h<=3 && n%3){eligible[h][b]++;eventcount[h][b]+=(acc>0);}
   }
   if(K){
     if(++run>best){best=run;cout<<"run "<<best<<" "<<n+1-best<<"\n";}
     if(n>1){
       obs++;int p=2*(u-acc)-K-2;
       assert(p>=0&&n<=maxroot[p]);
     }
     for(int i=1;i<=min(K,acc);i++)if(!minboth[i])minboth[i]=n;
   }else run=0;
 }
 cout<<"leaders "<<nleaders<<" observed-except-1 "<<obs<<"\n";
 for(int i=1;i<=72;i++)cout<<"s "<<i<<" "<<low[i]<<"\n";
 for(int i=1;i<=19;i++)cout<<"step "<<i<<" "<<first[i]<<" "<<anydrop[i]<<"\n";
 for(int i=1;i<=6;i++)cout<<"magnitude "<<i<<" "<<mag[i]<<" both "<<minboth[i]<<"\n";
 for(int h=1;h<=3;h++)for(int b=12;b<=29;b++)if(eligible[h][b])cout<<"p "<<h<<" "<<b<<" "<<eventcount[h][b]<<" "<<eligible[h][b]<<" "<<setprecision(7)<<100.*eventcount[h][b]/eligible[h][b]<<"\n";
 for(int h=1;h<=4;h++)for(int j=1;j<10000;j++)if(pattern[h][j]&&j<pow(10,h)&&j%10){
   I n=pattern[h][j];int sum=0;for(int k=j;k;k/=10)sum+=k%10;
   if(sum>4||n*I(pow(3,h))>N)continue;
   I v=n;int act=0;for(int z=0;z<h;z++){act=10*act+c[v]+3-c[3*v];v*=3;}
   if(act==j)cout<<"prefix "<<setw(h)<<setfill('0')<<j<<" "<<n<<"\n";
 }
 cout.flush();
 // x*y=3m with x<=y. Restrict m to segments.
 for(I L=2,H;L<=N/3;L=H){
   H=min(N/3+1,L+(1UL<<20));
   vector<unsigned char> hit(H-L);
   for(I x=2;x*x<3*H;x++){
     I step=x%3?x:x/3, m=max((x*x+2)/3,L);
     m=((m+step-1)/step)*step;
     I y=3*m/x,dy=3*step/x;
     for(;m<H;m+=step,y+=dy)if(c[x]+c[y]==c[3*m])hit[m-L]=1;
   }
   for(I m=L;m<H;m++)if(!hit[m-L]){
     I w=m*3;int v=1;for(I z=m;z%3==0;z/=3)v++;
     term++;int p=2*c[w]-v-2;assert(p>=0&&w<=maxroot[p]);
   }
 }
 cout<<"terminal-except-3 "<<term<<"\n";
}

// Independent N+1 checks. Compute Lucas terms by doubling adjacent
// (U_i,U_{i+1}) in the recurrence U_{i+2}=U_{i+1}-Q U_i.
#include <gmpxx.h>
#include <cassert>
#include <iostream>
using Z=mpz_class;
Z lucas(const Z& n,int Q,const Z& k){
 Z x=0,y=1;
 for(char bit:k.get_str(2)){
  Z a=(x*(2*y-x))%n, b=(y*y-Q*x*x)%n;
  if(bit=='1'){x=b;y=(b-Q*a)%n;}else{x=a;y=b;}
 }
 return x;
}
int main(){
 Z a=1,b=1;
 for(int m=1;m<=1400;m++){
  a*=3;b*=27;
  Z F=b/3,H=2*a-4,N=H*F-1,R,two=2,T=N-1;
  mpz_powm(R.get_mpz_t(),two.get_mpz_t(),T.get_mpz_t(),N.get_mpz_t());
  if(R!=1)continue;
  int Q=0;
  for(int q=1;q<=100;q++)if(gcd(N,2*q*(4*q-1))==1&&lucas(N,q,N+1)==0&&gcd(N,lucas(N,q,(N+1)/3))==1){Q=q;break;}
  assert(Q && H%3!=0 && (F-1)*(F-1)>N);
  std::cout<<m<<" Q="<<Q<<std::endl;
 }
 std::cout<<"end 1400\n";
}

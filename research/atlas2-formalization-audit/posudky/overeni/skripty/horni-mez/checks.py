from fractions import Fraction as F
import math
# (1) gains, x=1 : 9(1+y)^3 <= 8*3^C(1)*y^3 = 24 y^3
ok1=[y for y in range(1,50) if 9*(1+y)**3 <= 24*y**3]
print("x=1: smallest y with 9(1+y)^3<=24y^3:", ok1[0], "; y=2:", 9*27, "vs", 24*8)
print("x=1: holds for all y in [3,10^6]:", all(9*(1+y)**3 <= 24*y**3 for y in range(3,10**6)))
# x>=2: C(x)>=2 (x^3>=8>3) so 3^C(x)>=9; x<=y => (x+y)^3<=8y^3 => 9(x+y)^3<=72y^3=8*9*y^3
print("(9/8)^6 =", F(9,8)**6, float(F(9,8)**6), ">=2:", F(9,8)**6>=2, " 9^6=",9**6," 2*8^6=",2*8**6, " reserve=", float(F(9**6,2*8**6))-1)
# equality n=4=2+2 : 9*4^3 vs 8*3^2*2^3
print("n=4,x=y=2:", 9*4**3, 8*3**2*2**3)
# (2) j <= D from (D+1)j <= D(D+2)
bad=[D for D in range(0,100001) if max(j for j in [D,D+1] if (D+1)*j <= D*(D+2)) != D]
print("(2) max j with (D+1)j<=D(D+2) equals D for all D<=1e5:", bad==[])
print("    t<=floor(6D log2 3): 6*log2(3)=", 6*math.log2(3))
# (3) envelope
def env(D): return 2**(D+1)*(2*(24*(D+2)*(12*D)+1))
def env_doc(D): return 2**(D+1)*2*(24*(D+2)*12*D+1)
print("(3) env == doc formula for D<=3000:", all(env(D)==env_doc(D) for D in range(3001)), " env(0..3)=",[env(D) for D in range(4)])
# D=0 : ceil=0 ; D in (k-1,k], k>=1 : need env(k) <= 4096 (k+1)^2 2^(k-1)  (limit D->(k-1)+)
print("    D=0:", env(0), "<=", 4096*4)
viol=[k for k in range(1,3001) if not (F(env(k)) <= F(4096*(k+1)**2*2**k,2))]
print("    violations k<=3000:", viol)
rat=[F(env(k))/F(4096*(k+1)**2*2**k,2) for k in range(1,3001)]
print("    max ratio on limits k<=3000:", float(max(rat)), " at k=",1+rat.index(max(rat)), " ratio at k=1:", float(rat[0]))
irat=[F(env(k),4096*(k+2)**2*2**k) for k in range(1,3001)]
print("    ratio at integer D=k: min",float(min(irat)),"max",float(max(irat)))
# closed form: ratio_limit(k)=(2304(k+1)^2-2296)/(4096(k+1)^2)
print("    closed form check:", all(rat[k-1]==F(2304*(k+1)**2-2296,4096*(k+1)**2) for k in range(1,3001)))
# also the review's intermediate: env(E) <= 2^D (2304(D+2)^2-2296) with E=ceil D; check on the limit points
# (4) T0048
def P(D): return (D+2)**2*(14.5+2.53*math.log2(D+2))
def T1(D): return P(D)*(2**D+10.1*D)+15.7*D
def T1s(D): return 0.525*P(D)*(2**D+10.1*D)+77.1*D
def new(D): return 4096*(D+2)**2*2**D
print("(4) D, new/T0048_Thm1, new/T0048_sharpened(0.525..+77.1D)")
for D in list(range(0,21))+[25,30,35,40,45,50,55,60]:
    print("   %3d  %8.2f  %8.2f"%(D,new(D)/T1(D),new(D)/T1s(D)))
r=[new(D)/T1(D) for D in range(1,51)]
print("   integer 1<=D<=50: min %.2f (D=%d) max %.2f (D=%d)"%(min(r),1+r.index(min(r)),max(r),1+r.index(max(r))))
r=[new(D)/T1(D) for D in range(0,61)]
print("   integer 0<=D<=60: min %.2f max %.2f"%(min(r),max(r)))
r=[new(D)/T1(D) for D in range(1,61)]
print("   integer 1<=D<=60: min %.2f max %.2f"%(min(r),max(r)))
# real D grid
grid=[i/1000 for i in range(0,60001)]
rr=[(new(D)/T1(D),D) for D in grid]
print("   real D in [0,60] step 0.001: min %.3f at D=%.3f ; max %.3f at D=%.3f"%(min(rr)[0],min(rr)[1],max(rr)[0],max(rr)[1]))
rr1=[(new(D)/T1(D),D) for D in grid if D>=1]
print("   real D in [1,60]: min %.3f at %.3f max %.3f at %.3f"%(min(rr1)[0],min(rr1)[1],max(rr1)[0],max(rr1)[1]))
L=(4096-14.5)/2.53
print("   asymptotic crossover log2(D+2) =", L)
# where is ratio >=130 for integer D
print("   integer D in [0,60] with ratio>=130:", [D for D in range(61) if new(D)/T1(D)>=130])
r2=[new(D)/T1s(D) for D in range(1,51)]
print("   sharpened: integer 1<=D<=50: min %.2f max %.2f ; D=0: %.2f"%(min(r2),max(r2),new(0)/T1s(0)))
print("   sharpened crossover log2(D+2)=", (4096/0.525-14.5)/2.53)

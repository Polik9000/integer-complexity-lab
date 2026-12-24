import math
L3=math.log(3)
print("3/ln3 =",3/L3)
# alpha=1-1/(D+2); beta<=max(512,1+2.731x), t<1+2.731x, x=D+2
worst=-1e9; worstD=None; worstk=-1e9
D=0.0
while D<=1e6:
    x=D+2
    a=1-1/x
    k=math.floor(D/a)+1
    assert k*a>D and k-1<D+1 and k<D+2, (D,k)
    beta=max(512,1+2.731*x); t=1+2.731*x
    c=math.log(beta*t,3)
    rhs=6.75+1.262*math.log2(x)
    worst=max(worst,c-rhs)
    # exact final inequality chain: 2^{k-1}(2ck^2+2) <= 2^{D+1}x^2(14.5+2.53log2 x)
    lhs=(k-1)*math.log(2)+math.log(2*c*k*k+2)
    r2=(D+1)*math.log(2)+math.log(x*x*(14.5+2.53*math.log2(x)))
    worstk=max(worstk,lhs-r2)
    D = D+0.001 if D<50 else D*1.001
print("max c-(6.75+1.262log2x) =",worst)
print("max log(LHS/RHS) final =",worstk)
# T_alpha bound: 1/(3^{(1-a)/3}-1) <= 3/((1-a)ln3)
for u in [1e-6,1e-3,0.1,0.5,0.9,0.999]:
    print(u, 1/(3**(u/3)-1), 3/(u*L3))

import math
e=2-3*math.log(2,3)
print("e",e)
c1=math.log(2)/e**2; c2=math.log(3)/(3*e); print("ln2/e^2",c1,"ln3/(3e)",c2,"sum",c1+c2,"1/sqrt",1/math.sqrt(c1+c2))
M=lambda D: math.ceil(2**(D/e))
T=lambda D: math.ceil(2*3**(D/3))
B=lambda D: math.ceil(math.log(T(D),3)-1e-12)
V=lambda D: math.floor(D/e)*(B(D)+M(D)//2)
print("M5",M(5),"V6",V(6),"M3",M(3),"V3",V(3),"V4",V(4))
# kappa offset beyond 2M+V: 3log3(b+1)+log3(a+b)+3 - 4l for a=3^l+11,b=3^(l-1)+4
for l in range(3,12):
    a=3**l+11;b=(a+1)//3
    assert b==3**(l-1)+4
    s=0;x=b
    while x: s+=x%3;x//=3
    off=3*math.log(b+1,3)+math.log(a+b,3)+3-4*l
    print(l,"s(b)",s,"offset",round(off,4))
# identity N=b(3^{k+1}+1)-3^k
for l in range(3,8):
  for k in range(0,6):
    a=3**l+11;b=(a+1)//3;N=a*3**k+b
    assert N==b*(3**(k+1)+1)-3**k
    assert 3**(l+k)<=N<3**(l+k+1)
print("identity ok")
# delta(a)+2<5
for l in [3,5,10,20]:
    a=3**l+11; print(l,"delta(a)",3*l+3-3*math.log(a,3))
# d=1 example: P=2l (A=2): true denominators
for G in [1,2]:
  for th in [0.1,0.25,0.5]:
    print(G,th,"claimed A(G+th)",2*(G+th),"actual G+A G (P=2l)",3*G,"worst bound G+A(G+th)",G+2*(G+th))

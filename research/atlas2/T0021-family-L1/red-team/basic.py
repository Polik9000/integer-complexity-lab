from fractions import Fraction
import math
def tern(n):
    d=[]
    while n: d.append(n%3); n//=3
    return d
def s(n): return sum(tern(n))
m=24
E=(81**m-1)//80
assert E*80==81**m-1
a=999*E+11
b=(a+1)//3
assert 3*b==a+1
D=(9**49-1)//8
assert D*8==9**49-1
R=8;B=37;M=98;j=1
print("D*R+1==3^M", D*R+1==3**M)
print("3a+b==37D", 3*a+b==B*D)
print("b == B*D - a*3^j", b==B*D-a*3**j)
print("a mod 3", a%3, "b mod 3", b%3, "a odd", a%2)
ta=tern(a)
pos=[i for i,x in enumerate(ta) if x]
print("a digits nonzero positions", pos, [ta[i] for i in pos])
print("len pos", len(pos), "top", max(pos))
print("s(b)=",s(b), "s(a)=",s(a))
print("b<a",b<a)
# log3 a precisely
def log3(n):
    # high precision via integer arithmetic
    k=n.bit_length()
    sh=max(0,k-200)
    x=n>>sh
    return (math.log(x)+sh*math.log(2))/math.log(3)
print("log3 a =",repr(log3(a)), "3log3a=",repr(3*log3(a)))
print("log3(a+b)+1 =",repr(log3(a+b)+1))
print("Lambda0+1 upper with C(a)<=304:", 304-3*log3(a)+s(b)+1)
for q in [0,44,45,46,47]:
    print(q, "k_q=", j+M*2**q)
print(a)
print(a-1)
print(a+1)
